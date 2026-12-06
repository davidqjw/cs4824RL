#!/bin/bash
#SBATCH --job-name=merge_dense
#SBATCH --account=benchmarking
#SBATCH --partition=normal_q
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=80G
#SBATCH --time=02:00:00
#SBATCH --output=train/merge/log/merge_dense_%j.log

cd "$SLURM_SUBMIT_DIR"

module reset
source train/src/conda_acti.sh
export PYTHONNOUSERSITE=1
export HF_HOME=$HOME/hf_cache

_TRAIN_JOB=$1
_CKPT=$2

case $_TRAIN_JOB in
    dense_*|qwen3_*|neo_*|effibench_*) _RUN_DIR=train/run/$_TRAIN_JOB ;;
    *) _RUN_DIR=train/run/dense_$_TRAIN_JOB ;;
esac

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)"
_BASE=$(python3 -c "import json;print(json.load(open('$_RUN_DIR/ckpt/$_CKPT/adapter_config.json'))['base_model_name_or_path'])")
echo "Merging $_RUN_DIR/ckpt/$_CKPT (base: $_BASE)"
$HOME/.conda/envs/rloo_env/bin/python -u train/merge/merge_dense.py \
    --model "$_BASE" \
    --ckpt_dir $_RUN_DIR/ckpt \
    --only $_CKPT \
    --out_dir $_RUN_DIR/merged
echo "Job finished at $(LC_TIME=C date)"
