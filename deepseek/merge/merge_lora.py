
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
    model = PeftModel.from_pretrained(model, adapter_dir)
    _check_adapter_applied(model, adapter_dir)
    model = model.merge_and_unload()
    model.save_pretrained(out_dir, safe_serialization=True)
    AutoTokenizer.from_pretrained(base_name).save_pretrained(out_dir)


def _check_adapter_applied(model, adapter_dir):
    """Every LoRA module in the checkpoint must have been wrapped on load.

    PeftModel.from_pretrained reports a mismatch as a UserWarning and carries
    on, so a checkpoint whose modules were retargeted merges into a model that
    silently lacks part of its training. Compare what the adapter file holds
    against what the model ended up wrapping."""
    from safetensors import safe_open
    with safe_open(Path(adapter_dir) / "adapter_model.safetensors",
                   framework="pt") as f:
        saved = {k.split(".lora_A.")[0].removeprefix("base_model.model.")
                 for k in f.keys() if ".lora_A." in k}
    wrapped = {n.removeprefix("base_model.model.").rsplit(".lora_A.", 1)[0]
               for n, _ in model.named_parameters() if ".lora_A." in n}
    missing = saved - wrapped
    if missing:
        raise SystemExit(
            f"{len(missing)} adapted modules in {adapter_dir} were not applied "
            f"to the model, e.g. {sorted(missing)[:3]}; the merge would drop "
            "their training")
    print(f"adapter applied to all {len(saved)} modules it was trained on",
          flush=True)


def _find_adapters(ckpt_dir):
    root = Path(ckpt_dir)
    dirs = sorted(root.glob("checkpoint-*"),
                  key=lambda p: int(p.name.split("-")[1]))
    if (root / "final").is_dir():
        dirs.append(root / "final")
    return [d for d in dirs if (d / "adapter_model.safetensors").exists()]


def _smoke_test(merged_dir):
    from vllm import LLM, SamplingParams
    llm = LLM(model=str(merged_dir), gpu_memory_utilization=0.85)
    out = llm.chat([[{"role": "user", "content": "Write a Python one-liner "
                      "that sums a list."}]],
                   SamplingParams(temperature=0.0, max_tokens=64))
    print(f"smoke output: {out[0].outputs[0].text[:120]!r}")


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
