#!/bin/bash
#SBATCH --job-name=rloo_p6sp_bonus_k16_0.5b
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=03:00:00
# HW Power Brake active on tc-gpu004 in previous runs; same exclusion as neo.
#SBATCH --exclude=tc-gpu004
#SBATCH --output=train/log/rloo_effibench_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f train/src/train_rloo_neo.py ] || { echo "Submit from the mlProj root: sbatch train/src/run_rloo_effibench_pass6spread_bonus0.08_k16_lr5e-6_0.5b.sh (cwd: $PWD)"; exit 1; }

module reset || exit 1
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"
"$_PYTHON" -c 'import os, sys; print("Conda:", os.environ.get("CONDA_DEFAULT_ENV"), "Python:", sys.executable); assert os.environ.get("CONDA_DEFAULT_ENV") == "rloo_env"'

# Submit: sbatch train/src/run_rloo_effibench_pass6spread_bonus0.08_k16_lr5e-6_0.5b.sh
# Resume: _RESUME_DIR=train/run/<run dir> sbatch train/src/run_rloo_effibench_pass6spread_bonus0.08_k16_lr5e-6_0.5b.sh
# Extend a finished run: _EPOCHS=8 _RESUME_DIR=train/run/<run dir> sbatch train/src/run_rloo_effibench_pass6spread_bonus0.08_k16_lr5e-6_0.5b.sh
# Keep ckpt/training_data.json; the trainer checks the pool and prompt on resume.
# As with neo, truncate reward.jsonl and completions.jsonl to the resumed
# checkpoint step before submission. New per-job logs/snapshots get a suffix.
_MODEL=Qwen/Qwen2.5-Coder-0.5B-Instruct
# Short tag for the run dir: Qwen/Qwen2.5-Coder-0.5B-Instruct -> qwen2.5_0.5b.
_MODEL_TAG=$(echo "${_MODEL##*/}" | tr 'A-Z' 'a-z' | sed -e 's/-coder//' -e 's/-instruct$//' -e 's/-/_/g')
# Subset: >= 6 of 32 base answers pass and ln(max/min instr) >= ln(1.25) (94 problems).
_SUBSET=train/subset/result/${_MODEL_TAG}/pass6_k32_spread0.223_n94/subset_pass.json
# 0.5B, K=16, lr=5e-6; 4 epochs by default (override with _EPOCHS), save every epoch.
_EPOCHS=${_EPOCHS:-4}
_STEPS=$((_EPOCHS * 11))
_SAVE=11
_K=16
_PER_DEVICE=8
_GRAD_ACCUM=16
_LR=5e-6
_VLLM_MEM=0.2
_GRAD_CKPT=1
# Keep 4 of the 32 CPUs for the trainer, vLLM and tokenizer.
_REWARD_WORKERS=28
# Bonus added to a passing sample whose CPU instructions are below the canonical solution's.
_BONUS=0.08
_T_ORI=train/reference/effibench_canonical_instr_n880.json
# 8 x 16 = 128 completions/step = 8 problems/step at K=16.
# RepeatSampler drops the partial batch: 94 // 8 = 11 steps/epoch (6 random problems skipped per epoch); _STEPS = 11 * _EPOCHS (44 for 4 epochs).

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
    _RUN_DIR="train/run/effibench_pass6spread_n${_N_TRAIN}_ep${_EPOCHS}_bonus${_BONUS}_k${_K}_lr${_LR}_${_MODEL_TAG}_${SLURM_JOB_ID}_${_DATE}"
    _SUFFIX=
fi
mkdir -p "$_RUN_DIR"
# Rename the Slurm log (open fd keeps writing): <model>_<data size>_<date>_<jobid>.
_LOG="train/log/rloo_effibench_pass6spread_bonus${_BONUS}_${_MODEL_TAG}_n${_N_TRAIN}_${_DATE}_$SLURM_JOB_ID.log"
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
   train/src/pilot/pilot_sample.py train/src/grad_probe.py train/src/run_rloo_effibench_pass6spread_bonus0.08_k16_lr5e-6_0.5b.sh "$_T_ORI" "$_SNAP/"
cp "$_SUBSET" "$_SNAP/subset_pass.json"
md5sum "$_SNAP/"*.py "$_SNAP/"*.sh "$_SNAP/"*.json > "$_SNAP/MD5SUMS"
{
    echo "snapshot taken: $(LC_TIME=C date)"
    echo "node: $(hostname)"
    echo "slurm job: $SLURM_JOB_ID"
    echo "resume: ${_RESUME_DIR:-no}"
    echo "base model: $_MODEL (dense)"
    echo "dataset: DONG19/EffiBench, split=train; HF_HOME=$HF_HOME"
    echo "problem set: --problem_ids $_SUBSET (n=$_N_TRAIN)"
    echo "pool, exclusions and prompt hash: $_RUN_DIR/ckpt/training_data.json"
    echo "efficiency metric: CPU instructions (cirron/perf_event_open)"
    echo "reward: F(C,G) + reference_bonus * 1[i_gen < i_ori], reference_bonus=$_BONUS"
    echo "t_ori file: $_T_ORI  md5 $(md5sum "$_T_ORI" | cut -d" " -f1)"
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
    --dataset effibench --reference_bonus "$_BONUS" --t_ori "$_T_ORI" \
    --problem_ids "$_SUBSET" \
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
