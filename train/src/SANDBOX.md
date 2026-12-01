# Sandbox backends

`sandbox_neo.py` retains the Venus API and exposes the original EffiBench
backend. Both share `_run_subprocess`, resource limits, timeout handling and
result normalization. Venus's driver and measurement region are unchanged.
EffiBench validation and worker helpers live in the same `sandbox_neo.py` file,
with separate methods for its native assert scripts. No Venus conversion or
additional backend module is needed.

## Calling EffiBench

From a script which has `train_rloo/` on `sys.path`:

```python
from sandbox_neo import run_effibench_candidate

result = run_effibench_candidate(
    candidate_code=generated_python,
    test_case=row["test_case"],  # DONG19/EffiBench native string
    timeout=60,
    n_repeat=3,
)
```

Inputs are source code, not model messages or Markdown code fences. No canonical
solution, performance reference or test generator is executed by this API.
Both backends need only `sandbox_neo.py` when snapshotting sandbox code.
For EffiBench, this module is copied into the temporary subprocess directory
and its main entrypoint runs `_effibench_worker_main`.

Results use the existing fields: `status`, `instr`, `elapsed`, `instrs`, `times`,
`n_passed`, `n_total`, `error`. `instr`/`elapsed` are medians of whole-suite
measurements. Failures have no measurements. Assertion counts are reported once
the suite is valid; a parent timeout or worker death reports unknown counts as 0.

## Supported scripts and error attribution

- Flat top-level asserts, assignments and expression statements are supported.
- The worker checks required methods, creates a no-argument `Solution()` and
  binds both `solution` and `self` to it (the latter supports problem 875).
- Only LeetCode-style `ListNode`/`TreeNode` are supplied. Candidates must include
  their own library imports; no library names are injected into their namespace.
  Python built-ins such as three-argument `pow` retain their normal behavior.
- Test statements share state within a suite. Every correctness/measurement
  pass gets a fresh namespace and instance; setup and input literals run again.
- Empty scripts, malformed scripts, missing test names, unsupported object
  protocols/control flow and scripts without candidate calls are harness errors
  (`sandbox_error`), not incorrect model answers. They need dataset-level repair
  or exclusion. In particular, the runner cannot reconstruct missing inputs from
  `assert nums == ...` or `<ListNode object at ...>` text.
- Failed test assertions are `wrong_answer`; candidate exceptions are
  `runtime_error`/`oom`; missing classes/methods are `missing_entrypoint`.
  `SystemExit(0)` is a failure and cannot skip the rest of the suite successfully.
- Assertions are explicitly compiled with optimization disabled. Never strip
  them for profiling: the method calls themselves often live inside assertions.

## Measurement boundary

The initial correctness pass is unmeasured. Source compilation and standard
prelude setup are outside the counter. Each measured pass uses one Cirron
Collector around candidate loading/initialization and all test statements.
That includes candidate top-level code, `__init__`, argument construction,
method calls, assertion comparisons and statement-loop overhead. This prevents
moving computation into initialization from hiding its cost. It is a workload
instruction count, not isolated method-only cost; absolute costs should not be
compared across datasets with different harnesses.

Missing or failing hardware counters return `sandbox_error`; no fabricated or
wall-clock substitute is used. The backend uses the existing subprocess/resource
isolation, not a new security boundary.

## Validation

From `rloo/`:

```bash
source /home/jiaweiq/rl_benchmarking/rlTrain/rloo/conda_acti.sh
python -c 'import os, sys; print(os.environ.get("CONDA_DEFAULT_ENV"), sys.executable)'
python -m unittest discover -s train_rloo/tests -v
```

Unit/process tests inject a fake hardware counter only in tests, including the
Venus regression path. A real-counter smoke check was also run on local native
EffiBench problems 3, 4, 11 and 875 (100 assertions each, two measurement passes).
Malformed problems 31 and 82 returned `sandbox_error`. This is not an audit of
all 1,000 problems; canonical success alone also does not prove test adequacy.

## Reward integration

`reward_neo.py` now selects native loading/execution methods inside the existing
`RewardContext`; both backends share the scoring, penalties and logging code:

```python
from reward_neo import make_reward_fn

reward_fn = make_reward_fn(
    dataset="effibench",  # also accepts "DONG19/EffiBench"
    reference_bonus=0,
    completion_log_path=None,
)
usable_ids = reward_fn.ctx.usable_ids()
excluded_reasons = reward_fn.ctx.excluded_problems
scores = reward_fn(completions=generated_completions, problem_id=problem_ids)
```

EffiBench defaults to zero bonus and rejects a positive bonus. Loading validates
native test scripts using the backend's own static checks and records rejected
IDs/reasons; it does not execute generators or canonical solutions. This startup
validation can take time on large scripts. Passing static validation does not
certify correctness or test adequacy; the final training pool still needs an
execution audit. `ctx.problems` retains the native `problem_idx` and `test_case`.

Venus remains the default, with bonus 0.08 and its original reference-selected
workload. Explicit `reference_bonus=0` on either backend skips all reference-file
access and reference ratios. In that mode Venus runs all provided cases once per
repeat. Reference log fields are null, and logs include the HF dataset ID.
The direct legacy `RewardContext(path, split, require_metric)` call still defaults
to reference-backed Venus execution for existing pilot callers.

## Shared prompt construction

`pilot/pilot_sample.py` provides `build_effibench_prompt(row)` for a native
EffiBench row, reusing the existing `build_prompt` default/legacy templates:

```python
from pilot.pilot_sample import build_effibench_prompt

messages = build_effibench_prompt(row)
```

The question uses `markdown_description`, falling back to readable text from
HTML `description`. AST parsing discovers the `solution`/`self` methods called
by `test_case` and extracts only their signatures from `canonical_solution`.
Method bodies become `pass`; implementation docstrings, auxiliary methods,
class state and module code are omitted. Neither source is executed. Test
scripts and generators are not included in the prompt; examples already in
the problem description are retained. Invalid/missing entry signatures raise
`ValueError` with the problem ID. This does not replace sandbox test validation.

Typing imports and deferred annotations preserve interface types, including
the `ListNode`/`TreeNode` names supplied by the sandbox. Performance reference
files remain unnecessary when the reward bonus is zero; reading a canonical
solution to extract its signature does not measure it or include its answer.

A construction check over the local 1,000-row snapshot produced 917 prompts
with compilable stubs and rejected 83 rows with missing/invalid tests or entry
signatures. For example, problem 1650 defines `lowestCommonAncestor` but its
tests call `twoSum`; the builder reports this mismatch instead of guessing a
signature. These counts describe prompt construction only, not execution or
training eligibility; the training pool must also pass reward/sandbox checks.

## Training entrypoint

`train_rloo/train_rloo_neo.py` now accepts `--dataset effibench` (default:
`venus`). It selects the native dataset and prompt builder and passes the same
dataset selection to the reward. An omitted `--reference_bonus` delegates to
the reward defaults: Venus 0.08, EffiBench 0. A positive EffiBench bonus is
rejected. The reference path is not accessed for EffiBench.

The training pool intersects sandbox static eligibility with successful prompt
construction. Requested IDs accept strings or integers, and `--limit` applies
after validation so rejected rows do not consume the limit. Empty selections
fail before model loading. RLOO receives only `prompt` and `problem_id`, with
the latter copied from native EffiBench `problem_idx` as a string.

From `rloo/`, a data-only check without model loading or GPU training is:

```bash
source /home/jiaweiq/rl_benchmarking/rlTrain/rloo/conda_acti.sh
python -c 'import os, sys; print(os.environ.get("CONDA_DEFAULT_ENV"), sys.executable)'
HF_HOME=/home/jiaweiq/hf_cache python train_rloo/train_rloo_neo.py \
  --dataset effibench --prepare_only --output_dir training_result/effibench_check
```

For training, omit `--prepare_only` and supply the desired model/training
parameters. Both paths write `training_data.json` inside `--output_dir`, with
the dataset fingerprint, effective bonus, selected IDs, prompt hash and rejected
IDs/reasons. Rejection stages distinguish sandbox checks from prompt checks.
Resume compares this report to prevent switching datasets, prompts or selected
IDs. Legacy Venus checkpoints without a report remain supported with a warning;
EffiBench resume requires the original report.

These are static checks. A full correctness audit and real GPU training smoke
test are still separate validation steps. The sbatch launchers, other training
entrypoints and standalone pilot CLI have not been switched to EffiBench.
