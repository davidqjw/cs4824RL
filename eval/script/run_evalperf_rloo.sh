#!/bin/bash
#SBATCH --job-name=evalperf_rloo
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=2:00:00
#SBATCH --output=log/evalperf_rloo_%j.log

module reset
module load Miniforge3
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

EVALPERF="$HOME/.conda/envs/evalperf_env/bin/evalplus.evalperf"
# Merged model dir: edit this line for each run.
_MODEL=/home/jiaweiq/rl_benchmarking/rlTrain/rloo/training_result/effibench_subset_qwen2.5_1.5b_9098857/merged/checkpoint-417
[ -f "$_MODEL/model.safetensors" ] || { echo "no merged model at $_MODEL"; exit 1; }
# Model name in the result dir: the job name no longer identifies the model.
RUN_ROOT="evalplus_results/${SLURM_JOB_NAME}_$(basename $_MODEL)_${SLURM_JOB_ID}"

echo "Node: $(hostname)"
nvcc --version 2>&1 | tail -3
echo "CUDA_HOME=$CUDA_HOME"
cat /proc/sys/kernel/perf_event_paranoid
echo "Start: $(date)"

# 7B dense model (Qwen2ForCausalLM), single GPU is enough -> tp 1
$EVALPERF --model "$_MODEL" --backend vllm --root "$RUN_ROOT"

echo "Done: $(date)"
