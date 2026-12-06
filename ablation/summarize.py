"""Collect everything the report needs from ablation_result/ into one summary.

    python ablation/summarize.py     # reads ablation_result/, writes ablation_result/summary/

Needs no GPU and only the standard library. Arms that have not finished are skipped.

Sections of the summary:
    Setup as run       what each training job actually ran with, read from its snapshot,
                       trainer state and log; lists every parameter that differs from B
    Training           how pass rate, format errors and instruction counts moved on the
                       training problems, plus entropy, length and gradient norm
    Held-out, EvalPerf every arm against the base model and against the baseline arm B
    By stratum         held-out pass@1 inside each stratum of the split
    Answer status      what the held-out answers failed on

Held-out metrics (per problem, K answers each):
    pass@1        mean fraction of passing answers over all test problems
    solved@K      problems with at least one passing answer among the first K, where K
                  is the smallest number of answers any arm has (more answers solve more)
    d_pass        pass@1 minus the reference's, paired by problem
    instr_saved   on problems where both models have >= --min_pass passing answers:
                  1 - geometric mean of (median instr of this arm / median instr of
                  the reference). Positive = fewer CPU instructions than the reference.
                  A few problems where the algorithm changes dominate this mean.
    faster_prob   on the same problems: probability that a random passing answer of
                  this arm uses fewer instructions than a random passing answer of
                  the reference (ties count half), averaged over problems. 50 = no
                  difference. Bounded, so outlier problems cannot dominate it.
    beat_canon    share of passing answers that use fewer instructions than the
                  canonical solution, averaged over the problems this arm solves
EvalPerf metrics: pass@1 over all tasks; d_DPS and d_DPS_norm paired over the tasks
profiled for both models (the summary DPS of two models covers different tasks).

Intervals are 95% bootstrap intervals over problems or tasks. They describe the
sampling of test problems, not the run-to-run variation of training: each arm was
trained once.
"""

import argparse
import gzip
import json
import math
import random
import re
import statistics
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_MODEL_TAG = "qwen2.5_1.5b"
_ARMS = ("base", "B", "R0", "P1", "P2", "D1", "D2")
_ARM_NOTE = {
    "base": "base model, no training",
    "B": "baseline: spread pool, correctness + efficiency, attention + MLP",
    "R0": "reward: correctness only",
    "P1": "LoRA: attention only",
    "P2": "LoRA: MLP only",
    "D1": "data: full pool",
    "D2": "data: base-solvable pool",
}
_STRATA = ("spread", "solvable", "unsolved")
# Held-out answer statuses, grouped for the breakdown table.
_STATUS_COLS = (("pass", ("ok",)), ("wrong answer", ("wrong_answer",)),
                ("runtime error", ("runtime_error",)), ("timeout / oom", ("timeout", "oom")),
                ("syntax", ("syntax_error", "unparseable")),
                ("no Solution class", ("missing_entrypoint",)))
# Snapshot files every training arm must share byte for byte.
_SHARED_CODE = ("train_body.sh", "train_ablation.py", "train_rloo_neo.py", "reward_neo.py",
                "sandbox_neo.py", "pilot_sample.py")
# Steps averaged at each end of training for entropy, length and reward.
_WINDOW = 10


def _open(path):
    return gzip.open(path, "rt") if path.suffix == ".gz" else path.open()


def _first_existing(*paths):
    for path in paths:
        if path.exists():
            return path
    return None


def _jsonl(path):
    with _open(path) as f:
        for line in f:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


# Held-out answers of one arm, or None when missing or incomplete:
# {"answers": {problem_id: [(passed, i_gen, status), ...] by k_index}, "k", "selection"}.
def _load_heldout(run_dir, test_ids):
    path = _first_existing(run_dir / "heldout" / "measurements.jsonl",
                           run_dir / "heldout" / "measurements.jsonl.gz")
    selection = False
    if path is None:
        # The base model's answers that the split itself was built from.
        path = _first_existing(run_dir / "heldout_selection_k32" / "measurements.jsonl.gz")
        selection = True
    if path is None:
        return None
    answers = {}
    for rec in _jsonl(path):
        pid = str(rec["problem_id"])
        if pid in test_ids:
            answers.setdefault(pid, {})[rec["k_index"]] = (
                rec["status"] == "ok" and bool(rec["i_gen"]), rec["i_gen"], rec["status"])
    sizes = {len(v) for v in answers.values()}
    if set(answers) != test_ids or len(sizes) != 1:
        print(f"  {run_dir.name}: held-out measurements incomplete "
              f"({len(answers)}/{len(test_ids)} problems), skipped")
        return None
    return {"answers": {pid: [v[k] for k in sorted(v)] for pid, v in answers.items()},
            "k": sizes.pop(), "selection": selection}


def _load_evalperf(run_dir):
    files = sorted((run_dir / "evalperf").glob("*_evalperf_results.brief.json"))
    if not files:
        return None
    data = json.loads(files[-1].read_text())
    return {"summary": data["summary"],
            "tasks": {t: v for t, v in data["eval"].items() if v.get("dps") is not None},
            "n_tasks": len(data["eval"])}


def _pass_rate(answers):
    return {pid: sum(r[0] for r in recs) / len(recs) for pid, recs in answers.items()}


# Instruction counts of the passing answers, for problems with >= min_pass of them.
def _passing_instr(answers, min_pass):
    out = {}
    for pid, recs in answers.items():
        instr = [r[1] for r in recs if r[0]]
        if len(instr) >= min_pass:
            out[pid] = instr
    return out


# P(a random x is below a random y), ties counted half.
def _prob_below(xs, ys):
    return sum((x < y) + 0.5 * (x == y) for x in xs for y in ys) / (len(xs) * len(ys))


# Mean of the paired values with a percentile bootstrap interval over the items.
def _mean_ci(values, n_boot, seed=0):
    if not values:
        return None, None, None
    mean = statistics.fmean(values)
    if len(values) < 2:
        return mean, None, None
    rng = random.Random(seed)
    n = len(values)
    boots = sorted(statistics.fmean(rng.choices(values, k=n)) for _ in range(n_boot))
    return mean, boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot) - 1]


def _saved(x):
    return None if x is None else 100 * (1 - math.exp(-x))


# Instruction comparison of two {problem_id: [instr of passing answers]} maps on their
# common problems; positive instr_saved = `instr` needs fewer instructions than `ref`.
def _instr_compare(instr, ref_instr, n_boot):
    common = sorted(set(instr) & set(ref_instr), key=int)
    logs = [math.log(statistics.median(ref_instr[pid]) / statistics.median(instr[pid]))
            for pid in common]
    mean, lo, hi = _mean_ci(logs, n_boot)
    row = {"n_common": len(common), "instr_saved": _saved(mean), "instr_saved_lo": _saved(lo),
           "instr_saved_hi": _saved(hi),
           "n_faster": sum(x > 0.01 for x in logs), "n_slower": sum(x < -0.01 for x in logs)}
    probs = [100 * _prob_below(instr[pid], ref_instr[pid]) for pid in common]
    row["faster_prob"], row["faster_prob_lo"], row["faster_prob_hi"] = _mean_ci(probs, n_boot)
    return row


def _heldout_row(arm, ref, canon, k_min, min_pass, n_boot):
    answers = arm["answers"]
    rate = _pass_rate(answers)
    row = {"k": arm["k"], "n_problems": len(rate),
           "pass_at_1": 100 * statistics.fmean(rate.values()),
           "n_solved": sum(any(r[0] for r in recs[:k_min]) for recs in answers.values())}
    beat = []
    for pid, recs in answers.items():
        instr = [r[1] for r in recs if r[0]]
        if instr and canon.get(pid):
            beat.append(sum(i < canon[pid] for i in instr) / len(instr))
    row["beat_canon"] = 100 * statistics.fmean(beat) if beat else None
    if ref is None:
        return row
    ref_rate = _pass_rate(ref["answers"])
    d_pass = [100 * (rate[pid] - ref_rate[pid]) for pid in sorted(rate, key=int)]
    row["d_pass"], row["d_pass_lo"], row["d_pass_hi"] = _mean_ci(d_pass, n_boot)
    row.update(_instr_compare(_passing_instr(answers, min_pass),
                              _passing_instr(ref["answers"], min_pass), n_boot))
    return row


def _stratum_row(arm, ref, strata, n_boot):
    rate = _pass_rate(arm["answers"])
    ref_rate = _pass_rate(ref["answers"]) if ref is not None else None
    row = {}
    for name in _STRATA:
        pids = sorted(strata[name], key=int)
        cell = {"n": len(pids), "pass_at_1": 100 * statistics.fmean(rate[pid] for pid in pids)}
        if ref_rate is not None:
            cell["d_pass"], cell["d_pass_lo"], cell["d_pass_hi"] = _mean_ci(
                [100 * (rate[pid] - ref_rate[pid]) for pid in pids], n_boot)
        row[name] = cell
    return row


def _status_row(arm):
    counts, total = {}, 0
    for recs in arm["answers"].values():
        for _, _, status in recs:
            counts[status] = counts.get(status, 0) + 1
            total += 1
    row, seen = {}, set()
    for label, statuses in _STATUS_COLS:
        row[label] = 100 * sum(counts.get(s, 0) for s in statuses) / total
        seen.update(statuses)
    row["other"] = 100 * sum(n for s, n in counts.items() if s not in seen) / total
    return row


def _evalperf_row(result, ref, n_boot):
    row = {"pass_at_1": result["summary"]["pass@1"], "dps": result["summary"]["dps"],
           "dps_norm": result["summary"]["dps_norm"],
           "n_profiled": len(result["tasks"]), "n_tasks": result["n_tasks"]}
    if ref is None:
        return row
    common = sorted(set(result["tasks"]) & set(ref["tasks"]))
    d_dps = [result["tasks"][t]["dps"] - ref["tasks"][t]["dps"] for t in common]
    d_norm = [result["tasks"][t]["dps_norm"] - ref["tasks"][t]["dps_norm"] for t in common]
    row["n_common"] = len(common)
    row["d_dps"], row["d_dps_lo"], row["d_dps_hi"] = _mean_ci(d_dps, n_boot)
    row["d_dps_norm"], row["d_dps_norm_lo"], row["d_dps_norm_hi"] = _mean_ci(d_norm, n_boot)
    row["n_wins"] = sum(x > 0 for x in d_dps)
    row["n_losses"] = sum(x < 0 for x in d_dps)
    return row


def _checkpoint_step(path):
    return int(path.parent.name.split("-")[1])


# The Slurm log of the training job: the link in the run dir, or the newest log that
# names this run dir (smoke runs write to the same log directory under another run dir).
def _train_log(run_dir, result_dir):
    link = run_dir / "train.log"
    if link.exists():
        return link
    marker = f"run dir: {result_dir.name}/{run_dir.name}\n"
    for path in sorted(result_dir.glob(f"log/abl_{run_dir.name}_train_*.log"), reverse=True):
        if marker in path.read_text(errors="replace"):
            return path
    return None


# What the training job of one arm actually ran with, or None when it has not trained.
def _load_setup(run_dir, result_dir):
    states = sorted(run_dir.glob("ckpt/checkpoint-*/trainer_state.json"), key=_checkpoint_step)
    if not states:
        return None
    snap = run_dir / "snapshot"
    setup = {"finished": (run_dir / "final_checkpoint.txt").exists(), "params": {}, "md5": {}}
    script = snap / f"run_{run_dir.name}.sh"
    if script.exists():
        setup["params"] = dict(re.findall(r"^(_[A-Z_]+)=(.*)$", script.read_text(), re.M))
        setup["params"].pop("_EXP", None)
    if (snap / "train_ids.json").exists():
        setup["n_train"] = json.loads((snap / "train_ids.json").read_text())["n_selected"]
    if (snap / "MD5SUMS").exists():
        for line in (snap / "MD5SUMS").read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            setup["md5"][Path(name).name] = digest
    if (snap / "PROVENANCE.txt").exists():
        lines = (snap / "PROVENANCE.txt").read_text().splitlines()
        setup["node"] = next((l.split(": ", 1)[1] for l in lines if l.startswith("node: ")), None)
        setup["versions"] = next((l for l in lines if l.startswith("torch=")), None)
    history = [h for h in json.loads(states[-1].read_text())["log_history"] if "step_time" in h]
    setup["steps"] = history[-1]["step"]
    setup["epochs"] = history[-1]["epoch"]
    setup["hours"] = sum(h["step_time"] for h in history) / 3600
    setup["history"] = history
    log = _train_log(run_dir, result_dir)
    if log is not None:
        m = re.search(r"trainable params: ([\d,]+) / ([\d,]+)", log.read_text(errors="replace"))
        if m:
            setup["trainable"] = int(m.group(1).replace(",", ""))
    return setup


# Per (step, problem) group of the training log: answers, passes, format errors,
# sandbox failures and the instruction counts of the passing answers.
def _load_groups(run_dir):
    path = _first_existing(run_dir / "reward.jsonl", run_dir / "reward.jsonl.gz")
    if path is None:
        return None
    groups = {}
    for rec in _jsonl(path):
        g = groups.setdefault((rec["call"], str(rec["problem_id"])),
                              {"n": 0, "n_pass": 0, "n_format": 0, "n_infra": 0, "instr": []})
        g["n"] += 1
        if rec["error_class"] == "pass":
            g["n_pass"] += 1
            if rec.get("i_gen"):
                g["instr"].append(rec["i_gen"])
        elif rec["error_class"] in ("format", "no_entity"):
            g["n_format"] += 1
        elif rec["error_class"] == "infra":
            g["n_infra"] += 1
    return groups


def _window(history, key, last):
    values = [h[key] for h in (history[-_WINDOW:] if last else history[:_WINDOW]) if key in h]
    return statistics.fmean(values) if values else None


def _training_row(setup, groups, min_pass, n_boot):
    history = setup["history"]
    max_norm = float(setup["params"].get("_MAX_GRAD_NORM", 20))
    norms = [h["grad_norm"] for h in history if "grad_norm" in h]
    row = {"entropy_first": _window(history, "entropy", False),
           "entropy_last": _window(history, "entropy", True),
           "length_first": _window(history, "completions/mean_length", False),
           "length_last": _window(history, "completions/mean_length", True),
           "reward_first": _window(history, "reward", False),
           "reward_last": _window(history, "reward", True),
           "grad_norm_median": statistics.median(norms) if norms else None,
           "clipped_steps": 100 * sum(x > max_norm for x in norms) / len(norms) if norms else None}
    if not groups:
        return row
    n_answers = sum(g["n"] for g in groups.values())
    row.update(
        n_groups=len(groups),
        pass_all=100 * sum(g["n_pass"] for g in groups.values()) / n_answers,
        infra=100 * sum(g["n_infra"] for g in groups.values()) / n_answers,
        # Groups whose passing answers differ in instruction count: the only groups
        # in which the efficiency part of the reward separates the answers.
        signal_groups=100 * sum(len(set(g["instr"])) > 1 for g in groups.values()) / len(groups),
        zero_pass_groups=100 * sum(g["n_pass"] == 0 for g in groups.values()) / len(groups))
    step1 = [g for (call, _), g in groups.items() if call == 1]
    row["step1_pass"] = 100 * sum(g["n_pass"] for g in step1) / sum(g["n"] for g in step1)
    # First against last visit of every problem that was drawn at least twice.
    visits = {}
    for (call, pid), g in sorted(groups.items()):
        visits.setdefault(pid, []).append(g)
    pairs = {pid: (v[0], v[-1]) for pid, v in visits.items() if len(v) >= 2}
    row["n_problems"] = len(visits)
    row["n_revisited"] = len(pairs)
    if not pairs:
        return row
    rate = lambda g, key: 100 * g[key] / g["n"]
    for key, name in (("n_pass", "pass"), ("n_format", "format")):
        row[name + "_first"] = statistics.fmean(rate(a, key) for a, _ in pairs.values())
        row[name + "_last"] = statistics.fmean(rate(b, key) for _, b in pairs.values())
    row["d_pass"], row["d_pass_lo"], row["d_pass_hi"] = _mean_ci(
        [rate(b, "n_pass") - rate(a, "n_pass") for a, b in pairs.values()], n_boot)
    first = {pid: a["instr"] for pid, (a, _) in pairs.items() if len(a["instr"]) >= min_pass}
    last = {pid: b["instr"] for pid, (_, b) in pairs.items() if len(b["instr"]) >= min_pass}
    row.update(_instr_compare(last, first, n_boot))
    return row


def _num(x, fmt="{:.1f}"):
    return "–" if x is None else fmt.format(x)


def _ci(row, key, fmt="{:+.1f}"):
    if row.get(key) is None:
        return "–"
    if row.get(key + "_lo") is None:
        return fmt.format(row[key])
    return f"{fmt.format(row[key])} [{fmt.format(row[key + '_lo'])}, {fmt.format(row[key + '_hi'])}]"


def _arrow(row, key, fmt="{:.1f}"):
    if row.get(key + "_first") is None:
        return "–"
    return f"{fmt.format(row[key + '_first'])} → {fmt.format(row[key + '_last'])}"


def _table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + \
           ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]


def _setup_section(setups):
    base = setups.get("B")
    rows, notes = [], []
    for arm, s in setups.items():
        p = s["params"]
        if arm == "B" or base is None:
            differs = "–"
        else:
            keys = sorted(k for k in set(p) | set(base["params"]) if p.get(k) != base["params"].get(k))
            differs = ", ".join(f"`{k}`" for k in keys) or "nothing"
            code = sorted(f for f in _SHARED_CODE if s["md5"].get(f) != base["md5"].get(f))
            if code:
                notes.append(f"- **{arm}: code snapshot differs from B in {', '.join(code)}.**")
            if s.get("versions") != base.get("versions"):
                notes.append(f"- **{arm}: library versions differ from B** ({s.get('versions')}).")
        if not s["finished"]:
            notes.append(f"- **{arm}: no final_checkpoint.txt; training stopped at step {s['steps']}.**")
        rows.append((arm, f"{Path(p.get('_SUBSET', '–')).stem} ({s.get('n_train', '–')})",
                     p.get("_S_MAX_CAP", "–"), p.get("_LORA_TARGETS", "–"),
                     f"{s['trainable']:,}" if s.get("trainable") else "–",
                     s["steps"], _num(s["epochs"], "{:.2f}"), _num(s["hours"]),
                     s.get("node") or "–", differs))
    lines = ["### Setup as run", ""]
    lines += _table(("arm", "training pool (problems)", "s_max_cap", "LoRA targets",
                     "trainable params", "steps", "epochs", "train hours", "node",
                     "parameters differing from B"), rows)
    lines += ["", "Read from each run's snapshot, trainer state and log. `epochs` is how many "
              "times the pool was passed over within the same number of steps."]
    return lines + notes + [""]


def _training_section(rows):
    lines = ["### Training", ""]
    lines += _table(
        ("arm", "problems seen (revisited)", "step-1 pass %", "pass % first → last visit",
         "d_pass", "format errors % first → last", "instr_saved % last vs first visit",
         "faster_prob %", "problems compared", "groups with efficiency signal %",
         "groups with no pass %"),
        [(arm, f"{r.get('n_problems', '–')} ({r.get('n_revisited', '–')})",
          _num(r.get("step1_pass")), _arrow(r, "pass"), _ci(r, "d_pass"), _arrow(r, "format"),
          _ci(r, "instr_saved"), _ci(r, "faster_prob", "{:.1f}"), r.get("n_common", "–"),
          _num(r.get("signal_groups")), _num(r.get("zero_pass_groups"))) for arm, r in rows])
    lines += [""]
    lines += _table(
        ("arm", "mean reward first → last", "entropy first → last", "answer tokens first → last",
         "median grad norm", "steps clipped %", "train pass % (all steps)", "sandbox failures %"),
        [(arm, _arrow(r, "reward", "{:.2f}"), _arrow(r, "entropy", "{:.3f}"),
          _arrow(r, "length", "{:.0f}"), _num(r.get("grad_norm_median")),
          _num(r.get("clipped_steps")), _num(r.get("pass_all")), _num(r.get("infra"), "{:.2f}"))
         for arm, r in rows])
    lines += [
        "", "First and last visit compare the same training problems the first and the last time "
        "each was drawn (16 answers each time); instruction counts are compared on problems with "
        "enough passing answers at both visits. The first visit already happens during training, "
        "so this understates the change from the base model. Second table: means over the first "
        f"and last {_WINDOW} steps. Rewards of arms with different `s_max_cap` are on different "
        "scales. Arms that share a pool and a seed draw the same problems in the same order, so "
        "their step-1 pass rates should be close.", ""]
    return lines


def _heldout_section(rows, ref_name, n_test, k_min):
    lines = [f"### Held-out EffiBench ({n_test} test problems), reference `{ref_name}`", ""]
    lines += _table(
        ("arm", "answers", "pass@1 %", f"solved@{k_min}", f"d_pass vs {ref_name}", "common",
         f"instr_saved % vs {ref_name}", f"faster_prob % vs {ref_name}", "faster / slower",
         "beat_canon %"),
        [(name, row["k"], _num(row["pass_at_1"]), f"{row['n_solved']}/{row['n_problems']}",
          _ci(row, "d_pass"), row.get("n_common", "–"), _ci(row, "instr_saved"),
          _ci(row, "faster_prob", "{:.1f}"),
          f"{row.get('n_faster', '–')} / {row.get('n_slower', '–')}", _num(row["beat_canon"]))
         for name, row in rows])
    return lines + [""]


def _evalperf_section(rows, ref_name):
    lines = [f"### EvalPerf, reference `{ref_name}`", ""]
    lines += _table(
        ("arm", "pass@1 %", "DPS", "DPS_norm", "profiled", "common", f"d_DPS vs {ref_name}",
         f"d_DPS_norm vs {ref_name}", "wins / losses"),
        [(name, _num(row["pass_at_1"]), _num(row["dps"]), _num(row["dps_norm"]),
          f"{row['n_profiled']}/{row['n_tasks']}", row.get("n_common", "–"), _ci(row, "d_dps"),
          _ci(row, "d_dps_norm"), f"{row.get('n_wins', '–')} / {row.get('n_losses', '–')}")
         for name, row in rows])
    return lines + [""]


def _stratum_section(rows, ref_name, base_selection):
    header = ["arm"]
    for name in _STRATA:
        header += [f"{name} ({rows[0][1][name]['n']}) pass@1 %", f"d_pass vs {ref_name}"]
    body = []
    for arm, row in rows:
        cells = [arm + (" *" if arm == "base" and base_selection else "")]
        for name in _STRATA:
            cells += [_num(row[name]["pass_at_1"]), _ci(row[name], "d_pass")]
        body.append(cells)
    lines = ["### Held-out pass@1 by stratum", ""] + _table(header, body) + [
        "", "Strata come from the base model's 32 answers per problem when the split was made: "
        "`spread` = at least 6 pass and they differ in instruction count by 1.25x or more; "
        "`solvable` = at least one passes; `unsolved` = none passes."]
    if base_selection:
        lines += ["", "\\* The `base` row uses the very answers that defined the strata, so it is 0 "
                  "in `unsolved` and too high in `spread` by construction. Do not compare the "
                  "trained arms with it inside a stratum; run `sbatch ablation/job_post.sh base` "
                  "for an independent base sample."]
    return lines + [""]


def _status_section(rows):
    labels = [label for label, _ in _STATUS_COLS] + ["other"]
    lines = ["### Held-out answer status (% of all answers)", ""]
    lines += _table(["arm"] + labels,
                    [[arm] + [_num(row[label]) for label in labels] for arm, row in rows])
    return lines + [""]


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--result_dir", default=str(_ROOT / "ablation_result"))
    p.add_argument("--split_dir", default=str(_ROOT / "ablation" / "split" / _MODEL_TAG))
    p.add_argument("--canonical", default=str(_ROOT / "train" / "reference" /
                                               "effibench_canonical_instr_n880.json"))
    # 3, not 1: with one passing answer per side the median is a single draw, and two
    # samples of the same base model then differ by about +-10% in instr_saved.
    p.add_argument("--min_pass", type=int, default=3,
                   help="passing answers a problem needs, in both models, to enter "
                        "instr_saved and faster_prob")
    p.add_argument("--n_boot", type=int, default=2000)
    args = p.parse_args()

    result_dir, split_dir = Path(args.result_dir), Path(args.split_dir)
    canon = {pid: rec.get("i_ori") for pid, rec in json.loads(Path(args.canonical).read_text()).items()}
    test_ids = {str(pid) for pid in json.loads((split_dir / "test.json").read_text())["problem_ids"]}
    strata = {name: [str(pid) for pid in ids if str(pid) in test_ids]
              for name, ids in json.loads((split_dir / "strata.json").read_text())["strata"].items()}

    arms = [arm for arm in _ARMS if (result_dir / arm).is_dir()]
    print(f"arms found: {arms}")
    heldout = {arm: _load_heldout(result_dir / arm, test_ids) for arm in arms}
    evalperf = {arm: _load_evalperf(result_dir / arm) for arm in arms}
    setups = {arm: _load_setup(result_dir / arm, result_dir) for arm in arms if arm != "base"}
    heldout = {arm: v for arm, v in heldout.items() if v is not None}
    evalperf = {arm: v for arm, v in evalperf.items() if v is not None}
    setups = {arm: v for arm, v in setups.items() if v is not None}

    out_json = {}
    md = ["# Ablation summary", ""] + [f"- `{arm}`: {_ARM_NOTE[arm]}" for arm in arms] + [""]
    missing = [f"`{arm}`: " + ", ".join(what for what, have in (
        ("training", arm == "base" or arm in setups), ("held-out", arm in heldout),
        ("EvalPerf", arm in evalperf)) if not have) for arm in _ARMS]
    missing = [m for m in missing if not m.endswith(": ")]
    if missing:
        md += ["Not available yet: " + "; ".join(missing) + ".", ""]

    if setups:
        md += _setup_section(setups)
        rows = [(arm, _training_row(s, _load_groups(result_dir / arm), args.min_pass, args.n_boot))
                for arm, s in setups.items()]
        md += _training_section(rows)
        out_json["setup"] = {arm: {k: v for k, v in s.items() if k != "history"}
                             for arm, s in setups.items()}
        out_json["training"] = dict(rows)

    base_selection = bool(heldout.get("base", {}).get("selection"))
    k_min = min((h["k"] for h in heldout.values()), default=0)
    for ref_name in ("base", "B"):
        if ref_name in heldout:
            rows = [(arm, _heldout_row(heldout[arm], None if arm == ref_name else heldout[ref_name],
                                       canon, k_min, args.min_pass, args.n_boot)) for arm in heldout]
            out_json[f"heldout_vs_{ref_name}"] = dict(rows)
            md += _heldout_section(rows, ref_name, len(test_ids), k_min)
        if ref_name in evalperf:
            rows = [(arm, _evalperf_row(evalperf[arm], None if arm == ref_name else evalperf[ref_name],
                                        args.n_boot)) for arm in evalperf]
            out_json[f"evalperf_vs_{ref_name}"] = dict(rows)
            md += _evalperf_section(rows, ref_name)
    if heldout:
        ref_name = "B" if "B" in heldout else next(iter(heldout))
        rows = [(arm, _stratum_row(heldout[arm], None if arm == ref_name else heldout[ref_name],
                                   strata, args.n_boot)) for arm in heldout]
        out_json["heldout_by_stratum"] = {"reference": ref_name, "rows": dict(rows)}
        md += _stratum_section(rows, ref_name, base_selection)
        rows = [(arm, _status_row(heldout[arm])) for arm in heldout]
        out_json["heldout_status"] = dict(rows)
        md += _status_section(rows)

    md += ["## Notes", "",
           "- Intervals are 95% bootstrap intervals over test problems or tasks. Each arm was "
           "trained once, so they do not include the run-to-run variation of training."]
    if len({h["k"] for h in heldout.values()}) > 1:
        md += ["- The arms have different numbers of answers per test problem ("
               + ", ".join(f"{arm} {h['k']}" for arm, h in heldout.items())
               + f"). `solved@{k_min}` uses the first {k_min} answers of every arm; the other "
               "columns do not depend on the number of answers in expectation."]
    if base_selection:
        md += ["- `base` held-out answers are the 32 per problem that the split was built from "
               "(`base/heldout_selection_k32`). Its overall pass@1 is unaffected by that; its "
               "per-stratum values are not usable."]
    md.append("")
    summary_dir = result_dir / "summary"
    summary_dir.mkdir(parents=True, exist_ok=True)
    (summary_dir / "summary.md").write_text("\n".join(md))
    (summary_dir / "summary.json").write_text(json.dumps(out_json, indent=2) + "\n")
    print("\n".join(md))
    print(f"wrote {summary_dir}/summary.md and summary.json")


if __name__ == "__main__":
    main()
