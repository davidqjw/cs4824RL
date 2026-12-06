# Ablation summary

- `base`: base model, no training
- `B`: baseline: spread pool, correctness + efficiency, attention + MLP
- `R0`: reward: correctness only
- `P1`: LoRA: attention only
- `P2`: LoRA: MLP only
- `D1`: data: full pool
- `D2`: data: base-solvable pool

### Setup as run

| arm | training pool (problems) | s_max_cap | LoRA targets | trainable params | steps | epochs | train hours | node | parameters differing from B |
|---|---|---|---|---|---|---|---|---|---|
| B | train_spread (250) | 2.0 | all | 36,929,536 | 156 | 5.03 | 2.7 | tc-dgx007 | – |
| R0 | train_spread (250) | 1.0 | all | 36,929,536 | 156 | 5.03 | 2.8 | tc-dgx007 | `_S_MAX_CAP` |
| P1 | train_spread (250) | 2.0 | attn | 8,716,288 | 156 | 5.03 | 2.7 | tc-dgx005 | `_LORA_TARGETS` |
| P2 | train_spread (250) | 2.0 | mlp | 28,213,248 | 156 | 5.03 | 2.5 | tc-dgx003 | `_LORA_TARGETS` |
| D1 | train_full (704) | 2.0 | all | 36,929,536 | 156 | 1.77 | 3.5 | tc-dgx005 | `_SUBSET` |
| D2 | train_pass1 (444) | 2.0 | all | 36,929,536 | 156 | 2.84 | 3.3 | tc-gpu001 | `_SUBSET` |

Read from each run's snapshot, trainer state and log. `epochs` is how many times the pool was passed over within the same number of steps.

### Training

| arm | problems seen (revisited) | step-1 pass % | pass % first → last visit | d_pass | format errors % first → last | instr_saved % last vs first visit | faster_prob % | problems compared | groups with efficiency signal % | groups with no pass % |
|---|---|---|---|---|---|---|---|---|---|---|
| B | 250 (250) | 45.3 | 51.6 → 75.0 | +23.4 [+21.2, +25.6] | 7.0 → 1.4 | +5.8 [+2.2, +9.4] | 55.7 [53.7, 57.8] | 226 | 98.8 | 0.2 |
| R0 | 250 (250) | 45.3 | 52.0 → 74.0 | +22.0 [+19.7, +24.2] | 6.8 → 1.7 | +6.8 [+2.1, +11.0] | 56.0 [53.9, 58.5] | 230 | 99.0 | 0.3 |
| P1 | 250 (250) | 45.3 | 51.9 → 64.6 | +12.7 [+10.7, +14.6] | 7.2 → 3.4 | +7.6 [+3.3, +12.0] | 54.2 [52.0, 56.4] | 230 | 97.7 | 0.7 |
| P2 | 250 (250) | 45.3 | 52.0 → 73.2 | +21.2 [+19.3, +23.3] | 6.1 → 1.9 | +12.3 [+6.8, +17.9] | 56.5 [54.3, 58.7] | 232 | 98.9 | 0.1 |
| D1 | 704 (544) | 21.9 | 24.3 → 30.3 | +6.0 [+4.9, +7.1] | 7.9 → 3.5 | +5.9 [+0.4, +11.1] | 53.5 [51.5, 55.6] | 216 | 51.9 | 39.6 |
| D2 | 444 (443) | 15.6 | 36.1 → 49.2 | +13.1 [+11.5, +14.6] | 6.4 → 2.6 | +6.3 [+2.2, +10.4] | 53.7 [51.7, 55.7] | 271 | 78.8 | 12.3 |

| arm | mean reward first → last | entropy first → last | answer tokens first → last | median grad norm | steps clipped % | train pass % (all steps) | sandbox failures % |
|---|---|---|---|---|---|---|---|
| B | 0.65 → 0.98 | 0.352 → 0.154 | 165 → 165 | 15.2 | 4.5 | 64.0 | 0.01 |
| R0 | 0.43 → 0.71 | 0.352 → 0.138 | 163 → 159 | 11.3 | 0.0 | 64.4 | 0.01 |
| P1 | 0.67 → 0.86 | 0.351 → 0.224 | 166 → 170 | 9.6 | 0.0 | 57.6 | 0.01 |
| P2 | 0.67 → 1.01 | 0.346 → 0.153 | 169 → 161 | 12.3 | 0.0 | 63.0 | 0.00 |
| D1 | 0.18 → 0.32 | 0.425 → 0.203 | 192 → 176 | 13.1 | 0.6 | 26.9 | 0.11 |
| D2 | 0.28 → 0.72 | 0.403 → 0.149 | 189 → 167 | 14.4 | 3.8 | 43.2 | 0.01 |

First and last visit compare the same training problems the first and the last time each was drawn (16 answers each time); instruction counts are compared on problems with enough passing answers at both visits. The first visit already happens during training, so this understates the change from the base model. Second table: means over the first and last 10 steps. Rewards of arms with different `s_max_cap` are on different scales. Arms that share a pool and a seed draw the same problems in the same order, so their step-1 pass rates should be close.

### Held-out EffiBench (176 test problems), reference `base`

| arm | answers | pass@1 % | solved@64 | d_pass vs base | common | instr_saved % vs base | faster_prob % vs base | faster / slower | beat_canon % |
|---|---|---|---|---|---|---|---|---|---|
| base | 64 | 22.8 | 120/176 | – | – | – | – | – / – | 41.5 |
| B | 64 | 35.7 | 126/176 | +12.8 [+10.6, +15.0] | 100 | +7.6 [+2.1, +12.9] | 57.1 [54.3, 60.0] | 54 / 14 | 48.4 |
| R0 | 64 | 36.0 | 125/176 | +13.2 [+11.0, +15.3] | 101 | +7.0 [+1.5, +12.1] | 56.1 [53.1, 59.0] | 51 / 19 | 45.8 |
| P1 | 64 | 30.3 | 127/176 | +7.5 [+6.0, +9.0] | 103 | +3.8 [-0.6, +8.0] | 52.7 [50.4, 55.1] | 46 / 20 | 45.8 |
| P2 | 64 | 35.0 | 124/176 | +12.2 [+10.1, +14.2] | 102 | +6.7 [+1.4, +11.4] | 56.1 [52.9, 59.2] | 55 / 13 | 47.3 |
| D1 | 64 | 33.9 | 124/176 | +11.1 [+9.2, +13.0] | 103 | +6.9 [+2.3, +11.7] | 55.8 [53.0, 58.6] | 54 / 13 | 48.7 |
| D2 | 64 | 35.9 | 125/176 | +13.1 [+10.8, +15.3] | 101 | +7.5 [+1.7, +13.1] | 56.3 [53.4, 59.4] | 52 / 14 | 48.8 |

### EvalPerf, reference `base`

| arm | pass@1 % | DPS | DPS_norm | profiled | common | d_DPS vs base | d_DPS_norm vs base | wins / losses |
|---|---|---|---|---|---|---|---|---|
| base | 59.4 | 77.6 | 76.9 | 106/118 | – | – | – | – / – |
| B | 63.5 | 79.1 | 77.8 | 103/118 | 102 | +1.4 [-0.5, +3.7] | +1.0 [+0.0, +2.0] | 45 / 37 |
| R0 | 63.6 | 77.9 | 76.8 | 103/118 | 102 | +0.3 [-1.8, +2.6] | -0.0 [-1.1, +1.1] | 42 / 42 |
| P1 | 61.7 | 76.6 | 76.3 | 104/118 | 103 | -0.8 [-2.9, +1.1] | -0.5 [-1.7, +0.6] | 40 / 40 |
| P2 | 63.0 | 79.0 | 77.7 | 105/118 | 104 | +1.1 [-0.8, +3.2] | +0.6 [-0.2, +1.5] | 44 / 41 |
| D1 | 62.9 | 78.3 | 77.4 | 104/118 | 102 | +0.6 [-1.3, +2.4] | +0.1 [-0.9, +1.2] | 43 / 40 |
| D2 | 63.6 | 78.5 | 77.1 | 104/118 | 102 | +0.8 [-1.1, +2.7] | +0.2 [-0.8, +1.2] | 43 / 40 |

### Held-out EffiBench (176 test problems), reference `B`

| arm | answers | pass@1 % | solved@64 | d_pass vs B | common | instr_saved % vs B | faster_prob % vs B | faster / slower | beat_canon % |
|---|---|---|---|---|---|---|---|---|---|
| base | 64 | 22.8 | 120/176 | -12.8 [-15.0, -10.6] | 100 | -8.2 [-14.7, -2.1] | 42.9 [40.0, 45.7] | 14 / 54 | 41.5 |
| B | 64 | 35.7 | 126/176 | – | – | – | – | – / – | 48.4 |
| R0 | 64 | 36.0 | 125/176 | +0.4 [-0.2, +0.9] | 112 | -3.3 [-7.0, -0.9] | 48.3 [47.2, 49.5] | 14 / 28 | 45.8 |
| P1 | 64 | 30.3 | 127/176 | -5.3 [-6.6, -4.1] | 110 | -7.9 [-16.0, -2.2] | 44.4 [42.6, 46.2] | 9 / 41 | 45.8 |
| P2 | 64 | 35.0 | 124/176 | -0.7 [-1.3, -0.1] | 110 | -2.1 [-5.1, +0.0] | 48.4 [47.3, 49.6] | 11 / 28 | 47.3 |
| D1 | 64 | 33.9 | 124/176 | -1.7 [-2.5, -1.0] | 111 | -0.9 [-5.4, +3.3] | 48.1 [46.6, 49.7] | 20 / 24 | 48.7 |
| D2 | 64 | 35.9 | 125/176 | +0.2 [-0.3, +0.8] | 111 | -1.9 [-5.7, +0.5] | 48.5 [47.1, 49.7] | 14 / 22 | 48.8 |

### EvalPerf, reference `B`

| arm | pass@1 % | DPS | DPS_norm | profiled | common | d_DPS vs B | d_DPS_norm vs B | wins / losses |
|---|---|---|---|---|---|---|---|---|
| base | 59.4 | 77.6 | 76.9 | 106/118 | 102 | -1.4 [-3.7, +0.5] | -1.0 [-2.0, -0.0] | 37 / 45 |
| B | 63.5 | 79.1 | 77.8 | 103/118 | – | – | – | – / – |
| R0 | 63.6 | 77.9 | 76.8 | 103/118 | 103 | -1.2 [-3.2, +0.8] | -1.1 [-2.1, +0.0] | 29 / 49 |
| P1 | 61.7 | 76.6 | 76.3 | 104/118 | 101 | -2.3 [-4.6, -0.3] | -1.3 [-2.3, -0.4] | 26 / 46 |
| P2 | 63.0 | 79.0 | 77.7 | 105/118 | 103 | -0.4 [-2.0, +1.2] | -0.4 [-1.1, +0.4] | 33 / 41 |
| D1 | 62.9 | 78.3 | 77.4 | 104/118 | 102 | -1.0 [-3.1, +0.9] | -0.9 [-1.9, +0.1] | 35 / 46 |
| D2 | 63.6 | 78.5 | 77.1 | 104/118 | 103 | -0.7 [-2.7, +1.1] | -0.8 [-1.7, +0.0] | 32 / 40 |

### Held-out pass@1 by stratum

| arm | spread (62) pass@1 % | d_pass vs B | solvable (49) pass@1 % | d_pass vs B | unsolved (65) pass@1 % | d_pass vs B |
|---|---|---|---|---|---|---|
| base | 53.7 | -24.8 [-28.2, -21.6] | 13.2 | -13.8 [-17.6, -10.3] | 0.6 | -0.7 [-1.3, -0.2] |
| B | 78.5 | – | 27.0 | – | 1.3 | – |
| R0 | 79.0 | +0.5 [-0.6, +1.7] | 27.9 | +0.9 [-0.4, +2.1] | 1.1 | -0.2 [-0.4, +0.0] |
| P1 | 68.9 | -9.6 [-11.9, -7.4] | 20.5 | -6.5 [-9.2, -4.1] | 0.9 | -0.4 [-0.9, +0.0] |
| P2 | 76.9 | -1.6 [-2.9, -0.3] | 26.9 | -0.1 [-1.6, +1.4] | 1.0 | -0.3 [-0.7, +0.1] |
| D1 | 75.1 | -3.4 [-4.9, -1.9] | 25.4 | -1.7 [-3.2, -0.2] | 1.2 | -0.1 [-0.7, +0.5] |
| D2 | 78.9 | +0.4 [-0.9, +1.7] | 27.8 | +0.8 [-0.4, +2.0] | 1.0 | -0.3 [-0.7, +0.1] |

Strata come from the base model's 32 answers per problem when the split was made: `spread` = at least 6 pass and they differ in instruction count by 1.25x or more; `solvable` = at least one passes; `unsolved` = none passes.

### Held-out answer status (% of all answers)

| arm | pass | wrong answer | runtime error | timeout / oom | syntax | no Solution class | other |
|---|---|---|---|---|---|---|---|
| base | 22.8 | 42.5 | 23.4 | 1.8 | 7.4 | 2.1 | 0.0 |
| B | 35.7 | 49.1 | 11.4 | 1.8 | 2.0 | 0.0 | 0.0 |
| R0 | 36.0 | 48.4 | 11.3 | 2.0 | 2.3 | 0.0 | 0.0 |
| P1 | 30.3 | 47.4 | 16.3 | 1.9 | 4.0 | 0.2 | 0.0 |
| P2 | 35.0 | 48.4 | 12.1 | 1.9 | 2.6 | 0.1 | 0.0 |
| D1 | 33.9 | 49.1 | 12.5 | 1.9 | 2.6 | 0.0 | 0.0 |
| D2 | 35.9 | 49.0 | 11.2 | 1.9 | 2.0 | 0.0 | 0.0 |

## Notes

- Intervals are 95% bootstrap intervals over test problems or tasks. Each arm was trained once, so they do not include the run-to-run variation of training.
