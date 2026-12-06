"""RLOO training: Qwen2.5-Coder-7B-Instruct (dense) + LoRA, speedup reward.

Dense sibling of train_rloo.py (DeepSeek-Coder-V2-Lite MoE); every MoE-only
guard is dropped. Defaults were measured on the MoE base or under the old
wall-clock metric, none re-measured under the instruction metric.

Dry run (from mlProj/): python train/src/train_rloo_neo.py --limit 20 --max_steps 10 --output_dir ckpt_dry
"""

import argparse
import collections
import hashlib
import json
from pathlib import Path
import sys

# Prompt, gradient, reward and sandbox modules all live in train/src.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import torch
from datasets import Dataset, load_dataset
from grad_probe import GradProbe
from peft import LoraConfig
from peft.tuners.lora.layer import Linear as _LoraLinear
from pilot.pilot_sample import build_effibench_prompt, build_prompt
from reward_neo import (
    _COMPLETION_LOG_PATH,
    _DATASET,
    _N_REPEAT,
    _PENALTY_FORMAT,
    _PENALTY_NO_ENTITY,
    _PENALTY_TEST_ERROR,
    _S_MAX_CAP,
    _S_MIN,
    _SPEED_SCALE,
    make_reward_fn,
)
from transformers.trainer_utils import get_last_checkpoint
from trl import RLOOConfig, RLOOTrainer

_MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"

_TARGET_MODULES = [
    "q_proj",
    "k_proj",
    "v_proj",
    "o_proj",
    "gate_proj",
    "up_proj",
    "down_proj"
]

# (marker, why) for a module matching a target suffix that must not be pushed.
# Empty on a dense base; train_rloo.py excludes kv_b_proj this way.
_FORBIDDEN_ADAPTED = ()

_MUST_STAY_FROZEN = ("embed_tokens.", "lm_head.")


def _vllm_param_name(hf_name):
    """PEFT parameter name -> the checkpoint name vLLM's loader expects."""
    return hf_name.removeprefix("base_model.model.").replace(".base_layer", "")


def _classify_adapted(name):
    """Map one adapted base weight to its _TARGET_MODULES suffix."""
    module = name
    for suffix in (".weight", ".bias"):
        if module.endswith(suffix):
            module = module[: -len(suffix)]
    for marker, why in _FORBIDDEN_ADAPTED:
        hit = marker in module if marker.endswith(".") else module.endswith(marker)
        if hit:
            raise RuntimeError(f"{name} is LoRA-adapted but must not be: {why}")
    for target in _TARGET_MODULES:
        if module.endswith("." + target) or module == target:
            return target
    raise RuntimeError(f"{name} is LoRA-adapted but matches no entry of "
                       f"_TARGET_MODULES {_TARGET_MODULES}")


def _adapted_base_weights(model):
    """Yield (vLLM name, param) for every base weight PEFT wrapped."""
    for name, param in model.named_parameters():
        if ".base_layer." in name:
            yield _vllm_param_name(name), param


def _expected_adapted(model):
    """Per-suffix counts of the base weights PEFT wrapped, read off the base.

    Derived, not tabulated, so --model can change the base without an edit
    here: Qwen2.5-Coder-7B has 28 layers and a q/k/v bias (weight + bias = 2
    entries per layer), Qwen3-14B has 40 and attention_bias=False. Still an
    assertion rather than a restatement of the graph -- the layer count comes
    from the config, and every layer must contribute exactly one Linear per
    suffix with the same bias-ness, so a partial or doubled PEFT match fails.
    """
    n_layers = model.config.num_hidden_layers
    per_suffix = collections.defaultdict(list)
    for name, module in model.named_modules():
        if not hasattr(module, "lora_A"):
            continue
        if ".layers." not in name:
            raise RuntimeError(f"{name} is LoRA-adapted but sits outside the "
                               "decoder stack, which this per-layer "
                               "expectation cannot count")
        layer = name.split(".layers.")[1].split(".")[0]
        per_suffix[_classify_adapted(name)].append(
            (layer, module.get_base_layer().bias is not None))

    expected = {}
    for suffix, hits in per_suffix.items():
        layers = {layer for layer, _ in hits}
        biased = {bias for _, bias in hits}
        if len(hits) != len(layers) or len(layers) != n_layers:
            raise RuntimeError(
                f"{suffix}: {len(hits)} adapted modules across {len(layers)} "
                f"layers, but the config declares {n_layers}; expected exactly "
                "one per layer. The model graph or the PEFT match changed.")
        if len(biased) != 1:
            raise RuntimeError(f"{suffix}: some layers carry a bias and others "
                               "do not; this expectation assumes a uniform "
                               "stack")
        expected[suffix] = n_layers * (2 if biased.pop() else 1)

    missing = [t for t in _TARGET_MODULES if t not in expected]
    if missing:
        raise RuntimeError(f"_TARGET_MODULES entries matched nothing: {missing}")
    return expected


def _check_adapted_counts(counts, where, expected):
    """Fail loudly unless the per-suffix counts are exactly as expected."""
    if dict(counts) == expected:
        return
    lines = []
    for key in sorted(set(counts) | set(expected)):
        got, want = counts.get(key, 0), expected.get(key, 0)
        if got != want:
            lines.append(f"  {key}: got {got}, expected {want}")
    raise RuntimeError(f"adapted-weight counts wrong {where}:\n" +
                       "\n".join(lines) +
                       "\nDo not relax the expectation to make this pass; the "
                       "model graph or the PEFT match changed.")


def _merged_weight_copy(module):
    """Build a plain Linear LoRA export without writing to HF parameters."""
    if type(module) is not _LoraLinear:
        raise RuntimeError("sync supports only plain PEFT Linear LoRA")
    if module.merged or module.disable_adapters:
        raise RuntimeError("sync requires active, unmerged LoRA adapters")
    base = module.get_base_layer()
    if type(base) is not torch.nn.Linear or module.fan_in_fan_out:
        raise RuntimeError("sync requires an unquantized, non-transposed Linear")
    adapters = list(module.active_adapters)
    if not adapters or any(a not in module.lora_A for a in adapters):
        raise RuntimeError("sync found missing active LoRA matrices")
    if getattr(module, "lora_variant", {}):
        raise RuntimeError("sync does not support LoRA variants")
    for adapter in adapters:
        if (getattr(module, "use_dora", {}).get(adapter, False)
                or module.lora_A[adapter].bias is not None
                or module.lora_B[adapter].bias is not None):
            raise RuntimeError("sync requires plain LoRA without adapter bias")

    # Keep only one exported projection plus a small FP32 row block in memory.
    # Autocast must not silently reduce the precision of the matrix product.
    with torch.no_grad(), torch.autocast(
            device_type=base.weight.device.type, enabled=False):
        merged = torch.empty_like(base.weight)
        for start in range(0, base.weight.shape[0], 256):
            stop = min(start + 256, base.weight.shape[0])
            block = base.weight[start:stop].detach().to(
                dtype=torch.float32, copy=True)
            for adapter in adapters:
                a = module.lora_A[adapter].weight.detach().float()
                b = module.lora_B[adapter].weight[start:stop].detach().float()
                block.addmm_(b, a, alpha=float(module.scaling[adapter]))
            merged[start:stop].copy_(block)
        if not torch.isfinite(merged).all().item():
            raise RuntimeError("LoRA export overflowed the destination dtype")
    return merged


def _patch_vllm_sync(trainer):
    gen = trainer.vllm_generation
    model = gen.model
    for attr in ("_push_param_to_vllm", "_fix_param_name_to_vllm", "_dist"):
        if not hasattr(gen, attr):
            raise RuntimeError(f"TRL's VLLMGeneration has no {attr}; this "
                               "patch is pinned to trl 1.9.2 internals")
    if (gen._dist.is_fsdp
            or getattr(trainer, "is_deepspeed_enabled", False)
            or trainer.accelerator.num_processes != 1):
        raise RuntimeError("patch covers the single-process path only; "
                           "FSDP/DeepSpeed take a different branch in "
                           "TRL's sync_weights")
    if not hasattr(model, "merge_adapter"):
        raise RuntimeError("expected a PEFT model")

    expected = _expected_adapted(model)
    counts = collections.Counter()
    for name, _ in _adapted_base_weights(model):
        counts[_classify_adapted(name)] += 1
    _check_adapted_counts(counts, "at startup", expected)
    n_expected = sum(counts.values())

    n_total = sum(p.numel() for p in model.parameters())
    n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
    frozen_violations = [n for n, p in model.named_parameters()
                         if p.requires_grad
                         and any(m in n for m in _MUST_STAY_FROZEN)]
    if frozen_violations:
        raise RuntimeError("these must stay frozen but require grad: "
                           f"{frozen_violations[:5]}")
    print("lora scope (adapted base weights per target):", flush=True)
    for key in _TARGET_MODULES:
        print(f"  {key}: {counts[key]} (expected {expected[key]})", flush=True)
    print(f"  total: {n_expected} of "
          f"{sum(1 for _ in model.named_parameters())} parameters", flush=True)
    print(f"trainable params: {n_train:,} / {n_total:,} "
          f"({100 * n_train / n_total:.4f}%); verified frozen: "
          f"{', '.join(_MUST_STAY_FROZEN)}", flush=True)

    @torch.no_grad()
    def sync_weights():
        if gen.mode == "colocate" and gen.enable_sleep_mode:
            gen.llm.wake_up(tags=["weights"])
        pushed = collections.Counter()
        with gen._dist.gather_params(list(model.parameters())):
            for module_name, module in model.named_modules():
                if not hasattr(module, "lora_A"):
                    continue
                name = _vllm_param_name(module_name + ".base_layer.weight")
                merged = _merged_weight_copy(module)
                pushed[_classify_adapted(name)] += 1
                gen._push_param_to_vllm(
                    gen._fix_param_name_to_vllm(name), merged)
                del merged
                bias = module.get_base_layer().bias
                if bias is not None:
                    name = _vllm_param_name(module_name + ".base_layer.bias")
                    pushed[_classify_adapted(name)] += 1
                    gen._push_param_to_vllm(
                        gen._fix_param_name_to_vllm(name), bias.detach().clone())
        _check_adapted_counts(pushed, "during sync (vLLM would be generating "
                                      "from a stale policy)", expected)
        # Weights moved, so KV computed under the old ones must not be reused.
        if gen.mode == "colocate":
            gen.llm.reset_prefix_cache()

    gen.sync_weights = sync_weights


def _build_venus_rows(rows, usable, excluded):
    return [
        {"prompt": build_prompt(row["question_content"], row["code_prompt"]),
         "problem_id": str(row["problem_id"])}
        for row in rows if str(row["problem_id"]) in usable
    ]


def _build_effibench_rows(rows, usable, excluded, fallback=False):
    """Consume native rows; only the Trainer/reward ID column is shared."""
    result = []
    for row in rows:
        pid = str(row["problem_idx"])
        if pid not in usable:
            continue
        try:
            prompt = build_effibench_prompt(row, fallback=fallback)
        except ValueError as exc:
            excluded[pid] = {"stage": "prompt", "reason": str(exc)[:500]}
            continue
        result.append({"prompt": prompt, "problem_id": pid})
    return result


def _build_dataset(limit, ctx, problem_ids="", *, report=None):
    """Intersect reward/prompt eligibility before applying the training limit.

    This is static validation, not a correctness audit of the stored tests.
    problem_id is the common Trainer-to-reward argument, including EffiBench.
    """
    if limit < 0:
        raise ValueError("--limit must be nonnegative")
    usable = ctx.usable_ids()
    wanted = None
    if problem_ids:
        requested = json.loads(Path(problem_ids).read_text())["problem_ids"]
        if not isinstance(requested, list) or any(
                isinstance(pid, bool) or not isinstance(pid, (str, int)) for pid in requested):
            raise ValueError("problem_ids must be a list of string/integer IDs")
        wanted = {str(pid) for pid in requested}
        usable = usable & wanted

    excluded = {pid: {"stage": "sandbox", "reason": reason}
                for pid, reason in ctx.excluded_problems.items()}
    native = load_dataset(ctx.dataset, split=ctx.split)
    builders = {"venus": _build_venus_rows, "effibench": _build_effibench_rows}
    if ctx.kind == "effibench":
        rows = _build_effibench_rows(native, usable, excluded, fallback=ctx.keep_all)
    else:
        rows = builders[ctx.kind](native, usable, excluded)
    eligible = {row["problem_id"] for row in rows}
    missing = sorted(wanted - eligible) if wanted is not None else []
    if missing:
        print(f"warning: requested IDs unavailable for {ctx.dataset}: {missing}", flush=True)
    if limit:
        rows = rows[:limit]
    details = {
        "dataset": ctx.dataset, "split": ctx.split,
        "dataset_fingerprint": getattr(native, "_fingerprint", None),
        "validation": "static_only", "source_count": len(native),
        "reward_usable_count": len(ctx.usable_ids()),
        "eligible_count_after_selection": len(eligible),
        "selected_count": len(rows),
        "problem_ids": [row["problem_id"] for row in rows],
        "excluded_problems": excluded, "unavailable_requested_ids": missing,
        "prompt_sha256": hashlib.sha256(
            json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
    }
    if report is not None:
        report.update(details)
    print(f"dataset={ctx.dataset}, reward_usable={details['reward_usable_count']}, "
          f"selected={len(rows)}, excluded={len(excluded)} (static checks)", flush=True)
    if not rows:
        raise ValueError(f"No training problems selected for {ctx.dataset}; "
                         f"excluded={len(excluded)}, unavailable_requested_ids={missing}")
    return Dataset.from_list(rows)


def _save_training_data_report(output_dir, report, resume=False):
    """Record the actual pool; prevent resuming against a different dataset."""
    path = Path(output_dir) / "training_data.json"
    if resume:
        if path.exists():
            previous = json.loads(path.read_text())
            keys = ("dataset", "split", "dataset_fingerprint", "problem_ids",
                    "prompt_sha256", "reference_bonus")
            changed = [key for key in keys if previous.get(key) != report.get(key)]
            if changed:
                raise ValueError(f"Resume training data/config changed: {changed}")
        elif report["dataset"] != _DATASET:
            raise ValueError("EffiBench resume requires the original training_data.json")
        else:
            print("warning: legacy Venus run has no training_data.json to compare", flush=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)
    print(f"Training data report: {path}", flush=True)


# Step of the checkpoint Trainer resumes from, via the same lookup it uses.
def _resume_step(output_dir):
    ckpt = get_last_checkpoint(output_dir) if Path(output_dir).is_dir() else None
    if ckpt is None:
        raise RuntimeError(f"--resume given but no checkpoint-N in {output_dir}")
    return int(Path(ckpt).name.split("-")[-1])


# On resume, advance RepeatSampler's generator past finished epochs so the
# resumed epoch reuses the uninterrupted run's shuffle, not epoch 1's.
def _patch_sampler_resume(trainer, epochs_done):
    orig = trainer._get_train_sampler

    def _sampler(*a, **kw):
        s = orig(*a, **kw)
        if epochs_done > 0 and getattr(s, "shuffle", False):
            for _ in range(epochs_done):
                torch.randperm(s.num_samples, generator=s.generator)
            print(f"resume: sampler generator advanced past {epochs_done} epoch(s)", flush=True)
        return s

    trainer._get_train_sampler = _sampler


def _parse_args(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", choices=("venus", "effibench"), default="venus")
    p.add_argument("--prepare_only", action="store_true",
                   help="validate/build training data and save its report without loading a model")
    p.add_argument("--model", default=_MODEL)
    # Qwen3 opens a <think> block unprompted. 0 makes the chat template close
    # an empty one in the prompt, so completions stay code and the reward
    # parser is unaffected. Inert on Qwen2.5, whose template ignores the flag.
    p.add_argument("--enable_thinking", type=int, default=0, choices=[0, 1])
    # Midrange-selected references (all cases, one loop); the wall-clock
    # t_ori_a100.json is not a drop-in (no i_ori field, needs reward_neo.py's
    # _METRIC = "wall").
    p.add_argument("--t_ori", default="reference_selection/result/references.json")
    p.add_argument("--output_dir", default="ckpt")
    # A group needs >= 2 passing siblings for any gradient: at ~65% pass rate
    # that is 70% of K=4 groups but ~99% of K=8.
    p.add_argument("--k", type=int, default=8)
    # 0, not 0.05: RLOO sums KL over the sequence, so a per-token GRPO
    # coefficient lands ~500x too large. beta=0 also skips the ref forward.
    p.add_argument("--beta", type=float, default=0.0, help="KL coefficient")
    # Entropy sat at 0.09-0.17, which is what makes the K samples so alike.
    p.add_argument("--temperature", type=float, default=1.0)
    # 1e-6 is a full-finetune scale; LoRA trains <1% of the params and needs
    # more.
    p.add_argument("--lr", type=float, default=1e-5)
    # Retained only to replay the superseded tanh form; scoring ignores it.
    p.add_argument("--speed_scale", type=float, default=_SPEED_SCALE)
    # Ordering is what matters: format < no_entity < test_error < s_min.
    p.add_argument("--s_min", type=float, default=_S_MIN)
    p.add_argument("--s_max_cap", type=float, default=_S_MAX_CAP)
    # tiered: F(C,G) + reference bonus; groupspeed: fail 0, pass 1 + 0.1 * min-max group speed (1 / wall time);
    # binary: 1 only if all tests pass, else 0 (correctness only).
    p.add_argument("--reward_mode", choices=("tiered", "groupspeed", "binary"), default="tiered")
    p.add_argument("--reference_bonus", type=float, default=None,
                   help="reference bonus: defaults to 0.08 for Venus, 0 for EffiBench")
    p.add_argument("--penalty_test_error", type=float,
                   default=_PENALTY_TEST_ERROR)
    p.add_argument("--penalty_no_entity", type=float,
                   default=_PENALTY_NO_ENTITY)
    p.add_argument("--penalty_format", type=float,
                   default=_PENALTY_FORMAT)
    p.add_argument("--n_repeat", type=int, default=_N_REPEAT)
    p.add_argument("--reward_workers", type=int, default=8)
    p.add_argument("--reward_log", default="reward_log.jsonl")
    # Separate from --reward_log, which is fixed-field and parsed elsewhere.
    p.add_argument("--completion_log", default=_COMPLETION_LOG_PATH,
                   help="dump every completion here")
    p.add_argument("--max_completion", type=int, default=1024)
    p.add_argument("--per_device", type=int, default=4)
    # per_device * grad_accum = completions per update; / K = problems/step.
    p.add_argument("--grad_accum", type=int, default=8)
    p.add_argument("--save_steps", type=int, default=50)
    # Measured: 0.35 peaked at 58.2GB of 80GB (dry run 7369783). Room above.
    p.add_argument("--vllm_mem", type=float, default=0.35)
    # vLLM sizes KV cache from max_position_embeddings (32768 here); prompt
    # plus completion runs ~2-3k.
    p.add_argument("--vllm_max_len", type=int, default=4096)
    # 1 trades ~20-30% train compute for activation memory; 7B needs it.
    p.add_argument("--grad_ckpt", type=int, default=1, choices=[0, 1])
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--limit", type=int, default=0, help="first N problems (dry run)")
    p.add_argument("--problem_ids", default="",
                   help="select_candidates.py json; train only on those ids")
    p.add_argument("--keep_all", type=int, default=0, choices=[0, 1],
                   help="1: train on every EffiBench row; no audited/static exclusions, fallback prompts")
    p.add_argument("--epochs", type=float, default=1.0)
    # Per generation batch, not per group. Turning it off does not restore
    # "weak step, small update": max_grad_norm is the real knob.
    p.add_argument("--normalize_advantages", type=int, default=0,
                   choices=[0, 1])
    # Dominates the effective step size; 0 disables clipping.
    p.add_argument("--max_grad_norm", type=float, default=1.0)
    # Constant: linear decay assumes a fixed target, but in RL the data
    # distribution moves with the policy. Pass "linear" to reproduce old runs.
    p.add_argument("--lr_scheduler", default="constant")
    # 0: dropout resamples per forward, perturbing the two log-prob passes.
    p.add_argument("--lora_dropout", type=float, default=0.0)
    p.add_argument("--max_steps", type=int, default=-1, help="stop early (dry run)")
    p.add_argument("--resume", action="store_true")
    # Gradient direction consistent across steps, or noise? See grad_probe.py.
    # Adds two fp32 copies of the trainable params.
    p.add_argument("--grad_probe", action="store_true")
    p.add_argument("--grad_probe_log", default="")
    p.add_argument("--grad_probe_steps", type=int, default=0,
                   help="stop training after N probed steps (0 = full run)")
    args = p.parse_args(argv)
    if args.limit < 0:
        p.error("--limit must be nonnegative")
    return args


def _make_training_reward(args, call_start=0):
    return make_reward_fn(
        dataset=args.dataset,
        t_ori_path=args.t_ori, speed_scale=args.speed_scale,
        n_repeat=args.n_repeat, max_workers=args.reward_workers,
        log_path=args.reward_log, completion_log_path=args.completion_log,
        s_min=args.s_min, s_max_cap=args.s_max_cap,
        penalty_test_error=args.penalty_test_error,
        penalty_no_entity=args.penalty_no_entity,
        penalty_format=args.penalty_format, reference_bonus=args.reference_bonus,
        call_start=call_start, keep_all=bool(args.keep_all),
        reward_mode=args.reward_mode)


def main():
    args = _parse_args()
    _call_start = _resume_step(args.output_dir) if args.resume else 0
    if args.resume:
        print(f"resume: checkpoint step {_call_start}, reward call index continues from it", flush=True)
    reward_fn = _make_training_reward(args, _call_start)
    args.reference_bonus = reward_fn.reference_bonus
    report = {"reward_mode": args.reward_mode,
              "reference_bonus": args.reference_bonus,
              "keep_all": bool(args.keep_all)}
    ds = _build_dataset(args.limit, reward_fn.ctx, args.problem_ids, report=report)
    _missing = sorted(set(ds["problem_id"]) - set(reward_fn.ctx.records)) if args.reference_bonus else []
    if _missing:
        raise ValueError(f"{len(_missing)} training problems have no reference in {args.t_ori}, e.g. {_missing[:5]}")
    _save_training_data_report(args.output_dir, report, args.resume)
    print(f"dataset={reward_fn.ctx.dataset}, reward_mode={args.reward_mode}, "
          f"reference_bonus={args.reference_bonus}", flush=True)
    if args.prepare_only:
        print("Data preparation complete; no model loaded or training performed", flush=True)
        return

    _per_step = args.per_device * args.grad_accum // args.k
    
    print(f"train problems: {len(ds)}, K={args.k}, "
          f"{args.per_device * args.grad_accum} completions/update "
          f"= {_per_step} problems/step, "
          f"normalize_advantages={bool(args.normalize_advantages)}, "
          f"lr={args.lr}, max_grad_norm={args.max_grad_norm}, "
          f"lora_dropout={args.lora_dropout}, "
          f"epochs={args.epochs}", flush=True)
    print(f"base model: {args.model}, "
          f"enable_thinking={bool(args.enable_thinking)}", flush=True)

    # An empty target list makes PEFT adapt nothing; an empty expectation
    # makes _patch_vllm_sync's per-suffix check pass on any scope at all.
    if not args.model:
        raise RuntimeError("no base model: _MODEL is empty and --model was "
                           "not given. It must be a dense model.")
    if not _TARGET_MODULES:
        raise RuntimeError(
            "_TARGET_MODULES is empty, so PEFT would adapt nothing. Fill it "
            "from the built graph -- run model.named_modules() on the "
            "installed transformers version and pick the projection "
            "suffixes.")

    peft_config = LoraConfig(
        task_type="CAUSAL_LM", r=32, lora_alpha=64,
        lora_dropout=args.lora_dropout,
        target_modules=_TARGET_MODULES)

    cfg = RLOOConfig(
        output_dir=args.output_dir,
        num_generations=args.k,
        beta=args.beta,
        # router_aux_loss_coef is inert: TRL gates it on output_router_logits,
        # which Qwen2Config does not expose.
        learning_rate=args.lr,
        temperature=args.temperature,
        top_p=1.0,
        normalize_advantages=bool(args.normalize_advantages),
        max_grad_norm=args.max_grad_norm,
        lr_scheduler_type=args.lr_scheduler,
        # One gradient pass per generation batch: no sample reuse.
        num_iterations=1,
        max_completion_length=args.max_completion,
        per_device_train_batch_size=args.per_device,
        gradient_accumulation_steps=args.grad_accum,
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        save_steps=args.save_steps,
        logging_steps=1,
        bf16=True,
        gradient_checkpointing=bool(args.grad_ckpt),
        use_vllm=True,
        vllm_mode="colocate",
        vllm_gpu_memory_utilization=args.vllm_mem,
        vllm_max_model_length=args.vllm_max_len,
        # No trust_remote_code: transformers and vLLM both ship qwen2 and
        # qwen3 in-tree and agree on module names.
        model_init_kwargs={"dtype": "bfloat16"},
        # Forwarded to apply_chat_template on the generation path.
        chat_template_kwargs={"enable_thinking": bool(args.enable_thinking)},
        seed=args.seed,
        report_to="none",
    )

    trainer = RLOOTrainer(
        model=args.model,
        reward_funcs=reward_fn,
        args=cfg,
        train_dataset=ds,
        peft_config=peft_config,
    )
    _patch_vllm_sync(trainer)
    if args.resume:
        _patch_sampler_resume(trainer, _call_start // (len(ds) // _per_step))
    if args.grad_probe:
        # Beside the reward log, not under output_dir (which holds ckpts).
        out = args.grad_probe_log or str(
            Path(args.output_dir).parent / "grad_probe.jsonl")
        print(f"grad probe -> {out}", flush=True)
        trainer.add_callback(GradProbe(trainer.model, out,
                                       stop_after=args.grad_probe_steps))
        
    trainer.train(resume_from_checkpoint=args.resume or None)

    trainer.save_model(f"{args.output_dir}/final")


if __name__ == "__main__":
    main()
