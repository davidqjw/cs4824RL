#!/bin/bash
#SBATCH --job-name=evalperf_rloo
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=2:00:00
#SBATCH --output=eval/log/evalperf_rloo_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f eval/script/conda_acti.sh ] || { echo "Submit from the mlProj root: sbatch eval/script/run_evalperf_rloo.sh (cwd: $PWD)"; exit 1; }

module reset
source eval/script/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

EVALPERF="$HOME/.conda/envs/evalperf_env/bin/evalplus.evalperf"
# Usage: sbatch eval/script/run_evalperf_rloo.sh <merged model dir relative to mlProj>
_MODEL=$PWD/$1
[ -f "$_MODEL/model.safetensors" ] || { echo "no merged model at $_MODEL"; exit 1; }
# Model name in the result dir: the job name no longer identifies the model.
RUN_ROOT="eval/result/${SLURM_JOB_NAME}_$(basename $_MODEL)_${SLURM_JOB_ID}"

echo "Node: $(hostname)"
nvcc --version 2>&1 | tail -3
echo "CUDA_HOME=$CUDA_HOME"
cat /proc/sys/kernel/perf_event_paranoid
echo "Start: $(date)"

# 7B dense model (Qwen2ForCausalLM), single GPU is enough -> tp 1
$EVALPERF --model "$_MODEL" --backend vllm --root "$RUN_ROOT"

echo "Done: $(date)"
