import argparse
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "train" / "src"))

from pilot.pilot_sample import build_effibench_prompt
from reward_neo import RewardContext

N_EXPERTS = 64
TOP_K = 6
FIRST_MOE_LAYER = 1
RAMP = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
RATIO_EDGES = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0]


# EffiBench training pool, built the same way as the trainer.
def _load_pool():
    from datasets import load_dataset

    ctx = RewardContext(dataset="effibench")
    usable = ctx.usable_ids()
    rows = []
    for row in load_dataset(ctx.dataset, split=ctx.split):
        pid = str(row["problem_idx"])
        if pid not in usable:
            continue
        try:
            rows.append((pid, build_effibench_prompt(row)))
        except ValueError:
            continue
    return rows


# Sample K answers per problem with vLLM and count routed experts on completion tokens.
def _sample(args, out):
    from vllm import LLM, SamplingParams

    rows = _load_pool()
    print(f"pool: {len(rows)} problems, K={args.k}", flush=True)
    llm = LLM(model=args.model, gpu_memory_utilization=args.gpu_mem,
              max_model_len=args.max_model_len, seed=args.seed,
              enable_return_routed_experts=True)
    params = SamplingParams(n=args.k, temperature=args.temperature, top_p=1.0,
                            max_tokens=args.max_tokens)
    counts, pids, kidx = [], [], []
    with (out / "completions.jsonl").open("w") as f:
        for start in range(0, len(rows), args.batch_size):
            batch = rows[start:start + args.batch_size]
            outputs = llm.chat([prompt for _, prompt in batch], params)
            for (pid, _), output in zip(batch, outputs):
                for k, answer in enumerate(output.outputs):
                    routed = answer.routed_experts
                    if not counts:
                        print(f"first answer: prompt {len(output.prompt_token_ids)} tokens, "
                              f"completion {len(answer.token_ids)} tokens, "
                              f"routed_experts {routed.shape}", flush=True)
                    routed = routed[len(routed) - (len(answer.token_ids) - 1):].astype(np.int64)
                    layer = np.arange(routed.shape[1])[None, :, None]
                    flat = (layer * N_EXPERTS + routed).ravel()
                    cnt = np.bincount(flat, minlength=routed.shape[1] * N_EXPERTS)
                    counts.append(cnt.reshape(-1, N_EXPERTS)[FIRST_MOE_LAYER:].astype(np.uint16))
                    pids.append(pid)
                    kidx.append(k)
                    f.write(json.dumps({"problem_id": pid, "k_index": k,
                                        "completion": answer.text,
                                        "finish_reason": answer.finish_reason,
                                        "n_tokens": len(answer.token_ids)}) + "\n")
            print(f"sampled {min(start + args.batch_size, len(rows))}/{len(rows)} problems",
                  flush=True)
    np.savez_compressed(out / "per_completion_counts.npz", counts=np.stack(counts),
                        problem_id=np.array(pids), k_index=np.array(kidx))


# Heatmap of each expert's load relative to uniform (1.0 = 1/64 of selections).
def _svg(ratio):
    n_layers = ratio.shape[0]
    cell, gap, left, top = 12, 2, 70, 40
    width = left + N_EXPERTS * (cell + gap) + 20
    height = top + n_layers * (cell + gap) + 90
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             'font-family="sans-serif" font-size="11">',
             f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
             f'<text x="{left}" y="20" font-size="13" fill="#1f1f1f">'
             'Routed-expert load on completion tokens (share x 64; 1.0 = uniform)</text>']
    for e in range(0, N_EXPERTS, 8):
        x = left + e * (cell + gap) + cell / 2
        parts.append(f'<text x="{x}" y="{top - 6}" text-anchor="middle" fill="#5f5f5f">{e}</text>')
    for li in range(n_layers):
        y = top + li * (cell + gap)
        parts.append(f'<text x="{left - 8}" y="{y + cell - 2}" text-anchor="end" '
                     f'fill="#5f5f5f">L{li + FIRST_MOE_LAYER}</text>')
        for e in range(N_EXPERTS):
            r = ratio[li, e]
            color = RAMP[int(np.searchsorted(RATIO_EDGES, r, side="right"))]
            x = left + e * (cell + gap)
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" '
                         f'fill="{color}"><title>layer {li + FIRST_MOE_LAYER}, expert {e}: '
                         f'{r:.2f}x uniform</title></rect>')
    y = top + n_layers * (cell + gap) + 30
    labels = ["<0.5"] + [f"{a}-{b}" for a, b in zip(RATIO_EDGES, RATIO_EDGES[1:])] + [f">={RATIO_EDGES[-1]}"]
    for i, (color, label) in enumerate(zip(RAMP, labels)):
        x = left + i * 90
        parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{x + cell + 6}" y="{y + cell - 2}" fill="#1f1f1f">{label}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


# Per-layer ranking, summary table and heatmap from the saved counts.
def _report(out):
    data = np.load(out / "per_completion_counts.npz")
    total = data["counts"].astype(np.int64).sum(0)
    n_tokens = int(total[0].sum()) // TOP_K
    share = total / total.sum(1, keepdims=True)
    order = np.argsort(-share, axis=1)
    layers = {}
    lines = [f"completions: {len(data['k_index'])}, completion tokens: {n_tokens}", "",
             "| layer | top-8 experts (share x 64) | top-1 | top-2 | top-4 | top-8 |",
             "|---|---|---|---|---|---|"]
    for li in range(share.shape[0]):
        layer = li + FIRST_MOE_LAYER
        ranked = [[int(e), int(total[li, e]), float(share[li, e])] for e in order[li]]
        layers[str(layer)] = ranked
        top = ", ".join(f"{e} ({s * N_EXPERTS:.1f})" for e, _, s in ranked[:8])
        cum = np.cumsum([s for _, _, s in ranked])
        lines.append(f"| {layer} | {top} | {cum[0]:.1%} | {cum[1]:.1%} | {cum[3]:.1%} | {cum[7]:.1%} |")
    (out / "expert_counts.json").write_text(json.dumps(
        {"n_completions": len(data["k_index"]), "n_tokens": n_tokens,
         "layers": layers}, indent=1) + "\n")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    (out / "expert_load.svg").write_text(_svg(share * N_EXPERTS))
    print("\n".join(lines), flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--stage", choices=["sample", "report"], required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct")
    p.add_argument("--out_dir", required=True)
    p.add_argument("--k", type=int, default=8)
    p.add_argument("--temperature", type=float, default=1.0)
    p.add_argument("--max_tokens", type=int, default=1024)
    p.add_argument("--max_model_len", type=int, default=4096)
    p.add_argument("--gpu_mem", type=float, default=0.85)
    p.add_argument("--batch_size", type=int, default=110)
    p.add_argument("--seed", type=int, default=3)
    args = p.parse_args()
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if args.stage == "sample":
        _sample(args, out)
    else:
        _report(out)


if __name__ == "__main__":
    main()
