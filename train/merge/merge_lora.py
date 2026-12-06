import argparse
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

from peft_moe_compat import disable_moe_target_remap

_MODEL = "deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct"


def merge_one(base_name, adapter_dir, out_dir):
    print(f"merging {adapter_dir} -> {out_dir}", flush=True)
    model = AutoModelForCausalLM.from_pretrained(base_name, dtype=torch.bfloat16)
    disable_moe_target_remap(model.config.model_type)
    model = PeftModel.from_pretrained(model, adapter_dir).merge_and_unload()
    model.save_pretrained(out_dir, safe_serialization=True)
    AutoTokenizer.from_pretrained(base_name).save_pretrained(out_dir)


def find_adapters(ckpt_dir):
    root = Path(ckpt_dir)
    dirs = sorted(root.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))
    if (root / "final").is_dir():
        dirs.append(root / "final")
    return dirs


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=_MODEL)
    p.add_argument("--ckpt_dir", default="ckpt")
    p.add_argument("--out_dir", default="merged")
    p.add_argument("--only", default="")
    args = p.parse_args()

    adapters = find_adapters(args.ckpt_dir)
    if args.only:
        adapters = [a for a in adapters if a.name == args.only]
    print(f"adapters: {[a.name for a in adapters]}")

    for adp in adapters:
        out = Path(args.out_dir) / adp.name
        if (out / "model.safetensors.index.json").exists():
            print(f"skip {adp.name}: already merged")
            continue
        merge_one(args.model, adp, out)
    print("done")


if __name__ == "__main__":
    main()
