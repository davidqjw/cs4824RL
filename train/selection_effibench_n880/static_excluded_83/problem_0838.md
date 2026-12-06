# 838 — Push Dominoes

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["pushDominoes"]}`
- 检查结论：原始 test_case 在第 2 行、第 45 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.pushDominoes(['.', 'R']) == .R

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax (effibench_tests.py, line 2)"
}
```

## markdown_description（原始字段）

````markdown

There are `n` dominoes in a line, and we place each domino vertically upright. In the beginning, we simultaneously push some of the dominoes either to the left or to the right.


After each second, each domino that is falling to the left pushes the adjacent domino on the left. Similarly, the dominoes falling to the right push their adjacent dominoes standing on the right.


When a vertical domino has dominoes falling on it from both sides, it stays still due to the balance of the forces.


For the purposes of this question, we will consider that a falling domino expends no additional force to a falling or already fallen domino.


You are given a string `dominoes` representing the initial state where:


* `dominoes[i] = 'L'`, if the `ith` domino has been pushed to the left,
* `dominoes[i] = 'R'`, if the `ith` domino has been pushed to the right, and
* `dominoes[i] = '.'`, if the `ith` domino has not been pushed.


Return *a string representing the final state*.


 


**Example 1:**



```

**Input:** dominoes = "RR.L"
**Output:** "RR.L"
**Explanation:** The first domino expends no additional force on the second domino.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0838.Push%20Dominoes/images/domino.png)

```

**Input:** dominoes = ".L.R...LR..L.."
**Output:** "LL.RR.LLRRLL.."

```

 


**Constraints:**


* `n == dominoes.length`
* `1 <= n <= 105`
* `dominoes[i]` is either `'L'`, `'R'`, or `'.'`.



````

## description（原始字段）

```html


<p>There are <code>n</code> dominoes in a line, and we place each domino vertically upright. In the beginning, we simultaneously push some of the dominoes either to the left or to the right.</p>

<p>After each second, each domino that is falling to the left pushes the adjacent domino on the left. Similarly, the dominoes falling to the right push their adjacent dominoes standing on the right.</p>

<p>When a vertical domino has dominoes falling on it from both sides, it stays still due to the balance of the forces.</p>

<p>For the purposes of this question, we will consider that a falling domino expends no additional force to a falling or already fallen domino.</p>

<p>You are given a string <code>dominoes</code> representing the initial state where:</p>

<ul>
	<li><code>dominoes[i] = &#39;L&#39;</code>, if the <code>i<sup>th</sup></code> domino has been pushed to the left,</li>
	<li><code>dominoes[i] = &#39;R&#39;</code>, if the <code>i<sup>th</sup></code> domino has been pushed to the right, and</li>
	<li><code>dominoes[i] = &#39;.&#39;</code>, if the <code>i<sup>th</sup></code> domino has not been pushed.</li>
</ul>

<p>Return <em>a string representing the final state</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> dominoes = &quot;RR.L&quot;
<strong>Output:</strong> &quot;RR.L&quot;
<strong>Explanation:</strong> The first domino expends no additional force on the second domino.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0838.Push%20Dominoes/images/domino.png" style="height: 196px; width: 512px;" />
<pre>
<strong>Input:</strong> dominoes = &quot;.L.R...LR..L..&quot;
<strong>Output:</strong> &quot;LL.RR.LLRRLL..&quot;
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == dominoes.length</code></li>
	<li><code>1 &lt;= n &lt;= 10<sup>5</sup></code></li>
	<li><code>dominoes[i]</code> is either <code>&#39;L&#39;</code>, <code>&#39;R&#39;</code>, or <code>&#39;.&#39;</code>.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        n = len(dominoes)
        q = deque()
        time = [-1] * n
        force = defaultdict(list)
        for i, f in enumerate(dominoes):
            if f != '.':
                q.append(i)
                time[i] = 0
                force[i].append(f)
        ans = ['.'] * n
        while q:
            i = q.popleft()
            if len(force[i]) == 1:
                ans[i] = f = force[i][0]
                j = i - 1 if f == 'L' else i + 1
                if 0 <= j < n:
                    t = time[i]
                    if time[j] == -1:
                        q.append(j)
                        time[j] = t + 1
                        force[j].append(f)
                    elif time[j] == t + 1:
                        force[j].append(f)
        return ''.join(ans)

```

## test_case（原始字段）

```python
assert solution.pushDominoes(['L', 'R', '.']) == LRR
assert solution.pushDominoes(['.', 'R']) == .R
assert solution.pushDominoes(['.', '.']) == ..
assert solution.pushDominoes(['R', 'R', '.']) == RRR
assert solution.pushDominoes(['R', 'L']) == RL
assert solution.pushDominoes(['L', 'L', '.', 'L', '.', 'R', 'L', 'R', 'R']) == LLLL.RLRR
assert solution.pushDominoes(['.', 'L']) == LL
assert solution.pushDominoes(['.', '.']) == ..
assert solution.pushDominoes(['.', 'R', 'L', '.', 'R', 'R', 'R', 'L', 'L']) == .RL.RRRLL
assert solution.pushDominoes(['.', 'L', 'L', 'L', 'R', 'R', 'R', 'R']) == LLLLRRRR
assert solution.pushDominoes(['.', 'R', 'R']) == .RR
assert solution.pushDominoes(['L', 'L', 'R', 'R']) == LLRR
assert solution.pushDominoes(['R', '.', 'L', '.']) == R.L.
assert solution.pushDominoes(['.']) == .
assert solution.pushDominoes(['L', 'L', 'L', 'R', 'R', '.', 'L', 'R', 'R']) == LLLRR.LRR
assert solution.pushDominoes(['L']) == L
assert solution.pushDominoes(['.', 'R', 'R', 'R']) == .RRR
assert solution.pushDominoes(['R', 'L', '.', 'L']) == RLLL
assert solution.pushDominoes(['R', 'L', 'L', 'L', 'R']) == RLLLR
assert solution.pushDominoes(['L', 'L', 'R', 'L', '.', 'L', 'L']) == LLRLLLL
assert solution.pushDominoes(['.', 'L', 'R', 'R', 'L', 'L', 'R']) == LLRRLLR
assert solution.pushDominoes(['.', 'L']) == LL
assert solution.pushDominoes(['.', 'L', '.']) == LL.
assert solution.pushDominoes(['R', 'R']) == RR
assert solution.pushDominoes(['L', '.', 'R', 'R', 'R', '.', '.']) == L.RRRRR
assert solution.pushDominoes(['L', 'R']) == LR
assert solution.pushDominoes(['L', 'R', '.', '.', 'L', '.', '.', 'L']) == LRRLLLLL
assert solution.pushDominoes(['R', '.', '.', 'R', '.', 'R', 'L', '.']) == RRRRRRL.
assert solution.pushDominoes(['R', 'R', '.', 'L', '.', '.', 'R', 'L']) == RR.L..RL
assert solution.pushDominoes(['L', 'L', 'L', '.']) == LLL.
assert solution.pushDominoes(['L', 'R', 'L', '.', 'L', 'L']) == LRLLLL
assert solution.pushDominoes(['L', 'R', 'R', 'L']) == LRRL
assert solution.pushDominoes(['R', '.', 'R']) == RRR
assert solution.pushDominoes(['.', '.', 'L', '.', 'R']) == LLL.R
assert solution.pushDominoes(['R', 'L', 'L', 'L', 'R']) == RLLLR
assert solution.pushDominoes(['.', 'L', '.', '.', 'R', 'L']) == LL..RL
assert solution.pushDominoes(['.', '.', 'R']) == ..R
assert solution.pushDominoes(['.', 'L', 'L', 'L', 'R', 'L']) == LLLLRL
assert solution.pushDominoes(['L', 'L', '.', 'L', '.', 'R', '.']) == LLLL.RR
assert solution.pushDominoes(['.', 'R', '.', '.']) == .RRR
assert solution.pushDominoes(['R', 'R', 'L', '.']) == RRL.
assert solution.pushDominoes(['.', 'R', 'L', 'R', 'L', 'R', 'R', 'R']) == .RLRLRRR
assert solution.pushDominoes(['R', 'L', '.', 'L', 'R', 'R', 'R', 'R']) == RLLLRRRR
assert solution.pushDominoes(['R', '.', '.', 'R', 'L', '.']) == RRRRL.
assert solution.pushDominoes(['R', 'L', '.', 'R']) == RL.R
assert solution.pushDominoes(['L', '.', 'L']) == LLL
assert solution.pushDominoes(['.', 'L', 'R', 'R', 'R', '.']) == LLRRRR
assert solution.pushDominoes(['.', 'L', '.', 'R', '.']) == LL.RR
assert solution.pushDominoes(['.', 'R', 'R', 'L', 'R', 'R']) == .RRLRR
assert solution.pushDominoes(['R', 'L', 'L', 'R', '.', '.']) == RLLRRR
assert solution.pushDominoes(['R']) == R
assert solution.pushDominoes(['R', '.', 'L', 'R']) == R.LR
assert solution.pushDominoes(['.', 'R', 'L', '.']) == .RL.
assert solution.pushDominoes(['L']) == L
assert solution.pushDominoes(['L', 'L', 'L', 'R', 'L']) == LLLRL
assert solution.pushDominoes(['L', 'L', 'R', '.', '.', 'R']) == LLRRRR
assert solution.pushDominoes(['R']) == R
assert solution.pushDominoes(['R', 'R', 'R', '.', 'L', 'L']) == RRR.LL
assert solution.pushDominoes(['L', 'R', '.', 'R', 'R', 'L', 'L', '.']) == LRRRRLL.
assert solution.pushDominoes(['.']) == .
assert solution.pushDominoes(['.', '.', 'L', '.', 'R', '.', 'L', 'L', '.', 'L']) == LLL.R.LLLL
assert solution.pushDominoes(['L', 'R', '.']) == LRR
assert solution.pushDominoes(['.', 'L', 'L', 'R', 'R', '.', '.']) == LLLRRRR
assert solution.pushDominoes(['R', 'L', 'L', '.', '.', 'L', 'R', 'R', 'R']) == RLLLLLRRR
assert solution.pushDominoes(['.', 'R', 'R', 'R', '.', 'L', 'R', 'R']) == .RRR.LRR
assert solution.pushDominoes(['.', 'L', '.']) == LL.
assert solution.pushDominoes(['.', '.']) == ..
assert solution.pushDominoes(['.', 'R', 'R', '.', 'L', '.', '.', 'L']) == .RR.LLLL
assert solution.pushDominoes(['L', 'L', 'R', 'L', 'L', '.', 'R']) == LLRLL.R
assert solution.pushDominoes(['L']) == L
assert solution.pushDominoes(['R', 'R', '.']) == RRR
assert solution.pushDominoes(['R', 'R', '.', '.']) == RRRR
assert solution.pushDominoes(['.', 'L', 'L', 'L']) == LLLL
assert solution.pushDominoes(['R', 'L', 'R', '.', 'L', '.', 'R', 'R']) == RLR.L.RR
assert solution.pushDominoes(['R', 'L', 'L']) == RLL
assert solution.pushDominoes(['.']) == .
assert solution.pushDominoes(['R']) == R
assert solution.pushDominoes(['L', 'R', '.', 'L']) == LR.L
assert solution.pushDominoes(['L', 'L', 'R', 'L', 'L', 'R', 'L', '.', 'L']) == LLRLLRLLL
assert solution.pushDominoes(['.', '.', 'R', '.', 'L', 'R', 'L', '.', 'R']) == ..R.LRL.R
assert solution.pushDominoes(['R', 'R', 'R', 'R', '.', 'L']) == RRRR.L
assert solution.pushDominoes(['R', '.', 'L', 'L', '.', 'R', 'L', '.']) == R.LL.RL.
assert solution.pushDominoes(['L', 'L']) == LL
assert solution.pushDominoes(['.', '.', 'R', '.']) == ..RR
assert solution.pushDominoes(['L']) == L
assert solution.pushDominoes(['.', 'R', 'R', '.', '.', 'L', 'R', 'L']) == .RRRLLRL
assert solution.pushDominoes(['R', 'R']) == RR
assert solution.pushDominoes(['R', '.', 'R', 'R', 'R', 'L', 'L', 'L', '.', '.']) == RRRRRLLL..
assert solution.pushDominoes(['L', 'R', 'L', 'R', 'R', 'L', 'L', 'L', 'R', 'L']) == LRLRRLLLRL
assert solution.pushDominoes(['.']) == .
assert solution.pushDominoes(['R', 'R', '.', 'L', 'R', 'L', 'R']) == RR.LRLR
assert solution.pushDominoes(['R', '.', 'L', 'R', 'R', 'R', 'L', '.']) == R.LRRRL.
assert solution.pushDominoes(['.', 'R']) == .R
assert solution.pushDominoes(['.', '.', 'R', 'R', 'L']) == ..RRL
assert solution.pushDominoes(['.', 'R', 'R', 'L', 'R']) == .RRLR
assert solution.pushDominoes(['R', 'L', '.', '.', '.', 'L', '.', '.', 'R', 'L']) == RLLLLL..RL
assert solution.pushDominoes(['L']) == L
assert solution.pushDominoes(['L', '.', '.', 'L', 'L']) == LLLLL
assert solution.pushDominoes(['.', '.', '.', 'L', '.', 'R']) == LLLL.R
assert solution.pushDominoes(['.', '.']) == ..
```

## test_case_generator（原始字段）

```python

import random
from collections import deque, defaultdict

# Task description
class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        n = len(dominoes)
        q = deque()
        time = [-1] * n
        force = defaultdict(list)
        for i, f in enumerate(dominoes):
            if f != '.':
                q.append(i)
                time[i] = 0
                force[i].append(f)
        ans = ['.'] * n
        while q:
            i = q.popleft()
            if len(force[i]) == 1:
                ans[i] = f = force[i][0]
                j = i - 1 if f == 'L' else i + 1
                if 0 <= j < n:
                    t = time[i]
                    if time[j] == -1:
                        q.append(j)
                        time[j] = t + 1
                        force[j].append(f)
                    elif time[j] == t + 1:
                        force[j].append(f)
        return ''.join(ans)


# Test case generator
def generate_test_case():
    solution = Solution()

    # Generate random input string
    dominoes = random.choices(['.', 'L', 'R'], k=random.randint(1, 10))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.pushDominoes(dominoes)

    return dominoes, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        dominoes, expected_result = generate_test_case()
        solution = Solution()
        assert solution.pushDominoes(dominoes) == expected_result
        print(f"assert solution.pushDominoes({dominoes}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.pushDominoes({dominoes}) == {expected_result}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
