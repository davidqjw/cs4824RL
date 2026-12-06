"""Sample K answers per held-out problem and measure them in the training sandbox.

Reuses the generate/measure stages of train/subset/select_subset.py, restricted to
the held-out test problems. Run the two stages as separate processes so vLLM has
released the GPU and its workers before the sandbox starts:

    python ablation/eval_heldout.py --stage generate --model <hf id or merged dir> \
        --test_ids ablation/split/qwen2.5_1.5b/test.json --out_dir <dir>
    python ablation/eval_heldout.py --stage measure  <same arguments>

Writes <out_dir>/completions.jsonl and <out_dir>/measurements.jsonl (one record per
answer: problem_id, k_index, status, i_gen). The default seed differs from the
subset-selection seed (3), so the base model's test answers are a fresh draw and not
the ones the strata were built from.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "train" / "subset"))

import select_subset as ss


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--stage", choices=("generate", "measure"), required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--test_ids", required=True)
    p.add_argument("--out_dir", required=True)
    p.add_argument("--k", type=int, default=64)
    p.add_argument("--seed", type=int, default=1234)
    p.add_argument("--temperature", type=float, default=1.0)
    p.add_argument("--max_tokens", type=int, default=1024)
    p.add_argument("--max_model_len", type=int, default=4096)
    p.add_argument("--gpu_mem", type=float, default=0.9)
    p.add_argument("--batch_size", type=int, default=64)
    p.add_argument("--workers", type=int, default=28)
    args = p.parse_args()

    wanted = {str(pid) for pid in json.loads(Path(args.test_ids).read_text())["problem_ids"]}
    ctx, rows = ss._load_pool()
    rows = [row for row in rows if row["problem_id"] in wanted]
    missing = sorted(wanted - {row["problem_id"] for row in rows}, key=int)
    if missing:
        raise SystemExit(f"{len(missing)} test problems are not in the training pool, "
                         f"e.g. {missing[:5]}")
    print(f"held-out: {len(rows)} problems x {args.k} answers, model {args.model}", flush=True)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    ss._check_meta(args, out, ss._pool_sha256(rows))
    if args.stage == "generate":
        ss._generate(args, rows, out)
    else:
        ss._measure(args, ctx, rows, out)


if __name__ == "__main__":
    main()
