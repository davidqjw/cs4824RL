#!/bin/bash
#SBATCH --job-name=select_subset
#SBATCH --account=benchmarking
#SBATCH --partition=a100_normal_q
#SBATCH --qos=tc_a100_normal_short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gres=gpu:1
#SBATCH --mem=128G
#SBATCH --time=06:00:00
#SBATCH --exclude=tc-gpu004
#SBATCH --output=train/subset/log/select_subset_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f train/subset/select_subset.py ] || { echo "Submit from the mlProj root: sbatch train/subset/run_select_subset.sh (cwd: $PWD)"; exit 1; }

module reset || exit 1
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
unset RLOO_LEGACY_PROMPT
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"

_MODEL=${1:?usage: sbatch train/subset/run_select_subset.sh <hf model id> [k=32] [min_pass=1] [max_pass=k]}
_K=${2:-32}
_MIN_PASS=${3:-1}
_MAX_PASS=${4:-$_K}
# Same tag as training: Qwen/Qwen2.5-Coder-0.5B-Instruct -> qwen2.5_0.5b.
_MODEL_TAG=$(echo "${_MODEL##*/}" | tr 'A-Z' 'a-z' | sed -e 's/-coder//' -e 's/-instruct$//' -e 's/-/_/g')
# Each run gets its own folder named by the rule, e.g. pass0-6_k16; _n<selected> is appended at the end.
if [ "$_MAX_PASS" -ge "$_K" ]; then _RULE=pass${_MIN_PASS}; else _RULE=pass${_MIN_PASS}-${_MAX_PASS}; fi
_OUT=train/subset/result/$_MODEL_TAG/${_RULE}_k${_K}
_ARGS=(--model "$_MODEL" --out_dir "$_OUT" --k "$_K" --seed 3
       --temperature 1.0 --max_tokens 1024
       --min_pass "$_MIN_PASS" --max_pass "$_MAX_PASS")

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)  model: $_MODEL  out: $_OUT"
# Generation and measurement run in separate processes so vLLM exits first.
"$_PYTHON" -B -u train/subset/select_subset.py --stage generate "${_ARGS[@]}" --max_model_len 4096
"$_PYTHON" -B -u train/subset/select_subset.py --stage measure "${_ARGS[@]}" --workers 28
"$_PYTHON" -B -u train/subset/select_subset.py --stage select "${_ARGS[@]}"
_N=$("$_PYTHON" -c 'import json, sys; print(json.load(open(sys.argv[1]))["n_selected"])' "$_OUT/subset_pass.json")
if [ -e "${_OUT}_n${_N}" ]; then
    echo "${_OUT}_n${_N} exists; results left in $_OUT"
else
    mv "$_OUT" "${_OUT}_n${_N}"
    echo "Results in ${_OUT}_n${_N}"
fi
echo "Job finished at $(LC_TIME=C date)"
