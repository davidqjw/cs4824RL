# EffiBench 训练题池筛选：1000 → 880

数据：`DONG19/EffiBench` split=train，共 1000 题。训练用的 880 题就是在这里选出来的。

| 步骤 | 剩余 | 方法 | 结果目录 |
|---|---:|---|---|
| 静态检查 | 917 | 只检查测试的语法、是否为空、入口和调用，不执行代码；排除 83 题 | [static_excluded_83/](static_excluded_83/README.md) |
| 执行标准解 | 880 | 用 sandbox 把 canonical_solution 和原始 test_case 逐题跑一遍（超时 60 s，Cirron 计指令数）；排除 37 题 | [canonical_run_917_pass880/](canonical_run_917_pass880/README.md) |

剔除的 37 题写在 `train/src/reward_neo.py` 的 `_EFFIBENCH_EXCLUDED_PROBLEMS` 里。其中 34 题的标准解没通过测试；另外 344、301、2375 三题是测试语义本身有错。

[broken_test_examples_4/](broken_test_examples_4/) 里是 4 道坏测试题（100、344、424、698）的原始字段，原样导出，没有修改。

## 参考解指令数

`canonical_run_917_pass880/canonical_execution.jsonl` 里每道 `status=ok` 题的 `instr`，就是该题标准解的 CPU 指令数。这份数据已整理成 reward 读取格式：
`train/reference/effibench_canonical_instr_n880.json`（字段 `i_ori`，880 题）。

测量时，import 头放在计数区间外。2026-12-04 用当前 sandbox 抽查 5 题，指令数与此处的差别都小于 0.5%。注意：当前 sandbox 已不再隐式导入 `bisect`、`collections` 等模块，所以直接重跑标准解时，部分题会报 NameError（例如 2601、2251、1086）。

## 来源

原始目录：`rlTrain/rloo/train_rloo/effibench_audit/`（2026-10-11）。原目录仍保留，`rlTrain/rloo/diag_bestofk/bestofk.py` 引用了它。
