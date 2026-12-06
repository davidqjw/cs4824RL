# base：基座结果的来源

基座 Qwen2.5-Coder-1.5B-Instruct 不训练。这里的结果是从仓库里已有的数据拷过来的。

| 文件 | 来源 | 说明 |
|---|---|---|
| `heldout_selection_k32/measurements.jsonl.gz` | `train/subset/result/qwen2.5_1.5b/pass1_n555/measurements.jsonl.gz` | 只保留 176 道测试题，每题 32 个答案（seed 3，2026-11-28 在集群上测量） |
| `evalperf/*_evalperf_results.brief.json` | `eval/result/evalperf_qwen2.5-coder-1.5b_8985036/evalperf/` | 2026-11-25 的 EvalPerf 结果 |

`heldout_selection_k32` 里的答案就是 `ablation/make_split.py` 划分三层时用的那一批。所以基座在"做不对的"层按定义是 0%，在"效率差异"层偏高。总体 pass@1 不受影响；按层的数字不能和训练后的模型比。

在集群上执行 `sbatch ablation/job_post.sh base`（约 25 分钟，不训练）会生成 `heldout/`：每题 64 个答案，seed 1234，和训练实验的评测方式完全相同，和划分无关。汇总脚本优先用 `heldout/`，没有才退回 `heldout_selection_k32/`。
