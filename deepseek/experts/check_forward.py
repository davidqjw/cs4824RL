import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "train" / "src"))

import torch
from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer

from expert_tuning import attach_experts, sync_fused, top_experts
from pilot.pilot_sample import build_effibench_prompt


# Logit diffs on padded EffiBench prompts, real tokens only.
def _report(name, ref, out, mask):
    diff = (ref - out).abs()[mask]
    agree = (ref.argmax(-1) == out.argmax(-1))[mask].float().mean()
    print(f"{name}: max |dlogit| {diff.max():.4g}, mean {diff.mean():.4g}, argmax agree {agree:.4%}", flush=True)


# One-off check with untouched copies: the tuned (grad) path should match the
# native forward up to kernel rounding, and the synced no-grad path exactly.
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct")
    p.add_argument("--expert_counts", required=True)
    p.add_argument("--top_n", type=int, default=52)
    p.add_argument("--n_prompts", type=int, default=4)
    args = p.parse_args()

    tok = AutoTokenizer.from_pretrained(args.model, padding_side="left")
    texts = []
    for row in load_dataset("DONG19/EffiBench", split="train"):
        try:
            messages = build_effibench_prompt(row)
        except ValueError:
            continue
        texts.append(tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True))
        if len(texts) == args.n_prompts:
            break
    batch = tok(texts, return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
    mask = batch["attention_mask"].bool()

    model = AutoModelForCausalLM.from_pretrained(args.model, dtype=torch.bfloat16, device_map="cuda")
    with torch.no_grad():
        ref = model(**batch).logits.float()
    embeds = model.get_input_embeddings()(batch["input_ids"]).detach().requires_grad_()
    native_grad = model(inputs_embeds=embeds, attention_mask=batch["attention_mask"]).logits.detach().float()
    attach_experts(model, top_experts(args.expert_counts, args.top_n))
    tuned = model(inputs_embeds=embeds, attention_mask=batch["attention_mask"]).logits.detach().float()
    sync_fused(model)
    with torch.no_grad():
        synced = model(**batch).logits.float()
    _report("native grad vs native no-grad", ref, native_grad, mask)
    _report("tuned path vs native grad", native_grad, tuned, mask)
    _report("synced no-grad vs native", ref, synced, mask)

    n = int(mask[0].sum())
    with torch.no_grad():
        alone = model(input_ids=batch["input_ids"][:1, -n:]).logits.float()
    _report("native prompt 0 alone vs in batch (baseline noise)", ref[:1, -n:], alone, mask[:1, -n:])

    moe = model.model.layers[21].mlp
    captured = []
    hook = moe.register_forward_pre_hook(lambda m, inp: captured.append(inp[0]))
    with torch.no_grad():
        model(**batch)
    hook.remove()
    h = captured[0]
    with torch.no_grad():
        a = type(moe).forward(moe, h).float()
    b = moe(h.clone().requires_grad_()).detach().float()
    print(f"layer 21 MoE, same input: relative error {(a - b).norm() / a.norm():.3e}", flush=True)
    print(f"peak VRAM GiB: {torch.cuda.max_memory_allocated() / 2**30:.1f}", flush=True)


if __name__ == "__main__":
    main()
