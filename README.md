# RLOO on EffiBench: Qwen2.5-Coder 0.5B / 1.5B

## Method

RLOO fine-tuning (TRL, LoRA) of Qwen2.5-Coder-Instruct on EffiBench (`DONG19/EffiBench`,
split=train). The reward scores both correctness and code efficiency, where efficiency
is measured in CPU instructions (cirron / perf_event_open).

## Training

Each model size is trained on two datasets:

- **Full pool**: all 880 eligible problems.
- **Subset**: the problems the base model can solve. The base model answers each of the
  880 problems 32 times (`temperature=1.0`, `max_tokens=1024`); a problem is kept when
  at least one answer passes the tests. 0.5B keeps 258 problems, 1.5B keeps 555.

| Item | Value |
|---|---|
| Geometry | K=64, per_device=8, grad_accum=16 |
| Optimizer | lr=3e-6 (constant), beta=0, max_grad_norm=20, seed=3 |
| Reward | pass: $R = 1 + \frac{C - C_{\min}}{C_{\max} - C_{\min}}$, $C = -\ln(\text{CPU instructions})$, min/max over passing samples of the same problem; fail: $0$ (wrong / timeout / error), $-0.5$ (no `class Solution`), $-1.5$ (syntax error) |
| Candidate timeout | 60 s |
| Steps | 2 epochs, 2 problems/step |

## Results (EvalPerf)

Evaluated on EvalPerf (evalplus), 118 tasks, `n_samples=100`, `temperature=1.0`,
`min_correct=10`, `max_profile=20`.

| Model | Training data | DPS | DPS_norm | Pass@1 | Profiled tasks |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct (base) | – | 78.1 | 75.9 | 45.1% | 86 / 118 |
| + RLOO | full pool (880) | 79.8 | 76.0 | 51.4% | 81 / 118 |
| + RLOO | subset (258) | 81.1 | 77.7 | 48.7% | 83 / 118 |
| Qwen2.5-Coder-1.5B-Instruct (base) | – | 77.6 | 76.9 | 59.4% | 106 / 118 |
| + RLOO | full pool (880) | 77.7 | 76.3 | 67.7% | 102 / 118 |
| + RLOO | subset (555) | 78.9 | 77.2 | 65.9% | 102 / 118 |
