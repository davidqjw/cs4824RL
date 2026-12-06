import argparse
import hashlib
import json
from pathlib import Path
import sys

_MLPROJ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_MLPROJ / "train" / "src"))
sys.path.insert(0, str(_MLPROJ / "deepseek" / "merge"))

import torch
from datasets import Dataset, load_dataset
from peft import LoraConfig
from transformers import TrainerCallback
from transformers.trainer_utils import get_last_checkpoint
from trl import RLOOConfig, RLOOTrainer
from trl.models.utils import disable_gradient_checkpointing

from peft_moe_compat import disable_moe_target_remap
from pilot.pilot_sample import build_effibench_prompt
from reward_neo import make_reward_fn

_MODEL = "deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct"

_TARGET_MODULES = ["q_proj", "kv_a_proj_with_mqa", "o_proj",
                   "shared_experts.gate_proj", "shared_experts.up_proj",
                   "shared_experts.down_proj"]


# Skip the optimizer step when mean completion entropy exceeds the cutoff.
class _EntropyCutoff(TrainerCallback):

    def __init__(self, trainer, cutoff):
        self._trainer = trainer
        self._cutoff = cutoff
        self.fired_steps = []
        self.n_steps = 0

    def on_pre_optimizer_step(self, args, state, control, model=None, **kw):
        window = self._trainer._ent_window
        self._trainer._ent_window = []
        if not window:
            return control
        ent = sum(window) / len(window)
        fire = self._cutoff > 0 and ent > self._cutoff
        self.n_steps += 1
        if fire:
            for p in model.parameters():
                p.grad = None
            self.fired_steps.append(state.global_step)
        print(f"[entropy] step={state.global_step} entropy={ent:.4f} "
              f"fired={int(fire)} fired_total={len(self.fired_steps)}/{self.n_steps}",
              flush=True)
        return control


# RLOO with HF generation. old_logps = logps.detach() so the ratio is exactly 1.
# Gradient checkpointing is off during generation, otherwise the KV cache is off.
class _HFGenRLOOTrainer(RLOOTrainer):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._ent_window = []

    def _generate_single_turn(self, prompt_ids, images, multimodal_fields):
        with disable_gradient_checkpointing(
                self.model, self.args.gradient_checkpointing_kwargs):
            return super()._generate_single_turn(prompt_ids, images,
                                                 multimodal_fields)

    def _compute_loss(self, model, inputs):
        completion_ids, completion_mask = inputs["completion_ids"], inputs["completion_mask"]
        input_ids = torch.cat([inputs["prompt_ids"], completion_ids], dim=1)
        attention_mask = torch.cat([inputs["prompt_mask"], completion_mask], dim=1)
        per_token_logps, entropies, _ = self._get_per_token_logps_and_entropies(
            model, input_ids, attention_mask, completion_ids.size(1),
            compute_entropy=True)
        logps = (per_token_logps * completion_mask).sum(1)
        ratio = torch.exp(logps - logps.detach())
        loss = -(ratio * inputs["advantages"]).mean()
        entropy = ((entropies * completion_mask).sum()
                   / completion_mask.sum().clamp(min=1)).item()
        self._metrics["train" if model.training else "eval"]["entropy"].append(entropy)
        if model.training:
            self._ent_window.append(entropy)
        return loss


# Build the training set from reward-usable EffiBench problems.
def _build_dataset(ctx, output_dir):
    usable = ctx.usable_ids()
    excluded = dict(ctx.excluded_problems)
    rows = []
    for row in load_dataset(ctx.dataset, split=ctx.split):
        pid = str(row["problem_idx"])
        if pid not in usable:
            continue
        try:
            rows.append({"prompt": build_effibench_prompt(row), "problem_id": pid})
        except ValueError as exc:
            excluded[pid] = str(exc)[:300]
    report = {
        "dataset": ctx.dataset, "split": ctx.split,
        "selected_count": len(rows),
        "problem_ids": [row["problem_id"] for row in rows],
        "excluded_problems": excluded,
        "prompt_sha256": hashlib.sha256(
            json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    }
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    (Path(output_dir) / "training_data.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(f"train problems: {len(rows)}, excluded: {len(excluded)}", flush=True)
    return Dataset.from_list(rows)


def _parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=_MODEL)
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
        model_init_kwargs={"dtype": "bfloat16"},
        seed=args.seed,
        report_to="none",
    )
    peft_config = LoraConfig(task_type="CAUSAL_LM", r=32, lora_alpha=64,
                             lora_dropout=0.0, target_modules=_TARGET_MODULES)

    disable_moe_target_remap("deepseek_v2")
    trainer = _HFGenRLOOTrainer(model=args.model, reward_funcs=reward_fn,
                                args=cfg, train_dataset=ds,
                                peft_config=peft_config)
    cutoff = _EntropyCutoff(trainer, args.entropy_cutoff)
    trainer.add_callback(cutoff)
    trainer.train(resume_from_checkpoint=args.resume or None)
    print(f"[entropy] fired_steps={cutoff.fired_steps}", flush=True)
    trainer.save_model(f"{args.output_dir}/final")


if __name__ == "__main__":
    main()
