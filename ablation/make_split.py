"""Build the held-out test set and the three training pools for one base model.

Offline: reads the base model's saved samples (train/subset/result/<model>/pass1_*/
measurements.jsonl.gz, 880 problems x 32 answers) and needs no GPU.

    python ablation/make_split.py --model_tag qwen2.5_1.5b

Strata, from the base model's 32 answers per problem:
    spread   : >= 6 answers pass and ln(max_instr / min_instr) >= ln(1.25)
    solvable : >= 1 answer passes, not in spread
    unsolved : no answer passes
The test set takes the same fraction of every stratum, so it is a stratified
random sample of the whole pool. No training pool contains a test problem.
"""

import argparse
import gzip
import hashlib
import json
import math
import random
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SOURCES = {
    "qwen2.5_1.5b": "train/subset/result/qwen2.5_1.5b/pass1_n555/measurements.jsonl.gz",
    "qwen2.5_0.5b": "train/subset/result/qwen2.5_0.5b/pass1_n258/measurements.jsonl.gz",
}
_MODELS = {
    "qwen2.5_1.5b": "Qwen/Qwen2.5-Coder-1.5B-Instruct",
    "qwen2.5_0.5b": "Qwen/Qwen2.5-Coder-0.5B-Instruct",
}


# Instruction counts of the passing answers, per problem.
def _passing_instr(path):
    passing = {}
    with gzip.open(path, "rt") as f:
        for line in f:
            rec = json.loads(line)
            ok = passing.setdefault(str(rec["problem_id"]), [])
            if rec["status"] == "ok" and rec["i_gen"]:
                ok.append(rec["i_gen"])
    return passing


def _stratum(instr, min_pass, min_spread):
    if not instr:
        return "unsolved"
    if len(instr) >= min_pass and math.log(max(instr) / min(instr)) >= min_spread:
        return "spread"
    return "solvable"


def _write(path, model, rule, ids):
    ids = sorted(ids, key=int)
    path.write_text(json.dumps({"model": model, "rule": rule, "n_selected": len(ids),
                                "problem_ids": ids}, indent=2) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model_tag", choices=sorted(_SOURCES), required=True)
    p.add_argument("--out_dir", default="")
    p.add_argument("--test_frac", type=float, default=0.2)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--min_pass", type=int, default=6)
    p.add_argument("--min_ratio", type=float, default=1.25,
                   help="spread stratum needs max_instr / min_instr >= this")
    args = p.parse_args()

    source = _ROOT / _SOURCES[args.model_tag]
    out = Path(args.out_dir) if args.out_dir else _ROOT / "ablation" / "split" / args.model_tag
    out.mkdir(parents=True, exist_ok=True)
    model = _MODELS[args.model_tag]

    passing = _passing_instr(source)
    strata = {"spread": [], "solvable": [], "unsolved": []}
    for pid in sorted(passing, key=int):
        strata[_stratum(passing[pid], args.min_pass, math.log(args.min_ratio))].append(pid)

    rng = random.Random(args.seed)
    test = {}
    for name in ("spread", "solvable", "unsolved"):
        test[name] = set(rng.sample(strata[name], round(args.test_frac * len(strata[name]))))
    test_ids = set().union(*test.values())
    train = {name: [pid for pid in ids if pid not in test_ids] for name, ids in strata.items()}

    spread_rule = (f">= {args.min_pass} of 32 base answers pass and "
                   f"max_instr / min_instr >= {args.min_ratio}")
    held_out = f"; held-out test problems removed (seed {args.seed})"
    _write(out / "test.json", model,
           f"stratified {args.test_frac:.0%} of every stratum (seed {args.seed})", test_ids)
    _write(out / "train_full.json", model, "all pool problems" + held_out,
           train["spread"] + train["solvable"] + train["unsolved"])
    _write(out / "train_pass1.json", model, ">= 1 of 32 base answers pass" + held_out,
           train["spread"] + train["solvable"])
    _write(out / "train_spread.json", model, spread_rule + held_out, train["spread"])
    # Stratum of every pool problem, for per-stratum results on the test set.
    (out / "strata.json").write_text(json.dumps(
        {"model": model, "rule": {"spread": spread_rule,
                                  "solvable": ">= 1 of 32 base answers pass, not in spread",
                                  "unsolved": "no base answer passes"},
         "strata": strata}, indent=2) + "\n")

    meta = {
        "model": model, "source": _SOURCES[args.model_tag],
        "source_md5": hashlib.md5(source.read_bytes()).hexdigest(),
        "seed": args.seed, "test_frac": args.test_frac,
        "min_pass": args.min_pass, "min_ratio": args.min_ratio,
        "n_pool": len(passing),
        "strata": {name: len(ids) for name, ids in strata.items()},
        "test": {name: len(ids) for name, ids in test.items()},
        "n_test": len(test_ids),
        "n_train_full": sum(len(ids) for ids in train.values()),
        "n_train_pass1": len(train["spread"]) + len(train["solvable"]),
        "n_train_spread": len(train["spread"]),
    }
    (out / "split_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
