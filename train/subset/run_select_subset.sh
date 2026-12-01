#!/bin/bash
#SBATCH --job-name=select_subset
#SBATCH --account=benchmarking
#SBATCH --chdir=/home/jiaweiq/rl_benchmarking/rlTrain/rloo
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=06:00:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=subset/log/select_subset_%j.log

module reset || exit 1
source "$HOME/rl_benchmarking/rlTrain/rloo/conda_acti.sh" || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
unset RLOO_LEGACY_PROMPT
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"
cd "$HOME/rl_benchmarking/rlTrain/rloo"

_MODEL=${1:?usage: sbatch subset/run_select_subset.sh <hf model id>}
# Same tag as training: Qwen/Qwen2.5-Coder-0.5B-Instruct -> qwen2.5_0.5b.
_MODEL_TAG=$(echo "${_MODEL##*/}" | tr 'A-Z' 'a-z' | sed -e 's/-coder//' -e 's/-instruct$//' -e 's/-/_/g')
_OUT=subset/result/$_MODEL_TAG
_ARGS=(--model "$_MODEL" --out_dir "$_OUT" --k 32 --seed 3
       --temperature 1.0 --max_tokens 1024)

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)  model: $_MODEL  out: $_OUT"
# Generation and measurement run in separate processes so vLLM exits first.
"$_PYTHON" -B -u subset/select_subset.py --stage generate "${_ARGS[@]}" --max_model_len 4096
"$_PYTHON" -B -u subset/select_subset.py --stage measure "${_ARGS[@]}" --workers 28
"$_PYTHON" -B -u subset/select_subset.py --stage select "${_ARGS[@]}"
echo "Job finished at $(LC_TIME=C date)"
