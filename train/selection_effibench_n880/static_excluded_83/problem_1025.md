# 1025 — Divisor Game

- 分类：测试为空（14）
- 标准解类/方法：`{"Solution": ["divisorGame"]}`
- 检查结论：原始 test_case 没有可用测试内容。生成器是否可用需要另外验证。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "EffiBench test_case is empty"
}
```

## markdown_description（原始字段）

````markdown

Alice and Bob take turns playing a game, with Alice starting first.


Initially, there is a number `n` on the chalkboard. On each player's turn, that player makes a move consisting of:


* Choosing any `x` with `0 < x < n` and `n % x == 0`.
* Replacing the number `n` on the chalkboard with `n - x`.


Also, if a player cannot make a move, they lose the game.


Return `true` *if and only if Alice wins the game, assuming both players play optimally*.


 


**Example 1:**



```

**Input:** n = 2
**Output:** true
**Explanation:** Alice chooses 1, and Bob has no more moves.

```

**Example 2:**



```

**Input:** n = 3
**Output:** false
**Explanation:** Alice chooses 1, Bob chooses 1, and Alice has no more moves.

```

 


**Constraints:**


* `1 <= n <= 1000`



````

## description（原始字段）

```html


<p>Alice and Bob take turns playing a game, with Alice starting first.</p>

<p>Initially, there is a number <code>n</code> on the chalkboard. On each player&#39;s turn, that player makes a move consisting of:</p>

<ul>
	<li>Choosing any <code>x</code> with <code>0 &lt; x &lt; n</code> and <code>n % x == 0</code>.</li>
	<li>Replacing the number <code>n</code> on the chalkboard with <code>n - x</code>.</li>
</ul>

<p>Also, if a player cannot make a move, they lose the game.</p>

<p>Return <code>true</code> <em>if and only if Alice wins the game, assuming both players play optimally</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 2
<strong>Output:</strong> true
<strong>Explanation:</strong> Alice chooses 1, and Bob has no more moves.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 3
<strong>Output:</strong> false
<strong>Explanation:</strong> Alice chooses 1, Bob chooses 1, and Alice has no more moves.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 1000</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def divisorGame(self, n: int) -> bool:
        return n % 2 == 0

```

## test_case（原始字段）

```python

```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def predictor_function(self, n):
        return n % 2 == 0

class TestCaseGenerator:
    def __init__(self, num_tests):
        self.num_tests = num_tests

    def generate_test_case(self):
        test_case_generator_results = []
        solution = Solution()

        for i in range(self.num_tests):
            # Generate random number
            n = random.randint(1, 1000)

            # Calculate the expected result using the provided Solution class
            expected_result = solution.predictor_function(n)

            inputs = (n,)
            test_case_generator_results.append((inputs, expected_result))

        return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    generator = TestCaseGenerator(num_tests)
    test_case_generator_results = generator.generate_test_case()

    # Print the generated test cases
    for inputs, expected_result in test_case_generator_results:
        params = ", ".join(str(x) for x in inputs)
        print(f"assert solution.predictor_function({params}) == {expected_result}")

```
