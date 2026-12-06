"""Sample the untrained policy on the training pool and measure raw efficiency.

No reward calculation or weight updates. Keep build_prompt shared with training.
The old t_ori file ONLY selects training problem IDs; measurement uses every
provided test case once, matching the all-solutions precompute run.

--stage all launches generation and measurement in separate processes so vLLM
exits before CPU measurement. Outputs: completions.jsonl, measurements.jsonl,
meta.json under --out_dir. Use --resume with the same settings after interruption;
recorded failures are also skipped. An unfinished final JSONL line is retried.

To measure saved answers with the current runner, use --stage measure
--completions_from OLD_DIR --out_dir NEW_DIR. Generation settings and problem
IDs come from OLD_DIR; its files are read-only. NEW_DIR receives an exact copy
of the completions, new measurement metadata, and new measurements. Resume with
the same command plus --resume. No model is loaded for this mode.
"""

import argparse
import ast
import fcntl
import hashlib
import json
import math
import os
import random
import re
import socket
import subprocess
import sys
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from html.parser import HTMLParser
from pathlib import Path
import typing

_PILOT_ROOT = Path(__file__).resolve().parent
_ROOT = _PILOT_ROOT.parent
sys.path.insert(0, str(_ROOT))

from datasets import load_dataset
import sandbox_neo
from sandbox_neo import parse_entry, run_candidate
from reward_neo import _DATASET, RewardContext, extract_code

_MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"

_LEGACY_PROMPT = os.environ.get("RLOO_LEGACY_PROMPT", "") not in ("", "0")

_SYSTEM_LEGACY = ("You are an expert Python programmer. Write correct and highly "
                  "efficient code: prefer optimal algorithms and low-overhead "
                  "implementations.")

_USER_TMPL_LEGACY = """Solve the following problem in Python.

{question}

Complete the following starter code. Your solution must be as fast as \
possible while remaining correct.

```python
{code_prompt}
```

Reply with a single Python code block containing the full solution."""

_USER_TMPL = """Solve the following problem in Python.

{question}

Complete the following starter code.

```python
{code_prompt}
```

Reply with a single Python code block containing the full solution."""


def build_prompt(question_content, code_prompt):
    if _LEGACY_PROMPT:
        return [
            {"role": "system", "content": _SYSTEM_LEGACY},
            {"role": "user", "content": _USER_TMPL_LEGACY.format(
                question=question_content, code_prompt=code_prompt)},
        ]
    return [
        {"role": "user", "content": _USER_TMPL.format(
            question=question_content, code_prompt=code_prompt)},
    ]


class _EffiBenchHTMLText(HTMLParser):
    """Preserve paragraph/code boundaries and exponents in HTML descriptions."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in {"p", "div", "pre", "br", "li", "h1", "h2", "h3"}:
            self.parts.append("\n")
        if tag == "li":
            self.parts.append("- ")
        elif tag == "sup":
            self.parts.append("^(")
        elif tag == "sub":
            self.parts.append("_(")

    def handle_endtag(self, tag):
        if tag in {"p", "div", "pre", "li", "h1", "h2", "h3"}:
            self.parts.append("\n")
        elif tag in {"sup", "sub"}:
            self.parts.append(")")

    def handle_data(self, data):
        self.parts.append(data)


def _effibench_question(row):
    """Use the native Markdown statement, falling back to readable HTML text."""
    markdown = row.get("markdown_description")
    if isinstance(markdown, str) and markdown.strip():
        return markdown.strip()
    description = row.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Missing EffiBench problem description")
    parser = _EffiBenchHTMLText()
    parser.feed(description)
    parser.close()
    question = "\n".join(line.rstrip() for line in "".join(parser.parts).splitlines())
    question = re.sub(r"\n{3,}", "\n\n", question).strip()
    if not question:
        raise ValueError("Empty EffiBench problem description after HTML parsing")
    return question


def _effibench_starter_code(canonical_solution, test_case):
    """Read entry signatures statically; never execute the solution or tests.

    Only methods called by the native solution/self test protocol are exposed.
    Bodies, docstrings, helper methods and class/module implementation are omitted.
    Test validity and executability are checked separately by reward/sandbox.
    """
    if not isinstance(test_case, str) or not test_case.strip():
        raise ValueError("Missing EffiBench test_case for entry discovery")
    tests = ast.parse(test_case, filename="effibench_tests.py")
    required = {
        node.func.attr for stmt in tests.body
        for node in ast.walk(stmt.test if isinstance(stmt, ast.Assert) else stmt)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id in {"solution", "self"}
    }
    if not required:
        raise ValueError("No solution/self entry calls in EffiBench test_case")
    if not isinstance(canonical_solution, str) or not canonical_solution.strip():
        raise ValueError("Missing EffiBench canonical_solution for entry signatures")
    tree = ast.parse(canonical_solution, filename="effibench_canonical.py")
    classes = [node for node in tree.body
               if isinstance(node, ast.ClassDef) and node.name == "Solution"]
    if len(classes) != 1:
        raise ValueError("Expected exactly one Solution class in EffiBench canonical_solution")
    methods = [node for node in classes[0].body
               if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
               and node.name in required]
    names = [node.name for node in methods]
    if set(names) != required or len(names) != len(set(names)):
        raise ValueError("Missing or duplicate EffiBench entry method signatures")

    annotation_names = set()
    has_annotations = False
    for method in methods:
        if isinstance(method, ast.AsyncFunctionDef):
            raise ValueError("Async EffiBench entry methods are unsupported")
        if any(not isinstance(d, ast.Name) or d.id not in {"staticmethod", "classmethod"}
               for d in method.decorator_list):
            raise ValueError("Unsupported EffiBench entry method decorator")
        # Defaults are interface metadata; executable expressions could expose
        # implementation code or require globals deliberately omitted below.
        for default in method.args.defaults + method.args.kw_defaults:
            if default is not None:
                try:
                    ast.literal_eval(default)
                except (ValueError, TypeError) as exc:
                    raise ValueError("Nonliteral EffiBench entry argument default") from exc
        args = method.args
        parameters = args.posonlyargs + args.args + args.kwonlyargs
        parameters += [p for p in (args.vararg, args.kwarg) if p is not None]
        for annotation in [method.returns] + [p.annotation for p in parameters]:
            if annotation is not None:
                has_annotations = True
                annotation_names.update(n.id for n in ast.walk(annotation)
                                        if isinstance(n, ast.Name))
        method.body = [ast.Pass()]
        method.type_comment = None

    imports = []
    if has_annotations:
        # ListNode/TreeNode are supplied by the sandbox; defer their annotations.
        imports.append("from __future__ import annotations")
    if "typing" in annotation_names:
        imports.append("import typing")
    typing_names = sorted(annotation_names.intersection(typing.__all__))
    if typing_names:
        imports.append("from typing import " + ", ".join(typing_names))
    skeleton = ast.ClassDef(name="Solution", bases=[], keywords=[],
                           body=methods, decorator_list=[])
    code = ast.unparse(ast.fix_missing_locations(skeleton))
    return "\n".join(imports) + "\n\n" + code if imports else code


def build_effibench_prompt(row, fallback=False):
    """Build shared chat messages from one native DONG19/EffiBench row.

    canonical_solution supplies signatures only, not a performance reference.
    The existing default/legacy prompt templates remain shared with Venus.
    fallback=True uses _effibench_fallback_starter when tests give no entry.
    """
    try:
        question = _effibench_question(row)
        try:
            starter = _effibench_starter_code(row.get("canonical_solution"), row.get("test_case"))
        except (SyntaxError, ValueError, TypeError):
            if not fallback:
                raise
            starter = _effibench_fallback_starter(row.get("canonical_solution"))
    except (SyntaxError, ValueError, TypeError) as exc:
        raise ValueError(f"EffiBench problem {row.get('problem_idx', '?')}: {exc}") from exc
    return build_prompt(question, starter)


def _effibench_fallback_starter(canonical_solution):
    """Signatures of the last Solution class's public methods, else a bare class."""
    try:
        tree = ast.parse(canonical_solution or "", filename="effibench_canonical.py")
    except SyntaxError:
        return "class Solution:\n    pass"
    classes = [node for node in tree.body
               if isinstance(node, ast.ClassDef) and node.name == "Solution"]
    methods = [node for node in (classes[-1].body if classes else [])
               if isinstance(node, ast.FunctionDef) and not node.name.startswith("_")]
    if not methods:
        return "class Solution:\n    pass"
    for method in methods:
        method.body = [ast.Pass()]
        method.decorator_list = []
        method.type_comment = None
    skeleton = ast.ClassDef(name="Solution", bases=[], keywords=[],
                            body=methods, decorator_list=[])
    code = ast.unparse(ast.fix_missing_locations(skeleton))
    return "from __future__ import annotations\n\n" + code



def _hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _key(record):
    return str(record["problem_id"]), record["k_index"]


def _decode_records(data, allowed, path, allow_partial=False):
    """Parse saved rows; source completions must be complete and unambiguous."""
    records = {}
    valid_end = 0
    for line in data.splitlines(keepends=True):
        if not line.endswith(b"\n"):
            if allow_partial:
                break
            raise ValueError(f"Incomplete final line in {path}")
        record = json.loads(line)
        key = _key(record)
        if key not in allowed or key in records:
            raise ValueError(f"Unexpected/duplicate sample {key} in {path}")
        records[key] = record
        valid_end += len(line)
    return records, valid_end


def _read_records(path, allowed):
    """Validate destination rows and remove only an interrupted final line."""
    if not path.exists():
        return {}
    data = path.read_bytes()
    records, valid_end = _decode_records(data, allowed, path, allow_partial=True)
    if valid_end != len(data):
        with path.open("r+b") as stream:
            stream.truncate(valid_end)
    return records


def _write_record(stream, record):
    stream.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")
    stream.flush()


def _validate_completions(completions):
    for record in completions.values():
        code = extract_code(record["completion"])
        if record["split"] != "train" or record["code"] != code or record["code_sha256"] != (
                _hash(code) if code is not None else None):
            raise ValueError("Saved completion/code hash mismatch")


def _measurement_config(args):
    return {
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sandbox_sha256": hashlib.sha256(Path(sandbox_neo.__file__).read_bytes()).hexdigest(),
        "python_executable": str(Path(sys.executable).resolve()),
        "python_version": sys.version, "test_cases": "all", "n_loops": 1,
        "n_repeat": args.n_repeat, "timeout_s": args.timeout,
    }


def _save_config(args, out, config):
    meta_path = out / "meta.json"
    if meta_path.exists():
        if not args.resume:
            raise ValueError("Output already exists; use --resume or a new --out_dir")
        if json.loads(meta_path.read_text()) != config:
            raise ValueError("Configuration changed; use a new --out_dir")
    else:
        if any((out / name).exists() for name in
               ("completions.jsonl", "measurements.jsonl")):
            raise ValueError("Results exist without metadata; use a new --out_dir")
        temp = out / "meta.json.tmp"
        temp.write_text(json.dumps(config, indent=2) + "\n")
        temp.replace(meta_path)


def _prepare_remeasurement(args, out):
    source = Path(args.completions_from).expanduser().resolve()
    if source == out.resolve():
        raise ValueError("--completions_from and --out_dir must be different directories")
    meta_bytes = (source / "meta.json").read_bytes()
    original = json.loads(meta_bytes)
    if (original.get("schema_version") not in (1, 2)
            or original.get("dataset") != _DATASET or original.get("split") != "train"):
        raise ValueError("Unsupported source metadata or dataset/split")
    picked = original["problem_ids"]
    k = original["k"]
    if (not picked or any(not isinstance(pid, str) for pid in picked)
            or len(set(picked)) != len(picked) or type(k) is not int or k < 1):
        raise ValueError("Invalid source problem_ids or k")
    if args.expected_problems and len(picked) != args.expected_problems:
        raise ValueError(f"Expected {args.expected_problems} problems, got {len(picked)}")
    allowed = {(pid, index) for pid in picked for index in range(k)}
    source_path = source / "completions.jsonl"
    completion_bytes = source_path.read_bytes()
    completions, _ = _decode_records(completion_bytes, allowed, source_path)
    if set(completions) != allowed:
        raise ValueError("Source completions are incomplete; finish generation first")
    _validate_completions(completions)

    # Reuse the exact original problem pool, even if t_ori has since changed.
    dataset = load_dataset(_DATASET, split="train")
    if dataset._fingerprint != original["dataset_fingerprint"]:
        raise ValueError("Source dataset fingerprint differs from the current dataset")
    rows = {str(row["problem_id"]): row for row in dataset}
    if set(picked) - rows.keys():
        raise ValueError("Source problems are missing from the current dataset")
    config = {
        **original, "schema_version": 2, "run_mode": "remeasure",
        **_measurement_config(args),
        "completions_source": {
            "directory": str(source),
            "meta_sha256": hashlib.sha256(meta_bytes).hexdigest(),
            "completions_sha256": hashlib.sha256(completion_bytes).hexdigest(),
            "metadata": original,
        },
    }
    _save_config(args, out, config)
    destination = out / "completions.jsonl"
    if destination.exists():
        if destination.read_bytes() != completion_bytes:
            raise ValueError("Destination completions differ from the source snapshot")
    else:
        temp = out / "completions.jsonl.tmp"
        temp.write_bytes(completion_bytes)
        temp.replace(destination)
    args.k = k
    print(f"Reusing {len(completions)} saved answers from {source}; "
          f"{len(picked)} problems x {k}; output={out}", flush=True)
    return picked, rows


def _prepare(args, out):
    if args.completions_from:
        return _prepare_remeasurement(args, out)
    # Same usable_ids() rule as train_rloo_neo._build_dataset; never call score().
    ctx = RewardContext(args.t_ori)
    dataset = load_dataset(_DATASET, split="train")
    rows = {str(row["problem_id"]): row for row in dataset}
    pool = sorted(ctx.usable_ids() & rows.keys(), key=int)
    if args.problem_ids and args.problem_ids != "all":
        wanted = {str(pid) for pid in json.loads(
            Path(args.problem_ids).read_text())["problem_ids"]}
        if wanted - set(pool):
            raise ValueError("Requested problem IDs are outside the training pool")
        pool = [pid for pid in pool if pid in wanted]
    picked = (random.Random(args.seed).sample(pool, args.n_problems)
              if args.n_problems else pool)
    if not picked:
        raise ValueError("No training problems selected")
    if args.expected_problems and len(picked) != args.expected_problems:
        raise ValueError(f"Expected {args.expected_problems} problems, got {len(picked)}")
    config = {
        "schema_version": 1, "dataset": _DATASET, "split": "train",
        "dataset_fingerprint": dataset._fingerprint, "problem_ids": picked,
        "model": args.model, "revision": args.revision,
        "k": args.k, "temperature": args.temperature, "top_p": 1.0,
        "max_tokens": args.max_tokens, "max_model_len": args.max_model_len,
        "seed": args.seed, "legacy_prompt": _LEGACY_PROMPT,
        "prompt_sha256": _hash(json.dumps([
            build_prompt(rows[pid]["question_content"], rows[pid]["code_prompt"])
            for pid in picked], ensure_ascii=False)),
        **_measurement_config(args),
    }
    _save_config(args, out, config)
    print(f"{len(picked)} problems x {args.k} = {len(picked) * args.k} answers; "
          f"stage={args.stage}; output={out}", flush=True)
    return picked, rows


def _generate(args, out, picked, rows, completed):
    missing = [pid for pid in picked
               if any((pid, k) not in completed for k in range(args.k))]
    if not missing:
        print("All completions already saved", flush=True)
        return
    from vllm import LLM, SamplingParams
    llm = LLM(model=args.model, revision=args.revision,
              gpu_memory_utilization=args.gpu_mem,
              max_model_len=args.max_model_len, seed=args.seed)
    with (out / "completions.jsonl").open("a", encoding="utf-8") as stream:
        for start in range(0, len(missing), args.batch_size):
            batch = missing[start:start + args.batch_size]
            prompts = [build_prompt(rows[pid]["question_content"],
                                    rows[pid]["code_prompt"]) for pid in batch]
            # Per-problem seeds keep sampling independent of which batches resume.
            params = [SamplingParams(
                n=args.k, temperature=args.temperature, top_p=1.0,
                max_tokens=args.max_tokens,
                seed=int(_hash(f"{args.seed}:{pid}")[:8], 16)) for pid in batch]
            outputs = llm.chat(prompts, params)
            if len(outputs) != len(batch):
                raise RuntimeError("vLLM returned an incomplete batch")
            for pid, output in zip(batch, outputs):
                if len(output.outputs) != args.k:
                    raise RuntimeError(f"Incomplete generation for {pid}")
                for k, answer in enumerate(output.outputs):
                    if (pid, k) in completed:
                        continue
                    code = extract_code(answer.text)
                    record = {
                        "split": "train", "problem_id": pid, "k_index": k,
                        "completion": answer.text, "code": code,
                        "code_sha256": _hash(code) if code is not None else None,
                        "n_tokens": len(answer.token_ids),
                        "finish_reason": answer.finish_reason,
                    }
                    _write_record(stream, record)
                    completed[(pid, k)] = record
            print(f"Generated {len(completed)}/{len(picked) * args.k} answers", flush=True)


def _measure_one(completion, row, timeout, n_repeat):
    cases = json.loads(row["test_cases"])
    record = {
        "split": "train", "problem_id": completion["problem_id"],
        "k_index": completion["k_index"],
        "code_sha256": completion["code_sha256"],
        "n_cases_used": len(cases), "n_loops": 1,
        "n_repeat": n_repeat, "timeout_s": timeout,
        "hostname": socket.gethostname(), "slurm_job_id": os.environ.get("SLURM_JOB_ID"),
    }
    result = {"status": "unparseable", "instr": None, "elapsed": None,
              "instrs": [], "times": [], "n_passed": 0,
              "n_total": len(cases), "error": None}
    code = completion["code"]
    if code and code.strip():
        try:
            if not cases:
                raise ValueError("No test cases")
            result = run_candidate(
                code, row["test_case_runners"], cases, row["test_case_evaluator"],
                timeout=timeout, n_repeat=n_repeat, python_bin=sys.executable,
                entry=parse_entry(row["code_prompt"]))
        except Exception as exc:
            result.update(status="worker_error", error=repr(exc))
    record.update(result)
    return record


def _measure(args, out, picked, rows, completions, allowed):
    if set(completions) != allowed:
        raise ValueError("Generate all answers before measuring (--stage generate)")
    done = _read_records(out / "measurements.jsonl", allowed)
    for key, record in done.items():
        if record["code_sha256"] != completions[key]["code_sha256"]:
            raise ValueError(f"Saved code changed for {key}")
    jobs = iter(record for key, record in completions.items() if key not in done)
    counts = Counter(record["status"] for record in done.values())
    count = len(done)
    with (out / "measurements.jsonl").open("a", encoding="utf-8") as stream, \
            ProcessPoolExecutor(max_workers=args.workers) as executor:
        pending = set()
        exhausted = False
        while pending or not exhausted:
            while not exhausted and len(pending) < 2 * args.workers:
                try:
                    record = next(jobs)
                except StopIteration:
                    exhausted = True
                    break
                row = rows[record["problem_id"]]
                harness = {name: row[name] for name in
                           ("test_cases", "test_case_runners", "test_case_evaluator", "code_prompt")}
                pending.add(executor.submit(_measure_one, record, harness,
                                            args.timeout, args.n_repeat))
            if not pending:
                break
            finished, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in finished:
                result = future.result()
                _write_record(stream, result)
                counts[result["status"]] += 1
                count += 1
                if count % 100 == 0 or count == len(allowed):
                    print(f"Measured {count}/{len(allowed)}; passed={counts['ok']}", flush=True)
    print(f"Saved {count} measurements; passed={counts['ok']}; "
          "elapsed=wall seconds, instr=user CPU instructions", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("all", "generate", "measure"), default="all")
    parser.add_argument("--completions_from", default=None, metavar="OLD_DIR",
                        help="with --stage measure, reuse OLD_DIR's answers and generation "
                             "settings in a different --out_dir; never load the model")
    parser.add_argument("--model", default=_MODEL)
    parser.add_argument("--revision", default=None, help="optional pinned model revision")
    parser.add_argument("--n_problems", type=int, default=0, help="0 = full training pool")
    parser.add_argument("--problem_ids", default="all")
    parser.add_argument("--expected_problems", type=int, default=0)
    parser.add_argument("--k", type=int, default=8)
    parser.add_argument("--temperature", type=float, default=1.0)
    parser.add_argument("--max_tokens", type=int, default=1024)
    parser.add_argument("--seed", type=int, default=3)
    parser.add_argument("--t_ori", default=str(_ROOT / "t_ori_a100_instr.json"),
                        help="only used to select the same problem IDs as training")
    parser.add_argument("--n_repeat", type=int, default=1)
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=24)
    parser.add_argument("--batch_size", type=int, default=32)
    parser.add_argument("--gpu_mem", type=float, default=0.9)
    parser.add_argument("--max_model_len", type=int, default=4096)
    parser.add_argument("--out_dir", default=str(_PILOT_ROOT / "pilot_result" / "base_qwen2.5"))
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.completions_from:
        if args.stage != "measure":
            parser.error("--completions_from requires --stage measure")
        if args.n_problems or args.problem_ids != "all":
            parser.error("--completions_from reuses the original problem IDs; "
                         "do not pass --n_problems or --problem_ids")
        if Path(args.completions_from).expanduser().resolve() == Path(args.out_dir).expanduser().resolve():
            parser.error("--completions_from and --out_dir must be different directories")
    if min(args.k, args.max_tokens, args.workers, args.batch_size, args.n_repeat) < 1:
        parser.error("k, max_tokens, workers, batch_size and n_repeat must be positive")
    if args.n_problems < 0 or args.expected_problems < 0:
        parser.error("problem counts must be nonnegative")
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("timeout must be finite and positive")
    if not math.isfinite(args.temperature) or args.temperature <= 0:
        parser.error("temperature must be finite and positive for independent samples")
    if args.stage == "all":
        # Process exit releases vLLM and its workers before any timing starts.
        command = [sys.executable, str(Path(__file__).resolve()), *sys.argv[1:]]
        subprocess.run([*command, "--stage", "generate"], check=True)
        subprocess.run([*command, "--stage", "measure", "--resume"], check=True)
        return
    out = Path(args.out_dir).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    with (out / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        picked, rows = _prepare(args, out)
        allowed = {(pid, k) for pid in picked for k in range(args.k)}
        completions = _read_records(out / "completions.jsonl", allowed)
        _validate_completions(completions)
        if args.stage == "generate":
            _generate(args, out, picked, rows, completions)
        else:
            _measure(args, out, picked, rows, completions, allowed)


if __name__ == "__main__":
    main()
