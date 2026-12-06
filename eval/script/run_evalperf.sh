#!/bin/bash
#SBATCH --job-name=evalperf_qwen2.5-coder-1.5b
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=03:00:00
#SBATCH --output=eval/log/evalperf_qwen2.5_1.5b_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f eval/script/conda_acti.sh ] || { echo "Submit from the mlProj root: sbatch eval/script/run_evalperf.sh (cwd: $PWD)"; exit 1; }

module reset
source eval/script/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

EVALPERF="$HOME/.conda/envs/evalperf_env/bin/evalplus.evalperf"
MODEL="Qwen/Qwen2.5-Coder-1.5B-Instruct"
RUN_ROOT="eval/result/${SLURM_JOB_NAME}_${SLURM_JOB_ID}"

echo "Node: $(hostname)"
nvcc --version 2>&1 | tail -3
echo "CUDA_HOME=$CUDA_HOME"
cat /proc/sys/kernel/perf_event_paranoid
echo "Start: $(date)"

$EVALPERF --model "$MODEL" --backend vllm --root "$RUN_ROOT"

echo "Done: $(date)"
