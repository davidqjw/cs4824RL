"""Sandbox: execute a candidate solution against test cases in an isolated
subprocess, measure CPU instruction count, wall time and correctness.

Used by both precompute_tori.py (original solutions) and reward_neo.py
(generated candidates) so numerator and denominator of the speedup
ratio are measured under identical conditions.

Efficiency metric: retired user-space CPU instructions, read through
cirron.Collector -> perf_event_open(PERF_COUNT_HW_INSTRUCTIONS,
exclude_kernel=1). This is the same interface EvalPerf uses
(evalplus/perf/profile.py:num_instruction_profiler), so the training
signal and the benchmark now count the same quantity. Wall time is still
measured alongside it, in the same region, so the two can be compared and
so a regression can be diagnosed against the old metric.

run_candidate retains the Venus stdin/stdout protocol. EffiBench's native
assert-script protocol is exposed separately by run_effibench_candidate;
both use the same subprocess limits and result handling below.
"""

import __future__
import ast
import contextlib
import io
import json
import math
from pathlib import Path
import re
import resource
import statistics
import subprocess
import sys
import tempfile
import time
import traceback

_METRIC_INSTR = "instr"
_METRIC_WALL = "wall"

_MARKER = "==Code Submission=="

_DOCSTRING = re.compile(r'"""[\s\S]*?"""')
_ENTRY_CLASS = re.compile(r"^class (\w+)", re.M)
_ENTRY_METHOD = re.compile(r"^\s+def (\w+)\s*\(\s*self", re.M)
_ENTRY_CHECK = """
if {cls!r} not in globals():
    raise MissingEntrypointError({cls!r})
for _m in {methods!r}:
    if not callable(getattr({cls}, _m, None)):
        raise MissingEntrypointError({cls!r} + "." + _m)
"""

# Some dataset runners define ListNode/TreeNode after the submission, or only
# inside an input builder. Defer annotations in both execution passes so those
# names need not exist when the candidate's methods are defined.
_PRELUDE = """\
from __future__ import annotations
import sys, os, json
import collections, itertools, functools, heapq, bisect, math, string, re, operator
from typing import Optional, List, Dict, Tuple, Set, Deque, Any, Union
from collections import *
from functools import *
from heapq import *
from bisect import bisect_left, bisect_right, insort
from itertools import *
from math import inf, gcd, sqrt, ceil, floor, comb, factorial
"""
_DEFAULT_TIMEOUT = 60
_MEM_LIMIT = 4 * 1024**3
_NPROC_LIMIT = 256

_DRIVER = r'''
import builtins, io, json, sys, time

class MissingEntrypointError(Exception):
    """The test runner cannot find a required candidate entry point."""

try:
    from cirron import Collector
except Exception as _e:                       # noqa: BLE001 - reported, not raised
    Collector, _CIRRON_ERR = None, "import: " + repr(_e)[:200]
else:
    _CIRRON_ERR = None

def _write(res):
    with open("result.json", "w") as f:
        json.dump(res, f)

def _sandbox_error(msg, n_total):
    # Harness fault, not the candidate's: reward_neo.py gates these out of the
    # gradient instead of penalising them.
    _write({"status": "sandbox_error", "error": msg[:300],
            "n_passed": 0, "n_total": n_total, "times": [], "instrs": []})

def main():
    with open("spec.json") as f:
        spec = json.load(f)
    with open("program.py") as f:
        source = f.read()
    with open("program_check.py") as f:
        source_check = f.read()

    cases = spec["cases"]
    n_repeat = spec["n_repeat"]
    n_total = len(cases)

    # perf_event_open must work here, and the collector's own overhead is
    # calibrated once now so the first measured case does not pay for it.
    if Collector is None:
        _sandbox_error("cirron unavailable: " + str(_CIRRON_ERR), n_total)
        return
    try:
        with Collector():
            pass
    except Exception as e:
        _sandbox_error("perf_event_open failed: " + repr(e), n_total)
        return

    ev_globals = {}
    exec(spec["evaluator"], ev_globals)
    evaluate = ev_globals["evaluate"]

    try:
        code = compile(source, "program.py", "exec")
    except SyntaxError as e:
        _write({"status": "syntax_error", "error": repr(e)[:300],
                "n_passed": 0, "n_total": n_total, "times": [], "instrs": []})
        return

    # Only the injected guard differs from program.py, so a failure here is
    # the harness's fault, not the candidate's.
    try:
        code_check = compile(source_check, "program_check.py", "exec")
    except SyntaxError as e:
        _sandbox_error("entry-check program failed to compile: " + repr(e),
                       n_total)
        return

    real_stdin, real_stdout = sys.stdin, sys.stdout

    def run_once(case_input):
        # Fresh globals per case; capture candidate stdout. Correctness pass
        # only -- unmeasured, so it can afford the StringIO buffer.
        buf = io.StringIO()
        sys.stdin = io.StringIO(case_input)
        sys.stdout = buf
        # Pass the builtins module itself: some runners patch
        # __builtins__.print, which fails if exec inserts the dict form.
        g = {"__name__": "__main__", "__builtins__": builtins,
             "MissingEntrypointError": MissingEntrypointError}
        try:
            exec(code_check, g)
        except SystemExit:
            pass
        finally:
            sys.stdout = real_stdout
            sys.stdin = real_stdin
        return buf.getvalue()

    # Pass 1: correctness only. Serves as warmup (first exec pays module
    # import costs). Deliberately outside any Collector: it is discarded, and
    # every collector instance leaks two fds (see measure_pass).
    n_passed = 0
    for case in cases:
        try:
            out = run_once(case["input"])
        except MemoryError:
            _write({"status": "oom", "error": "MemoryError",
                    "n_passed": n_passed, "n_total": n_total,
                    "times": [], "instrs": []})
            return
        except MissingEntrypointError as e:
            _write({
                "status": "missing_entrypoint",
                "error": str(e)[:300],
                "n_passed": n_passed,
                "n_total": n_total,
                "times": [],
                "instrs": [],
            })
            return
        except BaseException as e:
            _write({"status": "runtime_error", "error": repr(e)[:300],
                    "n_passed": n_passed, "n_total": n_total,
                    "times": [], "instrs": []})
            return
        try:
            ok = bool(evaluate(case["output"], out))
        except Exception:
            ok = False
        if not ok:
            _write({"status": "wrong_answer", "error": None,
                    "n_passed": n_passed, "n_total": n_total,
                    "times": [], "instrs": []})
            return
        n_passed += 1

    # Discards candidate output during the measured passes: correctness is
    # already settled, and a per-case StringIO that nobody reads would put
    # its own allocations inside the counted region.
    class _Sink:
        def write(self, _s):
            return len(_s)

        def writelines(self, lines):
            pass

        def flush(self):
            pass

    _sink = _Sink()
    _inputs = [case["input"] for case in cases]

    def measure_pass():
        """One full pass over the cases, both metrics over the same region.

        ONE collector for the whole pass, which is also EvalPerf's
        granularity (evalplus wraps its entire test_inputs loop in a single
        Collector). Per-case collection is not an option: Cirron 0.4's end()
        closes only the group leader, so each Collector leaks the two
        follower fds -- 5000 cases in a typical pass leaked >20k fds and the
        kernel's per-task perf bookkeeping made the pass ~50x slower.

        The loop overhead this adds over the old per-case timing is one
        attribute store and a dict literal per case -- negligible. What is
        NOT negligible, and predates this change, is the cost inside exec:
        _PRELUDE's ~15 imports plus the class definition are re-executed for
        every case and measure ~1.5e5 instructions, roughly 40-70% of a
        typical case. That floor is identical for every candidate on a
        problem, so it compresses within-group differences; the old
        wall-clock metric carried exactly the same floor.
        """
        # Built per pass and outside the collector: a candidate is free to
        # close stdin, so these are not reusable, and the allocation must not
        # land inside the counted region.
        stdins = [io.StringIO(inp) for inp in _inputs]
        sys.stdout = _sink
        try:
            with Collector() as col:
                t0 = time.perf_counter()
                for st in stdins:
                    sys.stdin = st
                    g = {"__name__": "__main__", "__builtins__": builtins}
                    try:
                        exec(code, g)
                    except SystemExit:
                        pass
                elapsed = time.perf_counter() - t0
        finally:
            sys.stdout = real_stdout
            sys.stdin = real_stdin
        return elapsed, int(col.counters.instruction_count)

    # Measurement passes: n_repeat full passes over already-verified cases.
    times, instrs = [], []
    for _ in range(n_repeat):
        total_t, total_i = measure_pass()
        times.append(total_t)
        instrs.append(total_i)

    _write({"status": "ok", "error": None,
            "n_passed": n_passed, "n_total": n_total,
            "times": times, "instrs": instrs})

main()
'''


def _limits():
    resource.setrlimit(resource.RLIMIT_AS, (_MEM_LIMIT, _MEM_LIMIT))
    try:
        resource.setrlimit(resource.RLIMIT_NPROC, (_NPROC_LIMIT, _NPROC_LIMIT))
    except (ValueError, OSError):
        pass


# Parse the required entry class and its methods from the starter code.
def parse_entry(code_prompt):
    code_prompt = _DOCSTRING.sub("", code_prompt)
    cls = _ENTRY_CLASS.findall(code_prompt)
    if len(cls) != 1:
        raise ValueError(f"cannot parse entry class from code_prompt: {cls}")
    return {
        "cls": cls[0],
        "methods": [m for m in _ENTRY_METHOD.findall(code_prompt) if m != "__init__"],
    }


# Drop a pass-bodied stub of the entry class from the runner prefix.
def _strip_entry_stub(prefix, cls):
    return re.sub(rf"^class {cls}\b.*?(?=^\S|\Z)", "", prefix, flags=re.M | re.S)


# Append the guard that raises MissingEntrypointError before the runner runs.
def _append_entry_guard(candidate_code, entry):
    return candidate_code + "\n" + _ENTRY_CHECK.format(**entry)


# Splice candidate code into the runner at the submission marker. The prelude
# goes at the very top: some runners declare a typed stub before the marker,
# so typing names must already exist there. A few templates repeat the marker;
# only the first receives the candidate, the rest are dropped so they do not
# stay in as invalid syntax. With entry given, the entry-class stub is removed
# and the entry guard is inserted between the candidate and the runner.
def assemble_program(candidate_code, runner_template, entry=None):
    if _MARKER not in runner_template:
        raise ValueError(f"runner template missing marker {_MARKER!r}")
    prefix, rest = runner_template.split(_MARKER, 1)
    if entry is not None:
        prefix = _strip_entry_stub(prefix, entry["cls"])
        candidate_code = _append_entry_guard(candidate_code, entry)
    return _PRELUDE + "\n" + prefix + candidate_code + rest.replace(_MARKER, "")


def run_candidate(
    candidate_code,
    runner_template,
    test_cases,
    evaluator_src,
    timeout=_DEFAULT_TIMEOUT,
    n_repeat=1,
    max_cases=None,
    python_bin=sys.executable,
    entry=None,
):
    """Execute candidate against test cases inside a sandboxed subprocess.

    test_cases: list of {"input": str, "output": str}
    Returns: {"status", "instr", "elapsed", "instrs", "times",
              "n_passed", "n_total", "error"}
      status, blamed on the CANDIDATE:
              ok | wrong_answer | syntax_error | runtime_error | oom | timeout
              | missing_entrypoint
      status, blamed on the HARNESS:
              sandbox_error | driver_died | infra_oom
      The split matters to reward_neo.py: candidate failures earn a graded
      penalty, harness failures are gated out of the gradient entirely.
      instr:   median user-space CPU instruction count of one full pass over
               the cases -- the efficiency metric. None unless status == "ok".
      elapsed: median wall time (s) of the same pass. Measured in the same
               region as instr, kept for the wall-vs-instruction comparison
               and for diagnosing the switch; NOT the training signal.
      instrs/times: the per-pass values behind those two medians.
    """
    try:
        program = assemble_program(candidate_code, runner_template)
        program_check = assemble_program(candidate_code, runner_template, entry)
    except ValueError as e:
        return {
            "status": "sandbox_error",
            "instr": None,
            "elapsed": None,
            "instrs": [],
            "times": [],
            "n_passed": 0,
            "n_total": len(test_cases),
            "error": str(e),
        }

    cases = test_cases[:max_cases] if max_cases else test_cases

    return _run_subprocess(
        {"program.py": program, "program_check.py": program_check},
        _DRIVER,
        {"cases": cases, "n_repeat": n_repeat, "evaluator": evaluator_src},
        timeout=timeout, python_bin=python_bin, n_total=len(cases),
    )


def run_effibench_candidate(candidate_code, test_case, timeout=_DEFAULT_TIMEOUT,
                            n_repeat=1, python_bin=sys.executable):
    """Execute native EffiBench code in the shared limited subprocess.

    Returns the same result fields as run_candidate.
    No model prompt, canonical solution or generator is executed here.
    On parent timeout/worker death n_total is 0 (unknown); the worker reports
    actual assertion counts once it has parsed and executed the suite.
    """
    for value, status, name in ((candidate_code, "syntax_error", "candidate_code"),
                                (test_case, "sandbox_error", "test_case")):
        if not isinstance(value, str):
            result = _effibench_result(status, error=name + " must be a string")
            return {**result, "instr": None, "elapsed": None}
    return _run_subprocess(
        {"candidate.py": candidate_code, "effibench_tests.py": test_case},
        # Copy this self-contained module as the EffiBench subprocess worker.
        Path(__file__).read_text(), {"n_repeat": n_repeat},
        timeout=timeout, python_bin=python_bin, n_total=0,
    )


def _run_subprocess(program_files, driver_source, spec, *, timeout,
                    python_bin, n_total):
    """Shared process/resource limits and result protocol for both backends."""
    with tempfile.TemporaryDirectory() as workdir:
        for filename, source in program_files.items():
            with open(f"{workdir}/{filename}", "w") as f:
                f.write(source)
        with open(f"{workdir}/driver.py", "w") as f:
            f.write(driver_source)
        with open(f"{workdir}/spec.json", "w") as f:
            json.dump(spec, f)

        try:
            proc = subprocess.run(
                [python_bin, "driver.py"],
                cwd=workdir,
                capture_output=True,
                text=True,
                timeout=timeout,
                preexec_fn=_limits,
            )
        except subprocess.TimeoutExpired:
            return {
                "status": "timeout",
                "instr": None,
                "elapsed": None,
                "instrs": [],
                "times": [],
                "n_passed": 0,
                "n_total": n_total,
                "error": None,
            }

        try:
            with open(f"{workdir}/result.json") as f:
                res = json.load(f)
        except FileNotFoundError:
            err = (proc.stderr or "")[-300:]
            status = "infra_oom" if "MemoryError" in err else "driver_died"
            return {
                "status": status,
                "instr": None,
                "elapsed": None,
                "instrs": [],
                "times": [],
                "n_passed": 0,
                "n_total": n_total,
                "error": err,
            }

    elapsed = statistics.median(res["times"]) if res["times"] else None
    _instrs = res.get("instrs") or []
    instr = statistics.median(_instrs) if _instrs else None
    return {
        "status": res["status"],
        "instr": instr,
        "elapsed": elapsed,
        "instrs": _instrs,
        "times": res["times"],
        "n_passed": res["n_passed"],
        "n_total": res["n_total"],
        "error": res["error"],
    }


# EffiBench native assert-script protocol. These helpers are also used when
# this module is copied into the shared limited subprocess as driver.py.
# Correctness and each measured pass use a fresh namespace; compilation
# and standard prelude setup stay outside the measured region.
# Candidates supply their own imports; only node types are provided here.
_EFFIBENCH_PRELUDE = '''
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

class TreeNode:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val, self.left, self.right, self.next = val, left, right, next
'''


class _EffiBenchMissingEntrypointError(Exception):
    pass


class EffiBenchInvalidTestError(Exception):
    pass


class _EffiBenchSuiteFailure(Exception):
    def __init__(self, cause, n_passed):
        self.cause = cause
        self.n_passed = n_passed


def _effibench_result(status, n_total=0, n_passed=0, error=None, times=None, instrs=None):
    return {"status": status, "n_total": n_total, "n_passed": n_passed,
            "error": error, "times": times or [], "instrs": instrs or []}


def _prepare_effibench_tests(source):
    """Validate/compile dataset code independently from candidate code."""
    if not isinstance(source, str) or source.strip() in ("", "None", "null"):
        raise EffiBenchInvalidTestError("EffiBench test_case is empty")
    tree = ast.parse(source, filename="effibench_tests.py")
    allowed = (ast.Assert, ast.Assign, ast.AnnAssign, ast.Expr)
    if any(not isinstance(stmt, allowed) for stmt in tree.body):
        raise EffiBenchInvalidTestError("Unsupported test control flow; expected flat assert/setup statements")
    n_total = sum(isinstance(stmt, ast.Assert) for stmt in tree.body)
    if not n_total:
        raise EffiBenchInvalidTestError("EffiBench test_case has no assertions")

    # The entry objects must always point to the candidate, not a replacement
    # defined by the test script. Other dataset object protocols need a separate
    # reviewed implementation, not a guessed mapping to Solution.
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            if node.id in {"solution", "self", "Solution"}:
                raise EffiBenchInvalidTestError("Test script rebinds candidate entry: " + node.id)
        if isinstance(node, (ast.Lambda, ast.NamedExpr, ast.ListComp,
                             ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            raise EffiBenchInvalidTestError("Unsupported deferred/nested test expression")

    methods = sorted({
        node.func.attr for stmt in tree.body
        for node in ast.walk(stmt.test if isinstance(stmt, ast.Assert) else stmt)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id in {"solution", "self"}
    })
    if not methods:
        raise EffiBenchInvalidTestError("Test script never calls solution/self; unsupported or incomplete test")
    statements = [
        (compile(ast.Module(body=[stmt], type_ignores=[]),
                 "effibench_tests.py", "exec", dont_inherit=True, optimize=0),
         isinstance(stmt, ast.Assert))
        for stmt in tree.body
    ]
    return statements, methods, n_total


def _effibench_namespace(prelude):
    namespace = {"__name__": "__main__"}
    exec(prelude, namespace)
    return namespace


def _install_effibench_candidate(candidate, namespace, methods):
    exec(candidate, namespace)
    cls = namespace.get("Solution")
    if not isinstance(cls, type):
        raise _EffiBenchMissingEntrypointError("Solution")
    for method in methods:
        if not callable(getattr(cls, method, None)):
            raise _EffiBenchMissingEntrypointError("Solution." + method)
    instance = cls()
    namespace["solution"] = instance
    namespace["self"] = instance


def _run_effibench_suite(statements, namespace):
    n_passed = 0
    for code, is_assert in statements:
        try:
            exec(code, namespace)
        except BaseException as exc:
            # SystemExit, including exit(0), is a failure, not completion.
            raise _EffiBenchSuiteFailure(exc, n_passed) from exc
        if is_assert:
            n_passed += 1
    return n_passed


def _effibench_execution_failure(exc, n_total):
    n_passed = 0
    if isinstance(exc, _EffiBenchSuiteFailure):
        n_passed, exc = exc.n_passed, exc.cause
    frames = traceback.extract_tb(exc.__traceback__)
    in_test = bool(frames and frames[-1].filename == "effibench_tests.py")
    if isinstance(exc, MemoryError):
        status = "oom"
    elif isinstance(exc, _EffiBenchMissingEntrypointError):
        status = "missing_entrypoint"
    elif isinstance(exc, AssertionError) and in_test:
        status = "wrong_answer"
    elif isinstance(exc, NameError) and in_test:
        status = "sandbox_error"  # Missing test setup, not a candidate defect.
    else:
        status = "runtime_error"
    return _effibench_result(status, n_total, n_passed, repr(exc)[:300])


class _EffiBenchOutputSink:
    def write(self, text):
        return len(text)

    def flush(self):
        pass


@contextlib.contextmanager
def _effibench_candidate_io():
    original_stdin = sys.stdin
    try:
        sys.stdin = io.StringIO("")
        with contextlib.redirect_stdout(_EffiBenchOutputSink()):
            yield
    finally:
        sys.stdin = original_stdin


def _evaluate_effibench(candidate_source, test_source, n_repeat, collector_factory):
    """Worker implementation; collector_factory is injectable for unit tests."""
    if type(n_repeat) is not int or n_repeat < 1:
        return _effibench_result("sandbox_error", error="n_repeat must be a positive integer")
    try:
        statements, methods, n_total = _prepare_effibench_tests(test_source)
    except (SyntaxError, ValueError, TypeError, EffiBenchInvalidTestError) as exc:
        return _effibench_result("sandbox_error", error="Invalid test_case: " + str(exc)[:250])
    try:
        candidate = compile(candidate_source, "candidate.py", "exec",
                            flags=__future__.annotations.compiler_flag,
                            dont_inherit=True, optimize=0)
    except (SyntaxError, ValueError, TypeError) as exc:
        return _effibench_result("syntax_error", n_total, error=str(exc)[:300])
    prelude = compile(_EFFIBENCH_PRELUDE, "effibench_prelude.py", "exec")

    # Correctness/warmup is not measured. A fresh instance prevents the check
    # pass from populating candidate caches used in the measured pass.
    try:
        with _effibench_candidate_io():
            namespace = _effibench_namespace(prelude)
            _install_effibench_candidate(candidate, namespace, methods)
            passed = _run_effibench_suite(statements, namespace)
    except BaseException as exc:
        return _effibench_execution_failure(exc, n_total)

    try:
        with collector_factory():
            pass
    except Exception as exc:
        return _effibench_result(
            "sandbox_error", n_total, passed,
            "Instruction counter unavailable: " + repr(exc)[:220],
        )

    times, instrs = [], []
    for _ in range(n_repeat):
        # Standard support code is prepared outside the counter. Candidate
        # definitions and __init__ run inside it, preventing unmeasured work.
        with _effibench_candidate_io():
            try:
                namespace = _effibench_namespace(prelude)
            except Exception as exc:
                return _effibench_result("sandbox_error", n_total, error=repr(exc)[:300])
            try:
                with collector_factory() as collector:
                    start = time.perf_counter()
                    try:
                        _install_effibench_candidate(candidate, namespace, methods)
                    except BaseException as exc:
                        raise _EffiBenchSuiteFailure(exc, 0) from exc
                    passed = _run_effibench_suite(statements, namespace)
                    elapsed = time.perf_counter() - start
                instructions = int(collector.counters.instruction_count)
            except _EffiBenchSuiteFailure as exc:
                return _effibench_execution_failure(exc, n_total)
            except Exception as exc:
                return _effibench_result("sandbox_error", n_total, error=repr(exc)[:300])
        if instructions <= 0 or not math.isfinite(elapsed) or elapsed <= 0:
            return _effibench_result("sandbox_error", n_total, error="Invalid instruction/time measurement")
        times.append(elapsed)
        instrs.append(instructions)
    return _effibench_result("ok", n_total, passed, times=times, instrs=instrs)


def _effibench_worker_main():
    try:
        spec = json.loads(Path("spec.json").read_text())

        def collector_factory():
            from cirron import Collector
            return Collector()

        result = _evaluate_effibench(
            Path("candidate.py").read_text(),
            Path("effibench_tests.py").read_text(),
            spec["n_repeat"], collector_factory,
        )
    except BaseException as exc:
        result = _effibench_result(
            "infra_oom" if isinstance(exc, MemoryError) else "sandbox_error",
            error=repr(exc)[:300],
        )
    Path("result.json").write_text(json.dumps(result))


if __name__ == "__main__":
    _effibench_worker_main()
