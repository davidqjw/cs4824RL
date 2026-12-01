#!/bin/bash
#SBATCH --job-name=merge_dense
#SBATCH --account=benchmarking
#SBATCH --chdir=/home/jiaweiq/rl_benchmarking/rlTrain/rloo
#SBATCH --partition=normal_q
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=80G
#SBATCH --time=02:00:00
#SBATCH --output=log/merge_dense_%j.log

module reset
module load Miniforge3
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

cd $HOME/rl_benchmarking/rlTrain/rloo

_TRAIN_JOB=${1:?usage: sbatch merge/run_merge_dense.sh <train_job_id> <checkpoint-N>}
_CKPT=${2:?usage: sbatch merge/run_merge_dense.sh <train_job_id> <checkpoint-N>}

case $_TRAIN_JOB in
    dense_*|qwen3_*|neo_*|effibench_*) _RUN_DIR=training_result/$_TRAIN_JOB ;;
    *)               _RUN_DIR=training_result/dense_$_TRAIN_JOB ;;
esac
[ -d "$_RUN_DIR" ] || { echo "no such run dir: $_RUN_DIR"; exit 1; }
[ -d "$_RUN_DIR/ckpt/$_CKPT" ] || {
    echo "no such checkpoint: $_RUN_DIR/ckpt/$_CKPT"
    echo "available: $(cd $_RUN_DIR/ckpt && ls -d */ | tr -d / | tr '\n' ' ')"
    exit 1
}

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)"
# The adapter records its own base; do not rely on merge_dense.py's default.
_BASE=$(python3 -c "import json;print(json.load(open('$_RUN_DIR/ckpt/$_CKPT/adapter_config.json'))['base_model_name_or_path'])")
echo "Merging $_RUN_DIR/ckpt/$_CKPT (dense base: $_BASE)"
$HOME/.conda/envs/rloo_env/bin/python -u merge/merge_dense.py \
    --model "$_BASE" \
    --ckpt_dir $_RUN_DIR/ckpt \
    --only $_CKPT \
    --out_dir $_RUN_DIR/merged
echo "Job finished at $(LC_TIME=C date)"
