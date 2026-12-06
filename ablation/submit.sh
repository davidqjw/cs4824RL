#!/bin/bash
# Submit the job chain of one or more experiments from the mlProj root:
#
#   bash ablation/submit.sh B R0 P1 P2 D1 D2
#   ABL_SMOKE=1 bash ablation/submit.sh P1        # 2-step check of the pipeline
#
# Each experiment is three jobs; a stage starts only after the previous one succeeded:
#   ablation/run_<exp>.sh       train
#   ablation/job_post.sh        merge + held-out evaluation
#   ablation/job_evalperf.sh    EvalPerf
# Slurm queues whatever does not fit on the free GPUs, so all six can be submitted at once.
# If a stage fails, Slurm cancels the stages that wait for it.
# "base" (no training) submits only the two evaluation jobs; its results are already
# in ablation_result/base, so it is optional.

set -euo pipefail
[ -f ablation/job_post.sh ] || { echo "Run from the mlProj root: bash ablation/submit.sh <exp> ... (cwd: $PWD)"; exit 1; }
[ $# -ge 1 ] || { echo "usage: bash ablation/submit.sh <exp> [<exp> ...]   (B R0 P1 P2 D1 D2)"; exit 1; }

# Check every name first, so a typo does not leave half of the experiments submitted.
for _exp in "$@"; do
    [ "$_exp" = base ] || [ -f "ablation/run_$_exp.sh" ] || { echo "unknown experiment: $_exp (no ablation/run_$_exp.sh)"; exit 1; }
done
# The Slurm log directory must exist before a job starts.
mkdir -p ablation_result/log

# sbatch --parsable prints "<jobid>" or "<jobid>;<cluster>".
_submit() {
    local out
    out=$(sbatch --parsable "$@")
    echo "${out%%;*}"
}

for _exp in "$@"; do
    _dep=()
    if [ "$_exp" != base ]; then
        _train=$(_submit "ablation/run_$_exp.sh")
        _dep=(--dependency="afterok:$_train" --kill-on-invalid-dep=yes)
        echo "$_exp: train $_train"
    fi
    _post=$(_submit ${_dep[@]+"${_dep[@]}"} --job-name="abl_${_exp}_post" ablation/job_post.sh "$_exp")
    echo "$_exp: merge + held-out eval $_post"
    if [ "${ABL_SMOKE:-0}" = 1 ]; then
        echo "$_exp: smoke run, EvalPerf skipped"
        continue
    fi
    _eval=$(_submit --dependency="afterok:$_post" --kill-on-invalid-dep=yes --job-name="abl_${_exp}_evalperf" ablation/job_evalperf.sh "$_exp")
    echo "$_exp: EvalPerf $_eval"
done
