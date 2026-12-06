#!/bin/bash
#SBATCH --job-name=abl_post
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=02:00:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=ablation_result/log/%x_%j.log

# Stage 2 of 3: merge the final LoRA checkpoint, then sample and measure the held-out
# test problems in the training sandbox.
#   sbatch ablation/job_post.sh <exp>      <exp>: B R0 P1 P2 D1 D2, or base (no merge)
# bash ablation/submit.sh <exp> submits this after training.

_BASE_MODEL=Qwen/Qwen2.5-Coder-1.5B-Instruct
_TEST_IDS=ablation/split/qwen2.5_1.5b/test.json
# Answers per held-out problem, and the sampling seed. The seed differs from the
# subset-selection seed (3).
_HELDOUT_K=64
_HELDOUT_SEED=1234
_WORKERS=28

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f ablation/eval_heldout.py ] || { echo "Submit from the mlProj root: sbatch ablation/job_post.sh <exp> (cwd: $PWD)"; exit 1; }

module reset || exit 1
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
unset RLOO_LEGACY_PROMPT
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"

_EXP=${1:?usage: sbatch ablation/job_post.sh <exp>}
_RESULT_ROOT=ablation_result
if [ "${ABL_SMOKE:-0}" = 1 ]; then
    _RESULT_ROOT=ablation_result/_smoke
    _HELDOUT_K=2
fi
_RUN_DIR=$_RESULT_ROOT/$_EXP
mkdir -p "$_RUN_DIR"

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)  experiment: $_EXP  run dir: $_RUN_DIR"

if [ "$_EXP" = base ]; then
    _EVAL_MODEL=$_BASE_MODEL
else
    # Written by train_body.sh when training reached its last step.
    [ -f "$_RUN_DIR/final_checkpoint.txt" ] || { echo "No $_RUN_DIR/final_checkpoint.txt: training did not finish. Stopping."; exit 1; }
    _CKPT=$(cat "$_RUN_DIR/final_checkpoint.txt")
    _ADAPTER_BASE=$("$_PYTHON" -c 'import json, sys; print(json.load(open(sys.argv[1]))["base_model_name_or_path"])' "$_RUN_DIR/ckpt/$_CKPT/adapter_config.json")
    echo "=============== MERGE $_CKPT (base: $_ADAPTER_BASE) ==============="
    "$_PYTHON" -u train/merge/merge_dense.py --model "$_ADAPTER_BASE" \
        --ckpt_dir "$_RUN_DIR/ckpt" --only "$_CKPT" --out_dir "$_RUN_DIR/merged"
    _EVAL_MODEL=$PWD/$_RUN_DIR/merged/$_CKPT
    [ -f "$_EVAL_MODEL/model.safetensors" ] || { echo "no merged model at $_EVAL_MODEL"; exit 1; }
fi

echo "=============== HELD-OUT EVAL: $_EVAL_MODEL ==============="
_ARGS=(--model "$_EVAL_MODEL" --test_ids "$_TEST_IDS" --out_dir "$_RUN_DIR/heldout"
       --k "$_HELDOUT_K" --seed "$_HELDOUT_SEED")
# Generation and measurement run in separate processes so vLLM exits first.
"$_PYTHON" -B -u ablation/eval_heldout.py --stage generate "${_ARGS[@]}"
"$_PYTHON" -B -u ablation/eval_heldout.py --stage measure "${_ARGS[@]}" --workers "$_WORKERS"
# *.jsonl is not committed; the gzip copies are.
gzip -kf "$_RUN_DIR/heldout/completions.jsonl" "$_RUN_DIR/heldout/measurements.jsonl"
echo "Job finished at $(LC_TIME=C date)"
