#!/bin/bash
#SBATCH --job-name=evalperf_deepseek
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=3:00:00
#SBATCH --output=deepseek/eval/log/evalperf_deepseek_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f eval/script/conda_acti.sh ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source eval/script/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

EVALPERF="$HOME/.conda/envs/evalperf_env/bin/evalplus.evalperf"
# Usage: sbatch deepseek/eval/run_evalperf_deepseek.sh <merged dir | HF model id>
if [ -d "$1" ]; then
    _MODEL=$(realpath "$1")
    _NAME=$(basename "$(dirname "$(dirname "$_MODEL")")")_$(basename "$_MODEL")
else
    _MODEL=$1
    _NAME=$(basename "$_MODEL")
fi
RUN_ROOT="deepseek/eval/result/${SLURM_JOB_NAME}_${_NAME}_${SLURM_JOB_ID}"

echo "Node: $(hostname)  Model: $_MODEL  Start: $(date)"
cat /proc/sys/kernel/perf_event_paranoid
$EVALPERF --model "$_MODEL" --backend vllm --root "$RUN_ROOT"
echo "Done: $(date)"
