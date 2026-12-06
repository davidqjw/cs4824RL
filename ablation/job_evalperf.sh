#!/bin/bash
#SBATCH --job-name=abl_evalperf
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --gres=gpu:1
#SBATCH --mem=64G
#SBATCH --time=02:00:00
# Same node exclusion as training, so every experiment is profiled on the same kind of node.
#SBATCH --exclude=tc-gpu004
#SBATCH --output=ablation_result/log/%x_%j.log

# Stage 3 of 3: EvalPerf (evalplus; 118 tasks, n_samples=100, temperature=1.0) on the
# merged model.
#   sbatch ablation/job_evalperf.sh <exp>      <exp>: B R0 P1 P2 D1 D2, or base
# bash ablation/submit.sh <exp> submits this after the merge.

_BASE_MODEL=Qwen/Qwen2.5-Coder-1.5B-Instruct

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f eval/script/conda_acti.sh ] || { echo "Submit from the mlProj root: sbatch ablation/job_evalperf.sh <exp> (cwd: $PWD)"; exit 1; }

module reset
source eval/script/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

EVALPERF="$HOME/.conda/envs/evalperf_env/bin/evalplus.evalperf"
_EXP=${1:?usage: sbatch ablation/job_evalperf.sh <exp>}
_RUN_DIR=ablation_result/$_EXP
if [ "$_EXP" = base ]; then
    _EVAL_MODEL=$_BASE_MODEL
else
    [ -f "$_RUN_DIR/final_checkpoint.txt" ] || { echo "No $_RUN_DIR/final_checkpoint.txt: training did not finish. Stopping."; exit 1; }
    _EVAL_MODEL=$PWD/$_RUN_DIR/merged/$(cat "$_RUN_DIR/final_checkpoint.txt")
    [ -f "$_EVAL_MODEL/model.safetensors" ] || { echo "no merged model at $_EVAL_MODEL; run ablation/job_post.sh $_EXP first"; exit 1; }
fi
mkdir -p "$_RUN_DIR"

echo "Node: $(hostname)  experiment: $_EXP  model: $_EVAL_MODEL"
nvcc --version 2>&1 | tail -3
echo "CUDA_HOME=$CUDA_HOME"
cat /proc/sys/kernel/perf_event_paranoid
echo "Start: $(date)"

# Results land in $_RUN_DIR/evalperf/*_evalperf_results.brief.json.
$EVALPERF --model "$_EVAL_MODEL" --backend vllm --root "$_RUN_DIR"

echo "Done: $(date)"
