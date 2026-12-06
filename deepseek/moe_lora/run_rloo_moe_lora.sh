#!/bin/bash
#SBATCH --job-name=rloo_moe_lora
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=22:00:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=deepseek/moe_lora/log/rloo_moe_lora_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f deepseek/moe_lora/train_rloo_moe_lora.py ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source train/src/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"

# Experiments:
#   all experts:        sbatch deepseek/moe_lora/run_rloo_moe_lora.sh
#   top-670 experts:    _TOP_N=670 sbatch deepseek/moe_lora/run_rloo_moe_lora.sh
#   all experts+router: _ROUTER=1 sbatch deepseek/moe_lora/run_rloo_moe_lora.sh
_TOP_N=${_TOP_N:-1664}
_ROUTER=${_ROUTER:-0}
_MERGE_GEN=${_MERGE_GEN:-1}
_COUNTS=deepseek/expert_stats/result/deepseek_v2_lite_chat_effibench_k8_t1.0/expert_counts.json
_K=8
_PER_DEVICE=${_PER_DEVICE:-8}
_GRAD_ACCUM=${_GRAD_ACCUM:-4}
_GRAD_CKPT=${_GRAD_CKPT:-1}
_LR=1e-5
_MAX_GRAD_NORM=150
_ENTROPY_CUTOFF=1.2
# 880 problems x 2 epochs x K=8 / 32 completions per step = 440 steps.
_STEPS=${_STEPS:-440}
_SAVE=${_SAVE:-55}
_REWARD_WORKERS=28

_TAG=top${_TOP_N}
_ROUTER_ARGS=()
if [ "$_ROUTER" = 1 ]; then
    _TAG=${_TAG}_router
    _ROUTER_ARGS=(--router)
fi
_MERGE_ARGS=()
[ "$_MERGE_GEN" = 1 ] && _MERGE_ARGS=(--merge_gen)

# Run dir: <data size>_k<K>_lr<LR>_<tuning>_<model>_<jobid>_<date>.
# Resume: _RESUME_DIR=deepseek/run/<run> (plus the same _TOP_N/_ROUTER) sbatch deepseek/moe_lora/run_rloo_moe_lora.sh
_DATE=$(date +%Y%m%d)
if [ -n "${_RESUME_DIR:-}" ]; then
    _RUN_DIR=$_RESUME_DIR
    _RESUME_ARGS=(--resume)
    _SUFFIX=_$SLURM_JOB_ID
else
    _RUN_DIR=deepseek/run/effibench_n880_k${_K}_lr${_LR}_moelora_${_TAG}_deepseek_v2_lite_chat_16b_${SLURM_JOB_ID}_${_DATE}
    _RESUME_ARGS=()
    _SUFFIX=
fi
mkdir -p "$_RUN_DIR"
_LOG="deepseek/moe_lora/log/rloo_moe_lora_${_TAG}_deepseek_v2_lite_chat_16b_n880_${_DATE}_$SLURM_JOB_ID.log"
mv "deepseek/moe_lora/log/rloo_moe_lora_$SLURM_JOB_ID.log" "$_LOG"
ln -sfr "$_LOG" "$_RUN_DIR/train$_SUFFIX.log"

_SNAP=$_RUN_DIR/snapshot$_SUFFIX
mkdir -p "$_SNAP"
cp deepseek/moe_lora/*.py deepseek/moe_lora/run_rloo_moe_lora.sh deepseek/src/train_rloo_deepseek.py \
   train/src/reward_neo.py train/src/sandbox_neo.py train/src/pilot/pilot_sample.py "$_COUNTS" "$_SNAP/"
md5sum "$_SNAP"/* > "$_SNAP/MD5SUMS"
"$_PYTHON" -c 'from importlib.metadata import version; print("; ".join(n + "=" + version(n) for n in ("torch", "transformers", "trl")))' > "$_SNAP/versions.txt"

echo "Node: $(hostname)  Run dir: $_RUN_DIR  Start: $(LC_TIME=C date)"
nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -l 5 > "$_RUN_DIR/gpumem$_SUFFIX.txt" &
_SMI_PID=$!

"$_PYTHON" -u deepseek/moe_lora/train_rloo_moe_lora.py \
    --top_n $_TOP_N --expert_counts $_COUNTS "${_ROUTER_ARGS[@]}" "${_MERGE_ARGS[@]}" \
    --k $_K --per_device $_PER_DEVICE --grad_accum $_GRAD_ACCUM --grad_ckpt $_GRAD_CKPT \
    --lr $_LR --max_grad_norm $_MAX_GRAD_NORM --entropy_cutoff $_ENTROPY_CUTOFF \
    --max_steps $_STEPS --save_steps $_SAVE --reward_workers $_REWARD_WORKERS \
    --output_dir "$_RUN_DIR/ckpt" --reward_log "$_RUN_DIR/reward.jsonl" \
    --completion_log "$_RUN_DIR/completions.jsonl" --routing_log "$_RUN_DIR/routing.jsonl" "${_RESUME_ARGS[@]}"
_RC=$?

kill $_SMI_PID
echo "peak VRAM MiB: $(sort -n "$_RUN_DIR/gpumem$_SUFFIX.txt" | tail -1)"
echo "Done rc=$_RC: $(LC_TIME=C date)"
exit $_RC
