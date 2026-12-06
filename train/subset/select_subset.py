

import argparse
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(_SRC))

from pilot.pilot_sample import build_effibench_prompt
from reward_neo import RewardContext

META_KEYS = ("model", "k", "seed", "temperature", "max_tokens")


# Build the training pool and chat prompts exactly as train_rloo_neo._build_effibench_rows.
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
            rows.append({"prompt": build_effibench_prompt(row), "problem_id": pid})
        except ValueError:
            continue
    return ctx, rows


# Hash the pool the way train_rloo_neo records prompt_sha256 in training_data.json.
def _pool_sha256(rows):
    return hashlib.sha256(
        json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


# Read JSONL records keyed by (problem_id, k_index); unreadable lines are skipped.
def _read_jsonl(path):
    records = {}
    if not path.exists():
        return records
    for line in path.read_text().splitlines():
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        records[(rec["problem_id"], rec["k_index"])] = rec
    return records


# Open a JSONL file for appending, first terminating a truncated last line.
def _open_append(path):
    if path.exists() and path.stat().st_size > 0:
        with path.open("rb") as f:
            f.seek(-1, 2)
            needs_newline = f.read(1) != b"\n"
        if needs_newline:
            with path.open("a") as f:
                f.write("\n")
    return path.open("a", encoding="utf-8")


# Refuse to mix answers from different models or sampling settings in one directory.
def _check_meta(args, out, pool_sha):
    meta = {key: getattr(args, key) for key in META_KEYS}
    meta["pool_sha256"] = pool_sha
    path = out / "meta.json"
    if path.exists():
        old = json.loads(path.read_text())
        changed = [key for key in meta if old.get(key) != meta[key]]
        if changed:
            raise SystemExit(f"{path} differs on {changed}; use a new --out_dir")
    else:
        path.write_text(json.dumps(meta, indent=2) + "\n")


# Per-problem sampling seed, independent of batch order and resumes.
def _problem_seed(seed, pid):
    return int(hashlib.sha256(f"{seed}:{pid}".encode()).hexdigest()[:8], 16)


# Sample K answers per problem with the training sampling settings.
def _generate(args, rows, out):
    path = out / "completions.jsonl"
    done = _read_jsonl(path)
    prompts = {row["problem_id"]: row["prompt"] for row in rows}
    todo = [pid for pid in prompts if any((pid, k) not in done for k in range(args.k))]
    print(f"generate: {len(todo)} of {len(prompts)} problems left", flush=True)
    if not todo:
        return
    from vllm import LLM, SamplingParams

    llm = LLM(model=args.model, gpu_memory_utilization=args.gpu_mem,
              max_model_len=args.max_model_len, seed=args.seed)
    with _open_append(path) as f:
        for start in range(0, len(todo), args.batch_size):
            batch = todo[start:start + args.batch_size]
            params = [SamplingParams(n=args.k, temperature=args.temperature, top_p=1.0,
                                     max_tokens=args.max_tokens,
                                     seed=_problem_seed(args.seed, pid)) for pid in batch]
            outputs = llm.chat([prompts[pid] for pid in batch], params)
            if len(outputs) != len(batch):
                raise RuntimeError("vLLM returned an incomplete batch")
            for pid, output in zip(batch, outputs):
                if len(output.outputs) != args.k:
                    raise RuntimeError(f"incomplete generation for problem {pid}")
                for k, answer in enumerate(output.outputs):
                    if (pid, k) in done:
                        continue
                    f.write(json.dumps({"problem_id": pid, "k_index": k,
                                        "completion": answer.text,
                                        "finish_reason": answer.finish_reason}) + "\n")
            f.flush()
            print(f"generate: {min(start + args.batch_size, len(todo))}/{len(todo)} problems",
                  flush=True)


# Score one answer with the training reward context; keep only the status fields.
def _score_one(ctx, rec):
    try:
        _unused, info = ctx.score(rec["problem_id"], rec["completion"])
    except Exception as exc:
        info = {"status": "reward_error", "error": repr(exc)}
    error = info.get("error")
    return {"problem_id": rec["problem_id"], "k_index": rec["k_index"],
            "status": info["status"], "i_gen": info.get("i_gen"),
            "error": str(error)[:200] if error else None}


# Run every saved answer through the sandbox in parallel.
def _measure(args, ctx, rows, out):
    completions = _read_jsonl(out / "completions.jsonl")
    expected = {(row["problem_id"], k) for row in rows for k in range(args.k)}
    if not expected <= set(completions):
        raise SystemExit(f"{len(expected - set(completions))} answers missing; "
                         "rerun --stage generate")
    path = out / "measurements.jsonl"
    done = _read_jsonl(path)
    todo = [completions[key] for key in sorted(expected - set(done))]
    print(f"measure: {len(todo)} of {len(expected)} answers left, "
          f"{args.workers} workers", flush=True)
    with _open_append(path) as f, ThreadPoolExecutor(args.workers) as ex:
        for i, res in enumerate(ex.map(lambda rec: _score_one(ctx, rec), todo), 1):
            f.write(json.dumps(res) + "\n")
            if i % 500 == 0 or i == len(todo):
                f.flush()
                print(f"measure: {i}/{len(todo)}", flush=True)


# Keep problems whose passing-answer count lies in [min_pass, max_pass].
def _select(args, rows, out):
    measurements = _read_jsonl(out / "measurements.jsonl")
    pool = [row["problem_id"] for row in rows]
    n_pass = {pid: 0 for pid in pool}
    statuses = Counter()
    for pid in pool:
        for k in range(args.k):
            rec = measurements.get((pid, k))
            if rec is None:
                raise SystemExit(f"problem {pid} answer {k} not measured; rerun --stage measure")
            statuses[rec["status"]] += 1
            n_pass[pid] += rec["status"] == "ok"
    max_pass = args.k if args.max_pass is None else args.max_pass
    keep = [pid for pid in pool if args.min_pass <= n_pass[pid] <= max_pass]
    rule = (f">= {args.min_pass} of {args.k} answers pass" if max_pass >= args.k
            else f"{args.min_pass}-{max_pass} of {args.k} answers pass")
    (out / "per_problem_pass.json").write_text(json.dumps(n_pass, indent=2) + "\n")
    (out / "subset_pass.json").write_text(json.dumps(
        {"model": args.model, "k": args.k, "seed": args.seed,
         "min_pass": args.min_pass, "max_pass": max_pass, "n_pool": len(pool),
         "rule": rule,
         "n_selected": len(keep), "problem_ids": keep}, indent=2) + "\n")
    bins = Counter("0" if n == 0 else "all" if n == args.k else
                   "1-3" if n <= 3 else f"4-{args.k - 1}" for n in n_pass.values())
    print(f"select: pool {len(pool)}, kept {len(keep)} ({len(keep) / len(pool):.1%})")
    print(f"select: problems by passing answers out of {args.k}: {dict(bins)}")
    print(f"select: answer statuses {dict(statuses)}")
    if len(keep) % 2:
        print("select: note: odd subset size; training uses 2 problems per step")
    print(f"select: wrote {out}/subset_pass.json", flush=True)


# Parse command-line arguments.
def _parse_args():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--stage", choices=("generate", "measure", "select", "check"), required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--out_dir", required=True)
    p.add_argument("--k", type=int, default=32)
    p.add_argument("--seed", type=int, default=3)
    p.add_argument("--temperature", type=float, default=1.0)
    p.add_argument("--max_tokens", type=int, default=1024)
    p.add_argument("--max_model_len", type=int, default=4096)
    p.add_argument("--gpu_mem", type=float, default=0.9)
    p.add_argument("--batch_size", type=int, default=64)
    p.add_argument("--workers", type=int, default=28)
    p.add_argument("--min_pass", type=int, default=1)
    p.add_argument("--max_pass", type=int, default=None)
    return p.parse_args()


# Dispatch one stage; "check" only builds the pool and prints its hash.
def main():
    args = _parse_args()
    ctx, rows = _load_pool()
    pool_sha = _pool_sha256(rows)
    print(f"pool: {len(rows)} problems, prompt_sha256 {pool_sha}", flush=True)
    if args.stage == "check":
        return
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    _check_meta(args, out, pool_sha)
    if args.stage == "generate":
        _generate(args, rows, out)
    elif args.stage == "measure":
        _measure(args, ctx, rows, out)
    else:
        _select(args, rows, out)


if __name__ == "__main__":
    main()
