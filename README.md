# Correctness Drives Efficiency: A Controlled Study of Reinforcement Learning for Efficient Code Generation

## Method

RLOO fine-tuning with LoRA of Qwen2.5-Coder-1.5B-Instruct on EffiBench. The reward scores both
correctness and code efficiency, where efficiency is measured in CPU instructions.

| Comparison | Question |
|---|---|
| Reward (R0 vs B) | Does the efficiency term help, or does correctness training alone make code faster? |
| Data (D1, D2 vs B) | At a fixed sampling budget, does problem selection help? |
| LoRA targets (P1, P2 vs B) | Does the gain come from attention or MLP? |

## Data split

| Stratum | Meaning | Problems |
|---|---|---|
| spread | base model often solves it, with large efficiency differences between answers | 312 |
| solvable | base model solves it at least once | 243 |
| unsolved | base model never solves it | 325 |

## Training

| Run | Training pool | Reward | LoRA targets |
|---|---|---|---|
| B (baseline) | spread (250) | correctness + efficiency | attention + MLP |
| R0 | spread (250) | **correctness only** | attention + MLP |
| P1 | spread (250) | correctness + efficiency | **attention only** |
| P2 | spread (250) | correctness + efficiency | **MLP only** |
| D1 | **full pool (704)** | correctness + efficiency | attention + MLP |
| D2 | **spread + solvable (444)** | correctness + efficiency | attention + MLP |
