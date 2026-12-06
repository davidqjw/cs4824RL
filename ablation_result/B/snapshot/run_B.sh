#!/bin/bash
#SBATCH --job-name=abl_B_train
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=06:00:00
# HW Power Brake active on tc-gpu004 in previous runs; same exclusion as train/src.
#SBATCH --exclude=tc-gpu004
#SBATCH --output=ablation_result/log/%x_%j.log

# B (baseline): efficiency-spread pool, correctness + efficiency reward, LoRA on attention + MLP.
# Train, merge and evaluate, from the mlProj root:  bash ablation/submit.sh B
# Training only:                                    sbatch ablation/run_B.sh

_EXP=B
_MODEL=Qwen/Qwen2.5-Coder-1.5B-Instruct

# Training pool (250 problems: >= 6 of 32 base answers pass and max/min instructions >= 1.25).
# The 176 held-out test problems are in no training pool.
_SUBSET=ablation/split/qwen2.5_1.5b/train_spread.json
_TEST_IDS=ablation/split/qwen2.5_1.5b/test.json

# Reward: fail 0, no `class Solution` -0.5, syntax error -1.5; a passing answer scores
# 1 + its min-max rank in -ln(CPU instructions) within the group, capped at _S_MAX_CAP.
# 2.0 = correctness + efficiency; 1.0 = correctness only.
_S_MAX_CAP=2.0
_BONUS=0

# LoRA (r=32, alpha=64): all = attention + MLP, attn = q/k/v/o_proj, mlp = gate/up/down_proj.
_LORA_TARGETS=all

# 8 x 16 = 128 completions/step = 8 problems/step at K=16.
# 156 steps = 19,968 completions, the same budget for every experiment.
_K=16
_PER_DEVICE=8
_GRAD_ACCUM=16
_STEPS=156
_SAVE=78
_LR=5e-6
_MAX_GRAD_NORM=20
_SEED=3
_VLLM_MEM=0.2
_GRAD_CKPT=1
# Keep 4 of the 32 CPUs for the trainer, vLLM and tokenizer.
_REWARD_WORKERS=28

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f ablation/train_body.sh ] || { echo "Submit from the mlProj root: sbatch ablation/run_B.sh (cwd: $PWD)"; exit 1; }
source ablation/train_body.sh
