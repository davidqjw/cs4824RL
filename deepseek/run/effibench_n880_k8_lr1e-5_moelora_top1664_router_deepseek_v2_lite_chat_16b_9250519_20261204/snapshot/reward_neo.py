"""RLOO rewards: correctness tiers, grouped efficiency, and reference bonus.

Passing rewards use negative log CPU instruction counts by default.
R_correct = F(C, G) + reference_bonus * 1[i_gen < i_ori].
Reference metrics use i_ori (CPU instructions) and t_ori (wall seconds).
Training supplies problem_id; infrastructure failures return None. Native Venus
and original EffiBench data use separate loading/execution methods below.
EffiBench defaults to zero reference bonus and never loads efficiency references.
RewardContext.score also returns a legacy score (None without references) that
training ignores."""

import json
import math
import re
import statistics
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from sandbox_neo import run_candidate, run_effibench_candidate, parse_entry

_DATASET = "Elfsong/Venus_General_Test"
_EFFIBENCH_DATASET = "DONG19/EffiBench"
_DATASETS = {"venus": _DATASET, "effibench": _EFFIBENCH_DATASET}

# Reference records also define test repetitions.
_T_ORI_PATH = "reference_selection/result/references.json"

# Select the training cost; elapsed seconds are kept for diagnostics.
_METRIC = "instr"

# Exclude known invalid test harnesses.
_BROKEN_RUNNERS = {"914"}
_EFFIBENCH_EXCLUDED_PROBLEMS = {
    "344": "Invalid test semantics: reverseString must mutate the input in place, "
           "but stored tests compare the return value to the unchanged input.",
    "301": "Invalid test semantics: any output order is allowed, but stored tests "
           "compare lists with ==; canonical set-to-list order is unstable.",
    "2375": "Invalid test semantics: tests include length-9 patterns (constraint is <= 8) "
            "expecting the string 'None', which rewards special-casing.",
    # Canonical solution fails every stored test (training_review_20261011).
    "100": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "111": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "129": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "141": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "235": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "250": "Canonical solution passes 0/100 tests (runtime_error: AttributeError).",
    "424": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "501": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "553": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "647": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "663": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "687": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "698": "Canonical solution passes 0/100 tests (runtime_error: TypeError).",
    "720": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "821": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "832": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "872": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "904": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "984": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "1030": "Canonical solution passes 0/100 tests (runtime_error: TypeError).",
    "1034": "Canonical solution passes 0/100 tests (runtime_error: TypeError).",
    "1053": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "1058": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "1156": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "1220": "Canonical solution passes 0/100 tests (runtime_error: AttributeError).",
    "1305": "Canonical solution passes 0/100 tests (runtime_error: AttributeError).",
    "1406": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "1489": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "1663": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "1842": "Canonical solution passes 0/98 tests (runtime_error: TypeError).",
    "1985": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
    "2663": "Canonical solution passes 0/98 tests (sandbox_error: NameError).",
    "2707": "Canonical solution passes 0/100 tests (sandbox_error: NameError).",
    "2847": "Canonical solution passes 0/100 tests (wrong_answer: AssertionError).",
}

_R_GATED = None
# Fixed per-candidate timeout (check + measured passes), matching pilot and precompute.
TIMEOUT_S = 60.0

# Legacy tanh setting; changing it does not change final grouped rewards.
_SPEED_SCALE = 0.4

# Preserve the ordering: format < no_entity < test_error < passing.
_S_MIN = 1.0
_S_MAX_CAP = 2.0
_REFERENCE_BONUS = 0.08
_GROUP_SPEED_WEIGHT = 0.1
_GROUP_SPEED_MIN_PASS_RATE = 0.5

_PENALTY_TEST_ERROR = 0.0
_PENALTY_NO_ENTITY = -0.5
_PENALTY_FORMAT = -1.5

_N_REPEAT = 1
_CODE_FENCE = re.compile(r"```(?:python|py)?\s*\n(.*?)```", re.DOTALL)

_COMPLETION_LOG_PATH = "completions.jsonl"

_log_lock = threading.Lock()

_CLS_PASS = "pass"
_CLS_TEST = "test_error"
_CLS_NO_ENTITY = "no_entity"
_CLS_FORMAT = "format"
_CLS_INFRA = "infra"
_CLS_ORDER = (_CLS_PASS, _CLS_TEST, _CLS_NO_ENTITY, _CLS_FORMAT, _CLS_INFRA)

# "unparseable" means no extracted code; "syntax_error" means invalid Python.
_STATUS_CLASS = {
    "ok": _CLS_PASS,
    "wrong_answer": _CLS_TEST,
    "timeout": _CLS_TEST,
    "runtime_error": _CLS_TEST,
    "oom": _CLS_TEST,
    "unparseable": _CLS_FORMAT,
    "syntax_error": _CLS_FORMAT,
    "missing_entrypoint": _CLS_NO_ENTITY,
    "sandbox_error": _CLS_INFRA,
    "reward_error": _CLS_INFRA,
    "driver_died": _CLS_INFRA,
    "infra_oom": _CLS_INFRA,
}


def classify_status(status):
    """Map execution status to a reward tier; unknown statuses are infrastructure errors."""
    return _STATUS_CLASS.get(status, _CLS_INFRA)


def extract_code(text):
    """Prefer the last code block containing Solution, then the last block, then raw Solution code."""
    blocks = _CODE_FENCE.findall(text)
    with_solution = [b for b in blocks if "class Solution" in b]
    if with_solution:
        return with_solution[-1]
    if blocks:
        return blocks[-1]
    if "class Solution" in text:
        return text
    return None


def _completion_text(completion):
    if isinstance(completion, str):
        return completion
    return completion[-1]["content"]


def _gen_metric(info, metric=None):
    """Return candidate instruction count or elapsed seconds for the selected metric."""
    return info.get("i_gen" if (metric or _METRIC) == "instr" else "t_gen")


def _ref_metric(rec, metric=None):
    """Return the reference cost used for diagnostic speedup ratios."""
    return rec["i_ori" if (metric or _METRIC) == "instr" else "t_ori"]


def _speed_reward(t_ori, t_gen, speed_scale):
    """Legacy tanh score for compatibility and offline replay; not the final training reward."""
    return math.tanh((t_ori / t_gen - 1) / speed_scale)


def group_efficiency(c_values, s_min=_S_MIN, s_max_cap=_S_MAX_CAP):
    """Rank passing samples using C = -log(cost), with an adaptive reward range."""
    if not c_values:
        return []
    _lo, _hi = min(c_values), max(c_values)
    _spread = _hi - _lo
    # One passing sample or equal costs gives no efficiency preference.
    if len(c_values) < 2 or _spread < 1e-9:
        return [s_min] * len(c_values)
    # Small measured differences must not be stretched to the full reward range.
    _s_max = min(s_max_cap, s_min + _spread)
    return [s_min + (_x - _lo) * (_s_max - s_min) / _spread for _x in c_values]


# Min-max normalized speed (1 / wall time) among passing samples; 0 when all equal.
def group_speed_efficiency(costs):
    _speeds = [1.0 / c for c in costs]
    _lo, _hi = min(_speeds), max(_speeds)
    if _hi - _lo < 1e-12:
        return [0.0] * len(_speeds)
    return [(v - _lo) / (_hi - _lo) for v in _speeds]


def _dataset_kind(dataset):
    """Accept a backend name or its exact HF repo ID; reject silent fallbacks."""
    for kind, repo_id in _DATASETS.items():
        if dataset in (kind, repo_id):
            return kind
    raise ValueError(f"Unsupported reward dataset: {dataset!r}; use venus or effibench")


class RewardContext:
    """Dataset-specific execution state; scoring math remains shared.

    Existing positional arguments retain the Venus behavior. EffiBench consumes
    native test_case source and requires no references. excluded_problems records
    static test failures; usable_ids() does NOT certify canonical/test correctness.
    """

    def __init__(self, t_ori_path=_T_ORI_PATH, split="train",
                 require_metric=True, *, dataset=_DATASET, use_references=None,
                 keep_all=False):
        self.kind = _dataset_kind(dataset)
        self.dataset = _DATASETS[self.kind]
        self.split = split
        if use_references is None:
            use_references = self.kind == "venus"
        if self.kind == "effibench" and use_references:
            raise ValueError("EffiBench uses reference_bonus=0 and no efficiency references")
        self.records = {}
        self.problems = {}
        self.excluded_problems = {}
        self.keep_all = keep_all
        if use_references:
            self._load_references(t_ori_path, require_metric)
        if self.kind == "venus":
            self._load_venus_problems(use_references)
        else:
            self._load_effibench_problems(keep_all)

    def _load_references(self, t_ori_path, require_metric):
        if not t_ori_path:
            raise ValueError("A reference file is required when reference_bonus > 0")
        records = json.loads(Path(t_ori_path).read_text())
        self.records = {pid: r for pid, r in records.items()
                        if r["status"] == "ok"}
        if require_metric and _METRIC == "instr" and self.records:
            _sample = next(iter(self.records.values()))
            if "i_ori" not in _sample:
                raise ValueError(
                    f"{t_ori_path} has no i_ori: it is a wall-clock reference "
                    "file from before the 2026-08-24 metric switch. Rebuild "
                    "it with precompute_tori.py; the two are not mixable.")

    def _load_venus_problems(self, use_references):
        from datasets import load_dataset

        for row in load_dataset(self.dataset, split=self.split):
            pid = str(row["problem_id"])
            if not use_references or pid in self.records:
                self.problems[pid] = {
                    "runner": row["test_case_runners"],
                    "cases": json.loads(row["test_cases"]),
                    "evaluator": row["test_case_evaluator"],
                    "entry": parse_entry(row["code_prompt"]),
                }

    # keep_all=True keeps every row: audited and statically invalid problems
    # stay in the pool, and invalid tests score as sandbox_error (reward None).
    def _load_effibench_problems(self, keep_all=False):
        from datasets import load_dataset
        from sandbox_neo import EffiBenchInvalidTestError, _prepare_effibench_tests

        for row in load_dataset(self.dataset, split=self.split):
            pid = str(row["problem_idx"])
            if pid in self.problems or pid in self.excluded_problems:
                raise ValueError(f"Duplicate EffiBench problem_idx: {pid}")
            test_case = row.get("test_case")
            if not keep_all:
                if pid in _EFFIBENCH_EXCLUDED_PROBLEMS:
                    self.excluded_problems[pid] = _EFFIBENCH_EXCLUDED_PROBLEMS[pid]
                    continue
                try:
                    # Use the backend's own validation, without executing dataset
                    # code or loading canonical_solution/test_case_generator.
                    _prepare_effibench_tests(test_case)
                except (EffiBenchInvalidTestError, SyntaxError, ValueError, TypeError) as exc:
                    self.excluded_problems[pid] = str(exc)[:300]
                    continue
            self.problems[pid] = {"problem_idx": row["problem_idx"],
                                  "test_case": test_case}

    def usable_ids(self):
        excluded = _BROKEN_RUNNERS if self.kind == "venus" else set()
        return set(self.problems) - excluded

    def _execute_venus(self, pid, code, n_repeat, python_bin):
        prob = self.problems[pid]
        rec = self.records.get(pid)
        # Reference-backed runs must preserve the original measurement workload.
        # No-reference runs execute every provided case once per repeat.
        run_cases = (prob["cases"][:rec["n_cases_used"]] * rec["n_loops"]
                     if rec is not None else prob["cases"])
        return run_candidate(code, prob["runner"], run_cases,
                             prob["evaluator"], timeout=TIMEOUT_S,
                             n_repeat=n_repeat, python_bin=python_bin,
                             entry=prob["entry"])

    def _execute_effibench(self, pid, code, n_repeat, python_bin):
        return run_effibench_candidate(
            code, self.problems[pid]["test_case"], timeout=TIMEOUT_S,
            n_repeat=n_repeat, python_bin=python_bin)

    def score(self, problem_id, completion_text, speed_scale=_SPEED_SCALE,
              n_repeat=_N_REPEAT, python_bin=sys.executable):
        """Execute one candidate and return (legacy_reward, info); final rewards are assigned per group."""
        pid = str(problem_id)
        if pid not in self.problems:
            raise KeyError(f"problem {pid} not in {self.dataset} execution index; "
                           "filter the train dataset to usable_ids()")
        code = extract_code(completion_text)
        if code is None or not code.strip():
            return _R_GATED, {
                "status": "unparseable",
                "t_gen": None,
                "i_gen": None,
                }

        execute = self._execute_venus if self.kind == "venus" else self._execute_effibench
        res = execute(pid, code, n_repeat, python_bin)
        rec = self.records.get(pid)
        info = {"status": res["status"],
                "t_ori": rec["t_ori"] if rec is not None else None,
                "i_ori": rec.get("i_ori") if rec is not None else None,
                "t_gen": res["elapsed"], "i_gen": res["instr"],
                "error": res.get("error"),
                "n_passed": res.get("n_passed"), "n_total": res.get("n_total")}
        if res["status"] != "ok" or rec is None:
            return _R_GATED, info

        t_ori = rec["t_ori"]
        info["ratio_wall"] = t_ori / res["elapsed"]
        _ref, _gen = _ref_metric(rec), _gen_metric(info)
        info["ratio"] = (_ref / _gen) if (_ref and _gen) else None
        # Compatibility return value; reward_fn discards this legacy score.
        return _speed_reward(t_ori, res["elapsed"], speed_scale), info


def make_reward_fn(t_ori_path=_T_ORI_PATH, split="train",
                   speed_scale=_SPEED_SCALE, n_repeat=_N_REPEAT,
                   max_workers=8, log_path=None,
                   completion_log_path=_COMPLETION_LOG_PATH,
                   python_bin=sys.executable,
                   s_min=_S_MIN, s_max_cap=_S_MAX_CAP,
                   penalty_test_error=_PENALTY_TEST_ERROR,
                   penalty_no_entity=_PENALTY_NO_ENTITY,
                   penalty_format=_PENALTY_FORMAT,
                   reference_bonus=None,
                   call_start=0, *, dataset=_DATASET, keep_all=False,
                   reward_mode="tiered"):
    """Build a TRL reward callable that scores candidates in parallel and assigns grouped rewards.

    call_start offsets the logged call index, e.g. the checkpoint step on resume.
    dataset accepts venus/effibench or the corresponding HF ID. An unspecified
    bonus is 0.08 for Venus and 0 for EffiBench. With bonus=0, no reference file
    is accessed even if t_ori_path is supplied. EffiBench only supports bonus=0.
    """
    kind = _dataset_kind(dataset)
    if reference_bonus is None:
        reference_bonus = (_REFERENCE_BONUS if kind == "venus" and reward_mode == "tiered"
                           else 0.0)
    if not math.isfinite(reference_bonus) or reference_bonus < 0:
        raise ValueError("reference_bonus must be finite and nonnegative")
    if kind == "effibench" and reference_bonus:
        raise ValueError("EffiBench requires reference_bonus=0; efficiency references are not used")
    ctx = RewardContext(t_ori_path, split, dataset=dataset,
                        use_references=reference_bonus > 0,
                        keep_all=keep_all)
    reference_instructions = {pid: rec.get("i_ori") for pid, rec in ctx.records.items()}
    if reference_bonus:
        for pid, value in reference_instructions.items():
            if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
                raise ValueError(f"Problem {pid} needs positive finite i_ori for the reference bonus")
    _penalty = {_CLS_TEST: penalty_test_error,
                _CLS_NO_ENTITY: penalty_no_entity,
                _CLS_FORMAT: penalty_format,
                _CLS_INFRA: None}

    def _score_one(pid, completion):
        """Return execution measurements and status for one completion."""
        try:
            _unused, info = ctx.score(
                pid, _completion_text(completion),
                speed_scale=speed_scale, n_repeat=n_repeat,
                python_bin=python_bin)
        except Exception as e:
            info = {"status": "reward_error", "error": repr(e)[:200]}
        return info

    _call = [call_start]

    def reward_fn(prompts=None, completions=None, problem_id=None, **kwargs):
        with ThreadPoolExecutor(max_workers=max_workers) as ex:
            infos = list(ex.map(_score_one, problem_id, completions))
        _call[0] += 1

        pids = [str(p) for p in problem_id]

        classes, c_values = [], []

        c_wall, c_instr = [], []
        for info in infos:
            cls = classify_status(info["status"])
            _cost = _gen_metric(info)
            _instr = info.get("i_gen")
            if cls is _CLS_PASS and not (_cost and math.isfinite(_cost) and _cost > 0):
                cls = _CLS_INFRA
            if cls is _CLS_PASS and reference_bonus and not (
                    _instr and math.isfinite(_instr) and _instr > 0):
                cls = _CLS_INFRA
            classes.append(cls)
            c_values.append(-math.log(_cost) if cls is _CLS_PASS else None)
            _tw, _ti = info.get("t_gen"), info.get("i_gen")
            c_wall.append(-math.log(_tw) if (_tw and _tw > 0) else None)
            c_instr.append(-math.log(_ti) if (_ti and _ti > 0) else None)

        # Each problem_id must identify one candidate group in this batch.
        groups = {}
        for i, pid in enumerate(pids):
            groups.setdefault(pid, []).append(i)

        n = len(infos)
        rewards = [None] * n
        efficiency = [None] * n
        bonuses = [None] * n
        g_stats = [None] * n
        for idx in groups.values():
            _passing = [i for i in idx if classes[i] is _CLS_PASS]
            _c = [c_values[i] for i in _passing]
            _lo = min(_c) if _c else None
            _hi = max(_c) if _c else None
            _spread = (_hi - _lo) if _c else None
            if reward_mode == "groupspeed":
                _n_scored = sum(1 for i in idx if classes[i] is not _CLS_INFRA)
                _eff = (group_speed_efficiency([infos[i]["t_gen"] for i in _passing])
                        if _passing and len(_passing) >= _GROUP_SPEED_MIN_PASS_RATE * _n_scored
                        else [0.0] * len(_passing))
            else:
                _eff = group_efficiency(_c, s_min, s_max_cap)
            for i, f in zip(_passing, _eff):
                efficiency[i] = f
            for i in idx:
                g_stats[i] = (_lo, _hi, _spread, len(_c))
        for i, cls in enumerate(classes):
            if reward_mode == "groupspeed":
                bonuses[i] = None if cls is _CLS_INFRA else 0.0
                rewards[i] = (1.0 + _GROUP_SPEED_WEIGHT * efficiency[i] if cls is _CLS_PASS
                              else None if cls is _CLS_INFRA else 0.0)
            elif cls is _CLS_PASS:
                bonuses[i] = (reference_bonus if reference_bonus and
                              infos[i]["i_gen"] < reference_instructions[pids[i]] else 0.0)
                rewards[i] = efficiency[i] + bonuses[i]
            else:
                bonuses[i] = None if cls is _CLS_INFRA else 0.0
                rewards[i] = _penalty[cls]

        # Diagnostic output only: dump every completion, grouped by problem.
        if completion_log_path and groups:
            _tok_ids = kwargs.get("completion_ids")
            with _log_lock, open(completion_log_path, "a") as f:
                for pid, idx in groups.items():
                    for k, i in enumerate(idx):
                        _ids = None if _tok_ids is None else _tok_ids[i]
                        f.write(json.dumps({
                            "call": _call[0],
                            "dataset": ctx.dataset,
                            "problem_id": pid,
                            "k_index": k,
                            "group_size": len(idx),
                            "status": infos[i]["status"],
                            "error_class": classes[i],
                            "reward_final": rewards[i],
                            "reward_efficiency": efficiency[i],
                            "reward_mode": reward_mode,
                            "reward_reference_bonus": bonuses[i],
                            "reference_bonus_lambda": reference_bonus,
                            "i_ori": reference_instructions.get(pid),
                            "n_completion_tokens": (
                                None if _ids is None else len(_ids)),
                            "completion": _completion_text(completions[i]),
                        }) + "\n")

        if log_path:
            with open(log_path, "a") as f:
                for i, info in enumerate(infos):
                    _lo, _hi, _spread, _n_pass = g_stats[i]
                    f.write(json.dumps({
                        "call": _call[0],
                        "dataset": ctx.dataset,
                        "problem_id": pids[i],
                        "status": info["status"],
                        "error_class": classes[i],
                        "reward_final": rewards[i],
                        "reward_efficiency": efficiency[i],
                        "reward_mode": reward_mode,
                        "reward_reference_bonus": bonuses[i],
                        "reference_bonus_lambda": reference_bonus,
                        "i_ori": reference_instructions.get(pids[i]),
                        "metric": _METRIC,
                        "c_value": c_values[i],

                        "c_value_wall": c_wall[i],
                        "c_value_instr": c_instr[i],
                        "t_ori": info.get("t_ori"),
                        "t_gen": info.get("t_gen"),
                        "i_gen": info.get("i_gen"),
                        "ratio": info.get("ratio"),
                        "ratio_wall": info.get("ratio_wall"),
                        "group_c_min": _lo,
                        "group_c_max": _hi,
                        "group_spread": _spread,
                        "n_passing_in_group": _n_pass,
                        "error": info.get("error"),
                    }) + "\n")

        counts = Counter(classes)
        _scorable_per_group, _passing_per_group = [], []
        for idx in groups.values():
            _scorable_per_group.append(sum(1 for i in idx
                                           if rewards[i] is not None))
            _passing_per_group.append(sum(1 for i in idx
                                          if classes[i] is _CLS_PASS))
        n_lt2_scorable = sum(1 for s in _scorable_per_group if s < 2)
        n_lt2_passing = sum(1 for s in _passing_per_group if s < 2)

        _spreads = [g_stats[idx[0]][2] for idx in groups.values()
                    if g_stats[idx[0]][3] >= 2]
        _spread_p50 = statistics.median(_spreads) if _spreads else float("nan")

        # Descriptive cost summary; changing problem mix prevents direct trend comparisons.
        _c_pass = [c for c in c_values if c is not None]
        _c_mean = statistics.fmean(_c_pass) if _c_pass else float("nan")
        print(f"[reward] call={_call[0]} n={n} "
              f"pass_rate={counts[_CLS_PASS] / n if n else 0:.4f} "
              f"n_groups={len(groups)} "
              f"n_groups_lt2_scorable={n_lt2_scorable} "
              f"n_groups_lt2_passing={n_lt2_passing} "
              f"group_spread_p50={_spread_p50:.4f} "
              f"c_mean_pass_only={_c_mean:+.4f} "
              f"n_pass={counts[_CLS_PASS]} "
              f"n_test_error={counts[_CLS_TEST]} "
              f"n_no_entity={counts[_CLS_NO_ENTITY]} "
              f"n_format={counts[_CLS_FORMAT]} "
              f"n_infra={counts[_CLS_INFRA]} "
              f"scored_per_group={sorted(_scorable_per_group)} "
              f"passing_per_group={sorted(_passing_per_group)}",
              flush=True)
        return rewards

    reward_fn.__name__ = "speedup_reward"
    reward_fn.ctx = ctx
    reward_fn.reference_bonus = reference_bonus
    return reward_fn


def _smoke_test():
    """Run a standalone check of extraction, reward tiers, and efficiency ordering."""
    ctx = RewardContext()
    pid = sorted(ctx.problems)[0]
    ori_code = ctx.records[pid]["ori_code"]
    print(f"problem {pid}: metric={_METRIC} "
          f"i_ori={ctx.records[pid].get('i_ori')} "
          f"t_ori={ctx.records[pid]['t_ori']:.3f}s "
          f"n_cases={ctx.records[pid]['n_cases_used']} "
          f"n_loops={ctx.records[pid]['n_loops']}")

    _entry = ctx.problems[pid]["entry"]
    _stub = "\n".join(f"    def {m}(self, *args):\n        return None"
                      for m in _entry["methods"])
    completions = {
        "fenced_ori": f"Here is my solution:\n```python\n{ori_code}\n```",
        "bare_ori": ori_code,
        "wrong": f"```python\nclass {_entry['cls']}:\n{_stub}\n```",
        "unparseable": "I cannot solve this problem.",
        "bad_syntax": "```python\nclass Solution:\n    def f(self)\n```",
        "no_entry": "```python\ndef solve(x):\n    return x\n```",
    }
    infos, classes = {}, {}
    for name, text in completions.items():
        _unused, info = ctx.score(pid, text)
        infos[name] = info
        classes[name] = classify_status(info["status"])
        print(f"  {name:12s} class={classes[name]:10s} "
              f"status={info['status']} i_gen={info.get('i_gen')} "
              f"t_gen={info['t_gen']}")

    assert classes["fenced_ori"] is _CLS_PASS
    assert classes["bare_ori"] is _CLS_PASS
    assert classes["wrong"] is _CLS_TEST
    assert classes["unparseable"] is _CLS_FORMAT
    assert classes["bad_syntax"] is _CLS_FORMAT
    assert classes["no_entry"] is _CLS_NO_ENTITY
    assert (_PENALTY_FORMAT < _PENALTY_NO_ENTITY < _PENALTY_TEST_ERROR
            < _S_MIN), "pass must beat every failure, by a full 1.0"

    _c = [-math.log(_gen_metric(infos[k])) for k in ("fenced_ori", "bare_ori")]
    _f = group_efficiency(_c)
    assert all(_S_MIN <= x <= _S_MAX_CAP for x in _f), _f

    assert (_c[0] - _c[1]) * (_f[0] - _f[1]) >= 0
    print(f"  group c={[f'{x:+.4f}' for x in _c]} "
          f"F={[f'{x:.4f}' for x in _f]} spread={max(_c) - min(_c):.4f}")

    assert group_efficiency([_c[0]]) == [_S_MIN]
    assert group_efficiency([2.0, 2.0]) == [_S_MIN, _S_MIN]

    ratio = infos["fenced_ori"]["ratio"]
    print(f"\nori self-ratio: {ratio:.2f}")
    # Legacy hardware-speed warning is not valid for instruction-count ratios.
    if abs(_speed_reward(1.0, 1.0 / ratio, _SPEED_SCALE)) > 0.2:
        print(f"WARNING: this node runs {1 / ratio:.2f}x slower than the one "
              f"{_T_ORI_PATH} was built on. Train only on matching hardware, "
              "or rebuild the reference measurements here.")
    print("smoke test passed")

if __name__ == "__main__":
    _smoke_test()
