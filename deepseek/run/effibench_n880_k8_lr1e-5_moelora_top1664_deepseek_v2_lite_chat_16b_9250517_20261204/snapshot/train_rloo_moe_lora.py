import argparse
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import torch
from safetensors.torch import load_file, save_file
from transformers import AutoModelForCausalLM, TrainerCallback
from transformers.trainer_utils import get_last_checkpoint
from trl import RLOOConfig

from train_rloo_deepseek import _EntropyCutoff, _HFGenRLOOTrainer, _build_dataset
from moe_lora import (attach_moe_lora, load_lora_state, lora_state_dict, merge_lora, restore_base,
                      routing_stats, set_token_mask, top_experts)
from reward_neo import make_reward_fn

_MODEL = "deepseek-ai/DeepSeek-V2-Lite-Chat"


# Checkpoints hold only the LoRA tensors. With merge_gen, generation runs on merged base weights.
class _MoELoRARLOOTrainer(_HFGenRLOOTrainer):

    def _generate_single_turn(self, prompt_ids, images, multimodal_fields):
        t = time.time()
        if self.merge_gen:
            merge_lora(self.model)
        out = super()._generate_single_turn(prompt_ids, images, multimodal_fields)
        if self.merge_gen:
            restore_base(self.model)
        print(f"[time] generate {time.time() - t:.1f}s", flush=True)
        return out

    def _compute_loss(self, model, inputs):
        set_token_mask(model, torch.cat([inputs["prompt_mask"], inputs["completion_mask"]], dim=1).bool())
        return super()._compute_loss(model, inputs)

    def _save(self, output_dir=None, state_dict=None):
        out = Path(output_dir or self.args.output_dir)
        out.mkdir(parents=True, exist_ok=True)
        save_file(lora_state_dict(self.model), str(out / "moe_lora.safetensors"))
        (out / "moe_lora.json").write_text(json.dumps(self.lora_meta) + "\n")

    def _load_from_checkpoint(self, resume_from_checkpoint, model=None):
        load_lora_state(self.model, load_file(str(Path(resume_from_checkpoint) / "moe_lora.safetensors")))


# Logs per-layer routing each step and keeps optimizer.pt only in the latest checkpoint.
class _RunControl(TrainerCallback):

    def __init__(self, model, routing_log):
        self._model = model
        self._routing_log = routing_log

    def on_step_end(self, args, state, control, **kw):
        stats = routing_stats(self._model)
        ent = [v[0] for v in stats.values()]
        top = max(stats, key=lambda l: stats[l][1])
        print(f"[routing] step={state.global_step} entropy mean={sum(ent) / len(ent):.4f} min={min(ent):.4f} "
              f"max_share={stats[top][1]:.2f}x (layer {top})", flush=True)
        with open(self._routing_log, "a") as f:
            f.write(json.dumps({"step": state.global_step, "layers": stats}) + "\n")

    def on_save(self, args, state, control, **kw):
        for d in Path(args.output_dir).glob("checkpoint-*"):
            if d.name != f"checkpoint-{state.global_step}":
                (d / "optimizer.pt").unlink(missing_ok=True)


def _parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=_MODEL)
    p.add_argument("--expert_counts", required=True)
    p.add_argument("--top_n", type=int, default=1664)
    p.add_argument("--router", action="store_true")
    p.add_argument("--r", type=int, default=32)
    p.add_argument("--alpha", type=int, default=64)
    p.add_argument("--merge_gen", action="store_true")
    p.add_argument("--output_dir", default="ckpt")
    p.add_argument("--k", type=int, default=8)
    p.add_argument("--lr", type=float, default=5e-6)
    p.add_argument("--max_grad_norm", type=float, default=150.0)
    p.add_argument("--per_device", type=int, default=4)
    p.add_argument("--grad_accum", type=int, default=8)
    p.add_argument("--grad_ckpt", type=int, default=1)
    p.add_argument("--max_completion", type=int, default=1024)
    p.add_argument("--max_steps", type=int, default=440)
    p.add_argument("--save_steps", type=int, default=55)
    p.add_argument("--entropy_cutoff", type=float, default=0.30)
    p.add_argument("--seed", type=int, default=3)
    p.add_argument("--reward_workers", type=int, default=8)
    p.add_argument("--reward_log", default="reward.jsonl")
    p.add_argument("--completion_log", default="completions.jsonl")
    p.add_argument("--routing_log", default="routing.jsonl")
    p.add_argument("--resume", action="store_true")
    return p.parse_args()


def main():
    args = _parse_args()
    call_start = 0
    if args.resume:
        call_start = int(Path(get_last_checkpoint(args.output_dir)).name.split("-")[-1])
    reward_fn = make_reward_fn(
        dataset="effibench", max_workers=args.reward_workers,
        log_path=args.reward_log, completion_log_path=args.completion_log,
        reference_bonus=0.0, call_start=call_start)
    ds = _build_dataset(reward_fn.ctx, args.output_dir)

    experts = top_experts(args.expert_counts, args.top_n)
    model = AutoModelForCausalLM.from_pretrained(args.model, dtype=torch.bfloat16)
    attach_moe_lora(model, experts, args.r, args.alpha, args.router)
    n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"LoRA experts: {len(experts)}  router: {args.router}  r={args.r} alpha={args.alpha}", flush=True)
    print(f"trainable params: {n_train:,}", flush=True)

    cfg = RLOOConfig(
        output_dir=args.output_dir,
        num_generations=args.k,
        beta=0.0,
        learning_rate=args.lr,
        lr_scheduler_type="constant",
        temperature=1.0,
        top_p=1.0,
        normalize_advantages=False,
        max_grad_norm=args.max_grad_norm,
        num_iterations=1,
        max_completion_length=args.max_completion,
        per_device_train_batch_size=args.per_device,
        gradient_accumulation_steps=args.grad_accum,
        max_steps=args.max_steps,
        save_steps=args.save_steps,
        logging_steps=1,
        bf16=True,
        gradient_checkpointing=bool(args.grad_ckpt),
        use_vllm=False,
        seed=args.seed,
        report_to="none",
    )
    trainer = _MoELoRARLOOTrainer(model=model, reward_funcs=reward_fn, args=cfg, train_dataset=ds)
    trainer.merge_gen = args.merge_gen
    trainer.lora_meta = {"model": args.model, "r": args.r, "alpha": args.alpha,
                         "router": args.router, "experts": experts}
    cutoff = _EntropyCutoff(trainer, args.entropy_cutoff)
    trainer.add_callback(cutoff)
    trainer.add_callback(_RunControl(model, args.routing_log))
    trainer.train(resume_from_checkpoint=args.resume or None)
    print(f"[entropy] fired_steps={cutoff.fired_steps}", flush=True)


if __name__ == "__main__":
    main()
