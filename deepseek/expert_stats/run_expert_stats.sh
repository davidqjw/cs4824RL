#!/bin/bash
#SBATCH --job-name=expert_stats
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=03:00:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=deepseek/expert_stats/log/expert_stats_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f deepseek/expert_stats/expert_stats.py ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source train/src/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"

# Other model: _MODEL=deepseek-ai/DeepSeek-V2-Lite-Chat sbatch deepseek/expert_stats/run_expert_stats.sh
_MODEL=${_MODEL:-deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct}
# Output folder from the model name: DeepSeek-V2-Lite-Chat -> deepseek_v2_lite_chat.
_TAG=$(echo "${_MODEL##*/}" | tr 'A-Z-' 'a-z_')
_K=8
_OUT=deepseek/expert_stats/result/${_TAG}_effibench_k${_K}_t1.0

echo "Node: $(hostname)  Model: $_MODEL  Out: $_OUT  Start: $(LC_TIME=C date)"
"$_PYTHON" -u deepseek/expert_stats/expert_stats.py --stage sample --model "$_MODEL" --out_dir "$_OUT" --k $_K || exit 1
"$_PYTHON" -u deepseek/expert_stats/expert_stats.py --stage report --out_dir "$_OUT"
echo "Done: $(LC_TIME=C date)"
