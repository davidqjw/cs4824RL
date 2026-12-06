import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import torch
from safetensors.torch import load_file, save_file
from transformers import AutoModelForCausalLM
from transformers.trainer_utils import get_last_checkpoint
from trl import RLOOConfig

from train_rloo_deepseek import _MODEL, _EntropyCutoff, _HFGenRLOOTrainer, _build_dataset
from expert_tuning import attach_experts, load_tuned_state, sync_fused, top_experts, tuned_state_dict
from reward_neo import make_reward_fn


# Checkpoints hold only the tuned experts; they are synced into the fused
# weights before each generation.
class _ExpertRLOOTrainer(_HFGenRLOOTrainer):

    def _generate_single_turn(self, prompt_ids, images, multimodal_fields):
        sync_fused(self.model)
        return super()._generate_single_turn(prompt_ids, images, multimodal_fields)

    def _save(self, output_dir=None, state_dict=None):
        out = Path(output_dir or self.args.output_dir)
        out.mkdir(parents=True, exist_ok=True)
        save_file(tuned_state_dict(self.model), str(out / "experts.safetensors"))
        (out / "experts.json").write_text(json.dumps(self.expert_meta) + "\n")

    def _load_from_checkpoint(self, resume_from_checkpoint, model=None):
        load_tuned_state(self.model, load_file(str(Path(resume_from_checkpoint) / "experts.safetensors")))


def _parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=_MODEL)
    p.add_argument("--expert_counts", required=True)
    p.add_argument("--top_n", type=int, default=52)
    p.add_argument("--kind", default="full")
    p.add_argument("--output_dir", default="ckpt")
    p.add_argument("--k", type=int, default=16)
    p.add_argument("--lr", type=float, default=5e-6)
    p.add_argument("--max_grad_norm", type=float, default=150.0)
    p.add_argument("--per_device", type=int, default=4)
    p.add_argument("--grad_accum", type=int, default=8)
    p.add_argument("--max_completion", type=int, default=1024)
    p.add_argument("--epochs", type=float, default=1.0)
    p.add_argument("--max_steps", type=int, default=-1)
    p.add_argument("--save_steps", type=int, default=110)
    p.add_argument("--entropy_cutoff", type=float, default=0.30)
    p.add_argument("--seed", type=int, default=3)
    p.add_argument("--reward_workers", type=int, default=8)
    p.add_argument("--reward_log", default="reward.jsonl")
    p.add_argument("--completion_log", default="completions.jsonl")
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
    attach_experts(model, experts, args.kind)
    n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"tuned experts ({args.kind}): {len(experts)} {experts}", flush=True)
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
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        save_steps=args.save_steps,
        logging_steps=1,
        bf16=True,
        gradient_checkpointing=True,
        use_vllm=False,
        seed=args.seed,
        report_to="none",
    )
    trainer = _ExpertRLOOTrainer(model=model, reward_funcs=reward_fn, args=cfg, train_dataset=ds)
    trainer.expert_meta = {"model": args.model, "kind": args.kind, "experts": experts}
    cutoff = _EntropyCutoff(trainer, args.entropy_cutoff)
    trainer.add_callback(cutoff)
    trainer.train(resume_from_checkpoint=args.resume or None)
    print(f"[entropy] fired_steps={cutoff.fired_steps}", flush=True)
    trainer.save_model(f"{args.output_dir}/final")


if __name__ == "__main__":
    main()
