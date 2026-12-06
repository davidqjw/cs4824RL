# 怎么提交这组实验

一共六个训练实验（B、R0、P1、P2、D1、D2），外加一个不训练的基座评测。每个训练实验要依次跑三个作业：训练 → 合并和留出集评测 → EvalPerf。

**直接 `sbatch` 训练脚本时，评测不会自动跑**，要按第 2 步手动提交。想让评测自动接在训练后面，用第 4 步的写法。

实验设计和指标含义见 [README.md](README.md)，这里只讲怎么跑。

## 开始之前

- 所有命令都在仓库根目录（`mlProj`）下执行。
- 用的是已有的 `rloo_env` 和 `evalperf_env`，不需要装新东西。
- 日志目录要先存在，否则 Slurm 写不出日志：

```bash
mkdir -p ablation_result/log
```

## 0. 先做一次冒烟测试（建议）

训练 2 步，再合并和评测，确认整条链能跑通。预计十几分钟，输出在 `ablation_result/_smoke/`，不影响正式结果。

```bash
ABL_SMOKE=1 sbatch ablation/run_P1.sh
# 等它跑完，再提交：
ABL_SMOKE=1 sbatch ablation/job_post.sh P1
```

两个日志的最后都出现 `Job finished`，且第一个是 `rc=0`，就可以开始正式实验。

## 1. 提交训练

一个实验一条命令，六个可以一次全交，Slurm 会自己排队。

```bash
sbatch ablation/run_B.sh
sbatch ablation/run_R0.sh
sbatch ablation/run_P1.sh
sbatch ablation/run_P2.sh
sbatch ablation/run_D1.sh
sbatch ablation/run_D2.sh
```

每个作业 1 张 A100（80GB）、32 核、128G 内存，预计 2.7–3.5 小时，上限 6 小时。

训练成功的标志是出现 `ablation_result/<名称>/final_checkpoint.txt`。没有这个文件，后面两步会直接报错退出。

## 2. 提交评测（每个实验训练完之后）

以 B 为例，其他实验把 `B` 换成对应名称。

```bash
# 训练跑完后：合并 LoRA，并在 176 道留出测试题上评测（约 25 分钟）
sbatch ablation/job_post.sh B

# 上一步跑完后：EvalPerf（约 30 分钟）
sbatch ablation/job_evalperf.sh B
```

顺序不能换：EvalPerf 用的是 `job_post.sh` 合并出来的模型。

六个实验全部的评测命令：

```bash
sbatch ablation/job_post.sh B
sbatch ablation/job_post.sh R0
sbatch ablation/job_post.sh P1
sbatch ablation/job_post.sh P2
sbatch ablation/job_post.sh D1
sbatch ablation/job_post.sh D2

sbatch ablation/job_evalperf.sh B
sbatch ablation/job_evalperf.sh R0
sbatch ablation/job_evalperf.sh P1
sbatch ablation/job_evalperf.sh P2
sbatch ablation/job_evalperf.sh D1
sbatch ablation/job_evalperf.sh D2
```

## 3. 基座评测（不训练，随时可以交）

```bash
sbatch ablation/job_post.sh base
```

约 25 分钟，不依赖任何训练作业，可以和第 1 步一起提交。基座的 EvalPerf 仓库里已有，不用再跑。

## 4. 不想守着：让评测自动接在训练后面

两种写法，任选一种。

一条命令提交一个实验的三个作业，前一个成功后才开始下一个：

```bash
bash ablation/submit.sh B
# 也可以一次交多个：
bash ablation/submit.sh B R0 P1 P2 D1 D2
```

或者自己用 `sbatch` 加依赖，效果相同：

```bash
jid=$(sbatch --parsable ablation/run_B.sh)
jid=$(sbatch --parsable --dependency=afterok:${jid%%;*} --kill-on-invalid-dep=yes ablation/job_post.sh B)
sbatch --dependency=afterok:${jid%%;*} --kill-on-invalid-dep=yes ablation/job_evalperf.sh B
```

`--kill-on-invalid-dep=yes` 的作用是：前一个作业失败时，自动取消后面等着它的作业。

## 怎么看进度和结果

```bash
squeue -u $USER
```

日志都在 `ablation_result/log/`，文件名是 `<作业名>_<作业号>.log`：

| 作业 | 日志文件名 | 跑完的标志 |
|---|---|---|
| 训练 | `abl_B_train_<作业号>.log` | `ablation_result/B/final_checkpoint.txt` |
| 合并 + 留出集评测 | `abl_post_<作业号>.log`（用 `submit.sh` 提交时是 `abl_B_post_...`） | `ablation_result/B/heldout/measurements.jsonl.gz` |
| EvalPerf | `abl_evalperf_<作业号>.log`（用 `submit.sh` 提交时是 `abl_B_evalperf_...`） | `ablation_result/B/evalperf/*_evalperf_results.brief.json` |

全部跑完后可以看一眼汇总，没跑完的实验会被跳过：

```bash
python ablation/summarize.py
```

汇总开头会列出每个实验还缺哪一步。

## 某个作业失败了

- **训练失败**：不支持续跑。把 `ablation_result/<名称>/` 移走或删掉，再重新 `sbatch ablation/run_<名称>.sh`。目录里留着旧的 checkpoint 或日志时，脚本会拒绝启动。
- **评测失败**：不用重新训练，直接重新提交失败的那一步。

## 跑完后把结果传回来

```bash
git add ablation_result
git commit -m "ablation results"
git push
```

模型权重和合并后的模型已经在 `.gitignore` 里排除，不会被提交。原始日志（`*.jsonl`）也不提交，脚本结束时会自动生成一份 `.jsonl.gz`，提交的是这份。
