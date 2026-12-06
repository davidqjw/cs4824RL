# EffiBench 训练流程检查（2026-10-11）

结论：当前流程能执行生成、reward 和 optimizer 更新；但测试语义和 runner 存在已复现问题，不能据此宣称训练目标可靠或模型能力提高。生产代码未修改，未提交新训练任务。

## 真实训练证据

已有作业 7948552 完成 10 个 optimizer step，9 步 grad_norm 非零。320 条 completion，180 条通过当前测试，20 个候选组均为 K=16，其中 17 组奖励存在差异。所有 λ 为 0，参考性能为 null。以上只证明闭环有学习信号，不证明这些奖励都符合题意，更不证明泛化提升。

Slurm 最终为 TIMEOUT：限时 00:10:00，记录耗时 00:10:29。作业尚未达到首次保存的 step 229，ckpt 下只有 training_data.json，没有模型 checkpoint。当前 launcher 不能在 10 分钟内完成计划的 916 步。

详细指标：[observed_training.json](observed_training.json)。原始日志：/home/jiaweiq/rl_benchmarking/rlTrain/rloo/train_rloo/log/rloo_effibench_7948552.log。

## 检查范围与结果

- 现有 sandbox/reward/training 回归测试 34 项、pilot/prompt 回归测试 16 项通过；bash -n 通过。
- 使用当前 Qwen tokenizer 对全部 917 个 chat prompt 编码，最长 1257 tokens；加上 1024 的生成上限仍小于 vLLM 的 4096 长度限制。详见 [prompt_lengths.json](prompt_lengths.json)。
- 对已选 917 题逐题运行原始 canonical_solution + 原始 test_case，使用当前真实 sandbox 和 Cirron，每题超时 60 秒，一次计数，4 个并发进程。
- 880 题通过；37 题未通过：sandbox_error 17、runtime_error 7、wrong_answer 13；本次没有 timeout。
- 37 题失败并不全部意味着 runner 错或数据错，需分别核对；880 题通过也不证明 checker 符合题意，第 368 题即为反例。
- 没有执行原始 test_case_generator，没有重写数据集，没有使用 canonical_solution 的性能计算训练 reward。

逐题结果：[canonical_execution.jsonl](canonical_execution.jsonl)。数据来源、代码 SHA256 和选题记录：[summary.json](summary.json)。

## 已复现的问题与修改位置

### P1：第 344 题会奖励错误程序

题意要求原地反转数组；canonical_solution 修改数组并返回 None。原始测试却把方法返回值与未经反转的输入列表比较。

```python
assert solution.reverseString(['l', 'i', 'c']) == ['l', 'i', 'c']
```

正确标准解第一个 assert 即失败；以下错误实现通过全部 100 个 assert，并获得有效性能测量：

```python
class Solution:
    def reverseString(self, s):
        return s
```

这是原始测试语义错误，当前加载流程未拦截，因此会给错误算法正奖励。应在 reward_neo.py 的 EffiBench 数据准入处排除未修复题；若修复该题测试，需要显式构造输入、调用方法、检查修改后的数组。不要从 None 返回值推断失败。

### P1：多解 / 顺序自由的题被严格等号误判

第 368 题允许多个最优子集、任意输出顺序，原始测试却要求某一个固定列表。将 canonical_solution 的返回值排序，得到同样合法的最优子集，但在第 6 个测试失败。第 301 题也允许任意顺序，测试却比较 list；标准解将 set 转为 list，存在顺序不稳定问题。

这是原始 checker 与题意不一致。sandbox_neo.py 的 _run_effibench_suite 当前按原 assert 直接执行，无法纠正这类语义。应对确认需要的题使用对应结果验证方法，或先剔除未验证题；不能把所有题统一排序，也不能认为只跑通标准解就足够。

### P1：runner 覆盖 Python 内置 pow

sandbox_neo.py:461 起的 _EFFIBENCH_PRELUDE 导入 math/operator 的全部名称，最终 pow 指向 operator.pow，丢失第三个模数参数。

```python
pow(2, 5, 7)  # 普通 Python 返回 4；当前 runner 抛出 TypeError
```

这是本地 runner 缺陷。应改为显式导入或保留内置名称，并添加三参数 pow 回归检查；不要改变合法候选代码的 Python 语义。

### P1：静态筛选不等于可训练性验证

reward_neo.py:199 的 _load_effibench_problems 与 train_rloo_neo.py:267 的 _build_effibench_rows 只检查测试 AST/入口/prompt，没有执行验证或题意校验。剩余 917 题仍包括：

- 100：测试调用 p、q，没有定义；424：字符串未加引号。此类进入 sandbox_error，reward=None，被本机已修改 TRL 忽略，浪费生成与训练预算。
- 698：两个位置参数被包成一个 tuple；1030：四个位置参数被包成一个 tuple。当前会归为 runtime_error、奖励 0，而不是识别测试接口错误。
- 1220：标准解依赖已被当前 NumPy 移除的 np.mat，是标准解与环境不兼容，不能直接断言题目不可训练。

应建立执行及语义审查通过的选题清单，训练加载时应用；保留排除原因。lambda=0 不需要性能参考，但仍需要可信测试。

### P1（完整运行配置）：作业时限只有 10 分钟

run_rloo_effibench.sh:12 为 00:10:00，_STEPS=916，_SAVE=229。已有作业实际超时且未保存模型。用于完整训练需调整合理时限/恢复计划；如更改题池数量，重新核算 epoch 与保存间隔。

## 正常部分与效果判断

当前 EffiBench 原生字段进入独立加载/执行分支，共用训练接口；prompt 从题面及签名构建，未附带标准解函数体。reward 分组和候选对应正确，正确性分层、指令越少奖励越高的方向正确，λ=0 不读取参考性能。当前本机 TRL 对 None 奖励以零 advantage 排除。

GPU 日志证实 optimizer 更新存在。RLOO 的组内 advantage 均值约为零，所以 loss 接近零本身不能判断未学习；看非零梯度与实际更新。全组 reward 相同则可能没有该组的学习信号，第 4 步 grad_norm 为 0 与该步全组奖励为 0 相符。

训练入口没有独立验证集评测；本次也没有 checkpoint。要判断“训练是否提升正确率/效率”，需修复上述问题后，在固定、未参与训练且 checker 可信的评测集上比较基座和 checkpoint，按同一道题比较正确性与性能。

复现结果：[targeted_reproductions.json](targeted_reproductions.json)。

## 本次标准解执行失败题

|题号|状态|通过断言数|错误|
|---|---|---:|---|
|100|sandbox_error|0|NameError("name 'p' is not defined")|
|111|sandbox_error|0|NameError("name 'create_tree' is not defined")|
|129|sandbox_error|0|NameError("name 'decode_tree' is not defined")|
|141|sandbox_error|0|NameError("name 'head' is not defined")|
|235|sandbox_error|0|NameError("name 'root' is not defined")|
|250|runtime_error|0|AttributeError("type object 'TreeNode' has no attribute 'left'")|
|301|wrong_answer|1|AssertionError()|
|344|wrong_answer|0|AssertionError()|
|424|sandbox_error|0|NameError("name 'KOFVYEPQOBG' is not defined")|
|501|wrong_answer|0|AssertionError()|
|553|wrong_answer|0|AssertionError()|
|647|sandbox_error|0|NameError("name 'shvnkowray' is not defined")|
|663|sandbox_error|0|NameError("name 'root' is not defined")|
|687|sandbox_error|0|NameError("name 'root' is not defined")|
|698|runtime_error|0|TypeError("Solution.canPartitionKSubsets() missing 1 required positional argument: 'k'")|
|720|wrong_answer|0|AssertionError()|
|821|sandbox_error|0|NameError("name 'afmscaghryymkrqljohubwfdexloikmxrdonwaxgqupw' is not defined")|
|832|wrong_answer|0|AssertionError()|
|872|sandbox_error|0|NameError("name 'root1' is not defined")|
|904|wrong_answer|0|AssertionError()|
|984|sandbox_error|0|NameError("name 'aababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababababab' is not defined")|
|1030|runtime_error|0|TypeError("Solution.allCellsDistOrder() missing 3 required positional arguments: 'cols', 'rCenter', and 'cCenter'")|
|1034|runtime_error|0|TypeError('list indices must be integers or slices, not list')|
|1053|wrong_answer|0|AssertionError()|
|1058|wrong_answer|0|AssertionError()|
|1156|sandbox_error|0|NameError("name 'aq' is not defined")|
|1220|runtime_error|0|AttributeError('`np.mat` was removed in the NumPy 2.0 release. Use `np.asmatrix` instead.')|
|1305|runtime_error|0|AttributeError("'list' object has no attribute 'left'")|
|1406|sandbox_error|0|NameError("name 'Alice' is not defined")|
|1489|wrong_answer|0|AssertionError()|
|1663|sandbox_error|0|NameError("name 'b' is not defined")|
|1842|runtime_error|0|TypeError("'int' object is not iterable")|
|1985|wrong_answer|0|AssertionError()|
|2375|wrong_answer|4|AssertionError()|
|2663|sandbox_error|0|NameError("name 'de' is not defined")|
|2707|sandbox_error|0|NameError("name 'queptoy' is not defined")|
|2847|wrong_answer|0|AssertionError()|
