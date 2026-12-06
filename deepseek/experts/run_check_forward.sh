#!/bin/bash
#SBATCH --job-name=check_experts
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --mem=64G
#SBATCH --time=00:30:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=deepseek/experts/log/check_experts_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f deepseek/experts/check_forward.py ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source train/src/conda_acti.sh || exit 1
module load CUDA/13.0.2
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"

$HOME/.conda/envs/rloo_env/bin/python -u deepseek/experts/check_forward.py \
    --expert_counts deepseek/expert_stats/result/base_effibench_k8_t1.0/expert_counts.json --top_n 52
