#!/bin/bash
#SBATCH --job-name=rloo_subset_1.5b
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=09:57:00
# HW Power Brake active on tc-gpu004 in previous runs; same exclusion as neo.
#SBATCH --exclude=tc-gpu004
#SBATCH --output=train/log/rloo_effibench_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f train/src/train_rloo_neo.py ] || { echo "Submit from the mlProj root: sbatch train/src/run_rloo_effibench_subset_1.5b.sh (cwd: $PWD)"; exit 1; }

module reset || exit 1
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"
"$_PYTHON" -c 'import os, sys; print("Conda:", os.environ.get("CONDA_DEFAULT_ENV"), "Python:", sys.executable); assert os.environ.get("CONDA_DEFAULT_ENV") == "rloo_env"'

# Submit: sbatch train/src/run_rloo_effibench_subset_1.5b.sh
# Resume: _RESUME_DIR=train/run/<run dir> sbatch train/src/run_rloo_effibench_subset_1.5b.sh
# Keep ckpt/training_data.json; the trainer checks the pool and prompt on resume.
# As with neo, truncate reward.jsonl and completions.jsonl to the resumed
# checkpoint step before submission. New per-job logs/snapshots get a suffix.
_MODEL=Qwen/Qwen2.5-Coder-1.5B-Instruct
# Short tag for the run dir: Qwen/Qwen2.5-Coder-0.5B-Instruct -> qwen2.5_0.5b.
_MODEL_TAG=$(echo "${_MODEL##*/}" | tr 'A-Z' 'a-z' | sed -e 's/-coder//' -e 's/-instruct$//' -e 's/-/_/g')
# Base-model subset: problems with >= 1 of 32 passing answers (train/subset/select_subset.py).
_SUBSET=train/subset/result/${_MODEL_TAG}/subset_pass.json
# Match neo's optimizer and batch geometry; run 2 epochs, save half-epochly.
# Subset run: 2 epochs over the subset, 2 problems/step -> _STEPS = subset size; _SAVE ~ _STEPS/4.
_EPOCHS=1
_STEPS=555
_SAVE=139
_K=64
_PER_DEVICE=8
_GRAD_ACCUM=16
_LR=3e-6
_VLLM_MEM=0.2
# Gradient checkpointing: 1 for 7B (peaks ~79GB); 0 is faster for 0.5B/1.5B.
_GRAD_CKPT=1
# Keep 4 of the 32 CPUs for the trainer, vLLM and tokenizer.
_REWARD_WORKERS=28
# 8 x 16 = 128 completions/update; K=64 gives 2 problems/update.
# 0.5B/1.5B use 8 x 16; 7B used 4 x 32 (8 per micro-batch may OOM on 7B).
# The current eligible pool is 880 problems (37 audited EffiBench problems
# excluded in reward_neo.py): 880 / 2 = 440 updates/epoch, no dropped pair.
# Half an epoch is 220 updates: periodic checkpoints at 220, 440, 660, 880.
# Recalculate _STEPS and _SAVE if the eligible pool or batch geometry changes.
# --max_steps=880 takes precedence over --epochs=2 and matches 2 epochs
# for the current 880-problem eligible pool.

# Run dir: <data size>_k<K>_lr<LR>_<model>_<jobid>_<date>.
_N_TRAIN=$("$_PYTHON" -c 'import json, sys; print(json.load(open(sys.argv[1]))["n_selected"])' "$_SUBSET")
_DATE=$(date +%Y%m%d)
_RESUME_ARGS=()
if [ -n "${_RESUME_DIR:-}" ]; then
    if [ ! -d "$_RESUME_DIR/ckpt" ] || [ ! -f "$_RESUME_DIR/ckpt/training_data.json" ]; then
        echo "_RESUME_DIR=$_RESUME_DIR needs ckpt/ and ckpt/training_data.json. Stopping."
        exit 1
    fi
    _RUN_DIR="$_RESUME_DIR"
    _RESUME_ARGS=(--resume)
    _SUFFIX="_$SLURM_JOB_ID"
else
    _RUN_DIR="train/run/effibench_subset_n${_N_TRAIN}_k${_K}_lr${_LR}_${_MODEL_TAG}_${SLURM_JOB_ID}_${_DATE}"
    _SUFFIX=
fi
mkdir -p "$_RUN_DIR"
# Rename the Slurm log (open fd keeps writing): <model>_<data size>_<date>_<jobid>.
_LOG="train/log/rloo_effibench_${_MODEL_TAG}_n${_N_TRAIN}_${_DATE}_$SLURM_JOB_ID.log"
mv "train/log/rloo_effibench_$SLURM_JOB_ID.log" "$_LOG"
ln -sfr "$_LOG" "$_RUN_DIR/train$_SUFFIX.log"

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)  CUDA_HOME=${CUDA_HOME:-}"
echo "Run dir: $_RUN_DIR  resume: ${_RESUME_DIR:-no}"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
_GPU_MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
if [ "$_GPU_MEM" -lt 70000 ]; then
    echo "GPU has ${_GPU_MEM}MiB; this run needs an 80GB card. Stopping."
    exit 1
fi

_SNAP="$_RUN_DIR/snapshot$_SUFFIX"
mkdir -p "$_SNAP"
cp train/src/train_rloo_neo.py train/src/reward_neo.py train/src/sandbox_neo.py \
   train/src/pilot/pilot_sample.py train/src/grad_probe.py train/src/run_rloo_effibench_subset_1.5b.sh "$_SNAP/"
md5sum "$_SNAP/"*.py "$_SNAP/"*.sh > "$_SNAP/MD5SUMS"
{
    echo "snapshot taken: $(LC_TIME=C date)"
    echo "node: $(hostname)"
    echo "slurm job: $SLURM_JOB_ID"
    echo "resume: ${_RESUME_DIR:-no}"
    echo "base model: $_MODEL (dense)"
    echo "dataset: DONG19/EffiBench, split=train; HF_HOME=$HF_HOME"
    echo "problem set: full eligible pool (no --limit or --problem_ids)"
    echo "pool, exclusions and prompt hash: $_RUN_DIR/ckpt/training_data.json"
    echo "efficiency metric: CPU instructions (cirron/perf_event_open)"
    echo "reward: F(C,G), reference_bonus=0; no performance reference file"
    echo "candidate timeout: 60s fixed for all problems (reward_neo.TIMEOUT_S)"
    echo "geometry: K=$_K, per_device=$_PER_DEVICE, grad_accum=$_GRAD_ACCUM"
    echo "reward_workers=$_REWARD_WORKERS"
    echo "gradient_checkpointing=$_GRAD_CKPT"
    echo "lr: $_LR (constant), beta=0, max_grad_norm=20, seed=3"
    echo "max_steps=$_STEPS (overrides epochs=$_EPOCHS), save_steps=$_SAVE"
    "$_PYTHON" -c 'from importlib.metadata import version; print("; ".join(name + "=" + version(name) for name in ("torch", "transformers", "trl", "peft", "vllm", "cirron")))'
} > "$_SNAP/PROVENANCE.txt" 2>&1
cat "$_SNAP/PROVENANCE.txt"

nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -l 5 > "$_RUN_DIR/gpumem$_SUFFIX.txt" &
_SMI_PID=$!
cleanup() {
    kill "$_SMI_PID" 2>/dev/null || true
    wait "$_SMI_PID" 2>/dev/null || true
}
trap cleanup EXIT

echo "=============== EFFIBENCH TRAINING: $_STEPS steps ==============="
if "$_PYTHON" -u train/src/train_rloo_neo.py --model "$_MODEL" \
    --dataset effibench --reference_bonus 0 --problem_ids "$_SUBSET" \
    --k "$_K" --epochs "$_EPOCHS" --max_steps "$_STEPS" \
    --save_steps "$_SAVE" --lr_scheduler constant --lr "$_LR" --beta 0 \
    --max_grad_norm 20 --per_device "$_PER_DEVICE" --grad_accum "$_GRAD_ACCUM" \
    --seed 3 --vllm_mem "$_VLLM_MEM" --reward_workers "$_REWARD_WORKERS" \
    --grad_ckpt "$_GRAD_CKPT" \
    --output_dir "$_RUN_DIR/ckpt" --reward_log "$_RUN_DIR/reward.jsonl" \
    --completion_log "$_RUN_DIR/completions.jsonl" "${_RESUME_ARGS[@]}"; then
    _RC=0
else
    _RC=$?
fi

cleanup
trap - EXIT
echo "peak VRAM MiB: $(sort -n "$_RUN_DIR/gpumem$_SUFFIX.txt" | tail -1)"
echo "Job finished rc=$_RC at $(LC_TIME=C date)"
exit "$_RC"
