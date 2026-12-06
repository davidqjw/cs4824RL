#!/bin/bash
#SBATCH --job-name=merge_experts
#SBATCH --account=benchmarking
#SBATCH --partition=normal_q
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=80G
#SBATCH --time=02:00:00
#SBATCH --output=deepseek/merge/log/merge_experts_%j.log

cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f deepseek/merge/merge_experts.py ] || { echo "Submit from the mlProj root (cwd: $PWD)"; exit 1; }

module reset
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

# Usage: sbatch deepseek/merge/run_merge_experts.sh <run dir name under deepseek/run> <checkpoint-N | final>
_RUN_DIR=deepseek/run/$1
_CKPT=$2

echo "Node: $(hostname)  Merging $_RUN_DIR/ckpt/$_CKPT  Start: $(LC_TIME=C date)"
$HOME/.conda/envs/rloo_env/bin/python -u deepseek/merge/merge_experts.py \
    --ckpt "$_RUN_DIR/ckpt/$_CKPT" --out_dir "$_RUN_DIR/merged/$_CKPT"
echo "Done: $(LC_TIME=C date)"
