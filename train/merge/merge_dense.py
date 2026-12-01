"""Merge LoRA adapter checkpoints of a dense base into full-weight models.

Dense counterpart of merge_lora.py, which is MoE-only: merge_one there calls
peft_moe_compat.disable_moe_target_remap unconditionally, and that helper
raises when the model_type is absent from PEFT's remap table. Qwen2 is a dense
architecture and never was in that table, so merge_lora.py cannot merge these
adapters even with --model -- hence a separate entry point rather than a flag.

Everything else is shared with merge_lora.py by import, so the adapter-applied
check and the checkpoint discovery stay in one place.

    python merge/merge_dense.py --ckpt_dir training_result/dense_7394720/ckpt \
        --only checkpoint-735 --out_dir training_result/dense_7394720/merged
"""

import argparse
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

from merge_lora import _check_adapter_applied, _find_adapters, _smoke_test

_MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"

_MOE_MODEL_TYPES = ("deepseek_v2", "deepseek_v3", "qwen2_moe", "qwen3_moe")


def merge_one(base_name, adapter_dir, out_dir):
    print(f"merging {adapter_dir} -> {out_dir}", flush=True)
    model = AutoModelForCausalLM.from_pretrained(base_name, dtype=torch.bfloat16)
    _assert_dense(model, base_name)
    model = PeftModel.from_pretrained(model, adapter_dir)
    _check_adapter_applied(model, adapter_dir)
    model = model.merge_and_unload()
    model.save_pretrained(out_dir, safe_serialization=True)
    AutoTokenizer.from_pretrained(base_name).save_pretrained(out_dir)


def _assert_dense(model, base_name):
    """Refuse an MoE base here; it needs merge_lora.py's remap patch."""
    model_type = model.config.model_type
    if model_type in _MOE_MODEL_TYPES:
        raise SystemExit(
            f"{base_name} is model_type {model_type!r}, an MoE architecture: "
            "merging it without peft_moe_compat.disable_moe_target_remap drops "
            "the shared-expert training. Use merge_lora.py instead.")
    print(f"dense base confirmed: {base_name} (model_type {model_type!r})",
          flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=_MODEL)
    p.add_argument("--ckpt_dir", default="ckpt")
    p.add_argument("--out_dir", default="merged")
    p.add_argument("--only", default="", help="merge just this checkpoint name")
    p.add_argument("--smoke_test", action="store_true",
                   help="vLLM-load each merged model (needs GPU)")
    args = p.parse_args()

    adapters = _find_adapters(args.ckpt_dir)
    if args.only:
        adapters = [a for a in adapters if a.name == args.only]
        if not adapters:
            raise SystemExit(
                f"no checkpoint named {args.only!r} under {args.ckpt_dir}; "
                f"have {[a.name for a in _find_adapters(args.ckpt_dir)]}")
    if not adapters:
        raise SystemExit(f"no adapters found under {args.ckpt_dir}")
    print(f"adapters: {[a.name for a in adapters]}")

    for adp in adapters:
        out = Path(args.out_dir) / adp.name
        if (out / "model.safetensors.index.json").exists():
            print(f"skip {adp.name}: already merged")
            continue
        merge_one(args.model, adp, out)
        if args.smoke_test:
            _smoke_test(out)
    print("done")


if __name__ == "__main__":
    main()
