# Shared body of the ablation training jobs. Sourced by ablation/run_<exp>.sh, which
# sets every parameter first; this file only prepares the environment, checks the
# inputs, records provenance and launches the trainer.

module reset || exit 1
source train/src/conda_acti.sh || exit 1
export PYTHONNOUSERSITE=1
export HF_HOME="$HOME/hf_cache"
module load CUDA/13.0.2 || exit 1

set -euo pipefail
# The prompt must be the one the split and the held-out evaluation use.
unset RLOO_LEGACY_PROMPT
_PYTHON="$HOME/.conda/envs/rloo_env/bin/python"
"$_PYTHON" -c 'import os, sys; print("Conda:", os.environ.get("CONDA_DEFAULT_ENV"), "Python:", sys.executable); assert os.environ.get("CONDA_DEFAULT_ENV") == "rloo_env"'

# ABL_SMOKE=1: a 2-step check of the pipeline, written under ablation_result/_smoke.
_RESULT_ROOT=ablation_result
if [ "${ABL_SMOKE:-0}" = 1 ]; then
    _STEPS=2
    _SAVE=2
    _RESULT_ROOT=ablation_result/_smoke
fi
_RUN_DIR=$_RESULT_ROOT/$_EXP

[ -f "$_SUBSET" ] || { echo "Missing $_SUBSET; run: python ablation/make_split.py --model_tag qwen2.5_1.5b"; exit 1; }
[ -f "$_TEST_IDS" ] || { echo "Missing $_TEST_IDS; run: python ablation/make_split.py --model_tag qwen2.5_1.5b"; exit 1; }
# The held-out test problems must never be trained on.
"$_PYTHON" -c 'import json, sys
train, test = (set(json.load(open(p))["problem_ids"]) for p in sys.argv[1:3])
assert not train & test, f"{len(train & test)} test problems are in the training pool"' "$_SUBSET" "$_TEST_IDS"

# No resume here: a rerun must start from an empty run dir, or logs and checkpoints mix.
if compgen -G "$_RUN_DIR/ckpt/checkpoint-*" > /dev/null || [ -s "$_RUN_DIR/reward.jsonl" ]; then
    echo "$_RUN_DIR already holds a run. Move or delete it before resubmitting. Stopping."
    exit 1
fi
mkdir -p "$_RUN_DIR"
# The Slurm log stays in ablation_result/log; link it from the run dir.
if [ -n "${SLURM_JOB_ID:-}" ]; then
    ln -sfr "ablation_result/log/${SLURM_JOB_NAME}_${SLURM_JOB_ID}.log" "$_RUN_DIR/train.log"
fi
_N_TRAIN=$("$_PYTHON" -c 'import json, sys; print(json.load(open(sys.argv[1]))["n_selected"])' "$_SUBSET")

echo "Job started at $(LC_TIME=C date)"
echo "Node: $(hostname)  CUDA_HOME=${CUDA_HOME:-}"
echo "Experiment: $_EXP  run dir: $_RUN_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
_GPU_MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
if [ "$_GPU_MEM" -lt 70000 ]; then
    echo "GPU has ${_GPU_MEM}MiB; this run needs an 80GB card. Stopping."
    exit 1
fi

_SNAP="$_RUN_DIR/snapshot"
mkdir -p "$_SNAP"
cp "ablation/run_$_EXP.sh" ablation/train_body.sh ablation/train_ablation.py \
   train/src/train_rloo_neo.py train/src/reward_neo.py train/src/sandbox_neo.py \
   train/src/pilot/pilot_sample.py train/src/grad_probe.py "$_SNAP/"
cp "$_SUBSET" "$_SNAP/train_ids.json"
cp "$_TEST_IDS" "$_SNAP/test_ids.json"
md5sum "$_SNAP/"*.py "$_SNAP/"*.sh "$_SNAP/"*.json > "$_SNAP/MD5SUMS"
{
    echo "snapshot taken: $(LC_TIME=C date)"
    echo "node: $(hostname)"
    echo "slurm job: ${SLURM_JOB_ID:-none}"
    echo "experiment: $_EXP"
    echo "base model: $_MODEL (dense)"
    echo "dataset: DONG19/EffiBench, split=train; HF_HOME=$HF_HOME"
    echo "training pool: --problem_ids $_SUBSET (n=$_N_TRAIN); held-out test: $_TEST_IDS"
    echo "pool, exclusions and prompt hash: $_RUN_DIR/ckpt/training_data.json"
    echo "efficiency metric: CPU instructions (cirron/perf_event_open)"
    echo "reward: tiered, s_min=1.0, s_max_cap=$_S_MAX_CAP (1.0 = correctness only), reference_bonus=$_BONUS"
    echo "lora targets: $_LORA_TARGETS (r=32, alpha=64)"
    echo "candidate timeout: 60s fixed for all problems (reward_neo.TIMEOUT_S)"
    echo "geometry: K=$_K, per_device=$_PER_DEVICE, grad_accum=$_GRAD_ACCUM"
    echo "reward_workers=$_REWARD_WORKERS"
    echo "gradient_checkpointing=$_GRAD_CKPT"
    echo "lr: $_LR (constant), beta=0, max_grad_norm=$_MAX_GRAD_NORM, seed=$_SEED"
    echo "max_steps=$_STEPS (overrides epochs), save_steps=$_SAVE"
    "$_PYTHON" -c 'from importlib.metadata import version; print("; ".join(name + "=" + version(name) for name in ("torch", "transformers", "trl", "peft", "vllm", "cirron")))'
} > "$_SNAP/PROVENANCE.txt" 2>&1
cat "$_SNAP/PROVENANCE.txt"

nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -l 5 > "$_RUN_DIR/gpumem.txt" &
_SMI_PID=$!
cleanup() {
    kill "$_SMI_PID" 2>/dev/null || true
    wait "$_SMI_PID" 2>/dev/null || true
}
trap cleanup EXIT

echo "=============== ABLATION TRAINING $_EXP: $_STEPS steps ==============="
if "$_PYTHON" -u ablation/train_ablation.py --lora_targets "$_LORA_TARGETS" \
    --model "$_MODEL" --dataset effibench --reference_bonus "$_BONUS" \
    --s_max_cap "$_S_MAX_CAP" --problem_ids "$_SUBSET" \
    --k "$_K" --epochs 1 --max_steps "$_STEPS" \
    --save_steps "$_SAVE" --lr_scheduler constant --lr "$_LR" --beta 0 \
    --max_grad_norm "$_MAX_GRAD_NORM" --per_device "$_PER_DEVICE" --grad_accum "$_GRAD_ACCUM" \
    --seed "$_SEED" --vllm_mem "$_VLLM_MEM" --reward_workers "$_REWARD_WORKERS" \
    --grad_ckpt "$_GRAD_CKPT" \
    --output_dir "$_RUN_DIR/ckpt" --reward_log "$_RUN_DIR/reward.jsonl" \
    --completion_log "$_RUN_DIR/completions.jsonl"; then
    _RC=0
else
    _RC=$?
fi

cleanup
trap - EXIT
# *.jsonl is not committed; the gzip copies are. Kept for a failed run too.
for _f in "$_RUN_DIR/reward.jsonl" "$_RUN_DIR/completions.jsonl"; do
    [ -s "$_f" ] && gzip -kf "$_f" || true
done
# Marks a finished run and tells the merge and evaluation jobs which checkpoint to use.
if [ "$_RC" = 0 ] && [ -f "$_RUN_DIR/ckpt/checkpoint-$_STEPS/adapter_config.json" ]; then
    echo "checkpoint-$_STEPS" > "$_RUN_DIR/final_checkpoint.txt"
fi
echo "peak VRAM MiB: $(sort -n "$_RUN_DIR/gpumem.txt" | tail -1)"
echo "Job finished rc=$_RC at $(LC_TIME=C date)"
exit "$_RC"
