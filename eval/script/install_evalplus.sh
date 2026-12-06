#!/bin/bash
#SBATCH --job-name=install_evalplus
#SBATCH --account=benchmarking
#SBATCH --partition=normal_q
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=1-04:00:00
#SBATCH --output=eval/log/install_evalplus_%j.log

# Run from the mlProj root; Slurm starts the job in the submit directory.
cd "${SLURM_SUBMIT_DIR:-$PWD}" || exit 1
[ -f eval/script/install_evalplus.sh ] || { echo "Submit from the mlProj root: sbatch eval/script/install_evalplus.sh (cwd: $PWD)"; exit 1; }

module reset
module load Miniforge3
export PYTHONNOUSERSITE=1

# Use the env's pip/python by absolute path — no activation, can't fall back to system
PIP="$HOME/.conda/envs/evalperf_env/bin/pip"
PY="$HOME/.conda/envs/evalperf_env/bin/python"

echo "Node: $(hostname)"
echo "Using pip: $PIP"

# Verify the env pip actually exists before doing anything
if [[ ! -x "$PIP" ]]; then
    echo "ERROR: $PIP not found — wrong env path?"
    exit 1
fi
echo "Start: $(date)"

$PIP install --upgrade "evalplus[perf,vllm] @ git+https://github.com/evalplus/evalplus" \
  --timeout 300 --retries 10

echo "Finished: $(date)"
$PY -c "import evalplus; print('evalplus OK')"
$PY -c "import cirron; print('cirron OK')"
$PY -c "import vllm; print('vllm OK')"