#!/bin/bash
#SBATCH --job-name=rloo_deepseek
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=09:57:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=deepseek/src/log/rloo_deepseek_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f deepseek/src/train_rloo_deepseek.py ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source train/src/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"

_K=16
_PER_DEVICE=4
_GRAD_ACCUM=8
_LR=5e-6
_MAX_GRAD_NORM=150
_ENTROPY_CUTOFF=0.30
_STEPS=440
_SAVE=110
_REWARD_WORKERS=28

# Run dir: <data size>_k<K>_lr<LR>_<model>_<jobid>_<date>.
# Resume: _RESUME_DIR=deepseek/run/<run> sbatch deepseek/src/run_rloo_effibench_deepseek.sh
_DATE=$(date +%Y%m%d)
if [ -n "${_RESUME_DIR:-}" ]; then
    _RUN_DIR=$_RESUME_DIR
    _RESUME_ARGS=(--resume)
    _SUFFIX=_$SLURM_JOB_ID
else
    _RUN_DIR=deepseek/run/effibench_n880_k${_K}_lr${_LR}_deepseek_v2_lite_16b_${SLURM_JOB_ID}_${_DATE}
    _RESUME_ARGS=()
    _SUFFIX=
fi
mkdir -p "$_RUN_DIR"
# Rename the Slurm log (open fd keeps writing): <model>_<data size>_<date>_<jobid>.
_LOG="deepseek/src/log/rloo_deepseek_deepseek_v2_lite_16b_n880_${_DATE}_$SLURM_JOB_ID.log"
mv "deepseek/src/log/rloo_deepseek_$SLURM_JOB_ID.log" "$_LOG"
ln -sfr "$_LOG" "$_RUN_DIR/train$_SUFFIX.log"

_SNAP=$_RUN_DIR/snapshot$_SUFFIX
mkdir -p "$_SNAP"
cp deepseek/src/train_rloo_deepseek.py deepseek/src/run_rloo_effibench_deepseek.sh \
   deepseek/merge/peft_moe_compat.py train/src/reward_neo.py train/src/sandbox_neo.py \
   train/src/pilot/pilot_sample.py "$_SNAP/"
md5sum "$_SNAP"/*.py "$_SNAP"/*.sh > "$_SNAP/MD5SUMS"
"$_PYTHON" -c 'from importlib.metadata import version; print("; ".join(n + "=" + version(n) for n in ("torch", "transformers", "trl", "peft")))' > "$_SNAP/versions.txt"

echo "Node: $(hostname)  Run dir: $_RUN_DIR  Start: $(LC_TIME=C date)"
nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -l 5 > "$_RUN_DIR/gpumem$_SUFFIX.txt" &
_SMI_PID=$!

"$_PYTHON" -u deepseek/src/train_rloo_deepseek.py \
    --k $_K --per_device $_PER_DEVICE --grad_accum $_GRAD_ACCUM \
    --lr $_LR --max_grad_norm $_MAX_GRAD_NORM --entropy_cutoff $_ENTROPY_CUTOFF \
    --max_steps $_STEPS --save_steps $_SAVE --reward_workers $_REWARD_WORKERS \
    --output_dir "$_RUN_DIR/ckpt" --reward_log "$_RUN_DIR/reward.jsonl" \
    --completion_log "$_RUN_DIR/completions.jsonl" "${_RESUME_ARGS[@]}"
_RC=$?

kill $_SMI_PID
echo "peak VRAM MiB: $(sort -n "$_RUN_DIR/gpumem$_SUFFIX.txt" | tail -1)"
echo "Done rc=$_RC: $(LC_TIME=C date)"
exit $_RC
