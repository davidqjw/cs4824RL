# 2397 — Maximum Rows Covered by Columns

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["maximumRows"]}`
- 检查结论：原始 test_case 在第 1 行、第 1 列无法通过 Python 语法解析：invalid syntax. Maybe you meant '==' or ':=' instead of '='?。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
matrix = [[1, 0, 1, 0, 1], [1, 0, 0, 0, 0], [0, 0, 0, 0, 0]], numSelect = 3

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax. Maybe you meant '==' or ':=' instead of '='? (effibench_tests.py, line 1)"
}
```

## markdown_description（原始字段）

````markdown

You are given a **0-indexed** `m x n` binary matrix `matrix` and an integer `numSelect`, which denotes the number of **distinct** columns you must select from `matrix`.


Let us consider `s = {c1, c2, ...., cnumSelect}` as the set of columns selected by you. A row `row` is **covered** by `s` if:


* For each cell `matrix[row][col]` (`0 <= col <= n - 1`) where `matrix[row][col] == 1`, `col` is present in `s` or,
* **No cell** in `row` has a value of `1`.


You need to choose `numSelect` columns such that the number of rows that are covered is **maximized**.


Return *the **maximum** number of rows that can be **covered** by a set of* `numSelect` *columns.*


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2397.Maximum%20Rows%20Covered%20by%20Columns/images/rowscovered.png)

```

**Input:** matrix = [[0,0,0],[1,0,1],[0,1,1],[0,0,1]], numSelect = 2
**Output:** 3
**Explanation:** One possible way to cover 3 rows is shown in the diagram above.
We choose s = {0, 2}.
- Row 0 is covered because it has no occurrences of 1.
- Row 1 is covered because the columns with value 1, i.e. 0 and 2 are present in s.
- Row 2 is not covered because matrix[2][1] == 1 but 1 is not present in s.
- Row 3 is covered because matrix[2][2] == 1 and 2 is present in s.
Thus, we can cover three rows.
Note that s = {1, 2} will also cover 3 rows, but it can be shown that no more than three rows can be covered.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2397.Maximum%20Rows%20Covered%20by%20Columns/images/rowscovered2.png)

```

**Input:** matrix = [[1],[0]], numSelect = 1
**Output:** 2
**Explanation:** Selecting the only column will result in both rows being covered since the entire matrix is selected.
Therefore, we return 2.

```

 


**Constraints:**


* `m == matrix.length`
* `n == matrix[i].length`
* `1 <= m, n <= 12`
* `matrix[i][j]` is either `0` or `1`.
* `1 <= numSelect <= n`



````

## description（原始字段）

```html


<p>You are given a <strong>0-indexed</strong> <code>m x n</code> binary matrix <code>matrix</code> and an integer <code>numSelect</code>, which denotes the number of <strong>distinct</strong> columns you must select from <code>matrix</code>.</p>

<p>Let us consider <code>s = {c<sub>1</sub>, c<sub>2</sub>, ...., c<sub>numSelect</sub>}</code> as the set of columns selected by you. A row <code>row</code> is <strong>covered</strong> by <code>s</code> if:</p>

<ul>
	<li>For each cell <code>matrix[row][col]</code> (<code>0 &lt;= col &lt;= n - 1</code>) where <code>matrix[row][col] == 1</code>, <code>col</code> is present in <code>s</code> or,</li>
	<li><strong>No cell</strong> in <code>row</code> has a value of <code>1</code>.</li>
</ul>

<p>You need to choose <code>numSelect</code> columns such that the number of rows that are covered is <strong>maximized</strong>.</p>

<p>Return <em>the <strong>maximum</strong> number of rows that can be <strong>covered</strong> by a set of </em><code>numSelect</code><em> columns.</em></p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2397.Maximum%20Rows%20Covered%20by%20Columns/images/rowscovered.png" style="width: 240px; height: 400px;" />
<pre>
<strong>Input:</strong> matrix = [[0,0,0],[1,0,1],[0,1,1],[0,0,1]], numSelect = 2
<strong>Output:</strong> 3
<strong>Explanation:</strong> One possible way to cover 3 rows is shown in the diagram above.
We choose s = {0, 2}.
- Row 0 is covered because it has no occurrences of 1.
- Row 1 is covered because the columns with value 1, i.e. 0 and 2 are present in s.
- Row 2 is not covered because matrix[2][1] == 1 but 1 is not present in s.
- Row 3 is covered because matrix[2][2] == 1 and 2 is present in s.
Thus, we can cover three rows.
Note that s = {1, 2} will also cover 3 rows, but it can be shown that no more than three rows can be covered.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2397.Maximum%20Rows%20Covered%20by%20Columns/images/rowscovered2.png" style="height: 250px; width: 84px;" />
<pre>
<strong>Input:</strong> matrix = [[1],[0]], numSelect = 1
<strong>Output:</strong> 2
<strong>Explanation:</strong> Selecting the only column will result in both rows being covered since the entire matrix is selected.
Therefore, we return 2.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>m == matrix.length</code></li>
	<li><code>n == matrix[i].length</code></li>
	<li><code>1 &lt;= m, n &lt;= 12</code></li>
	<li><code>matrix[i][j]</code> is either <code>0</code> or <code>1</code>.</li>
	<li><code>1 &lt;= numSelect&nbsp;&lt;= n</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        rows = []
        for row in matrix:
            mask = reduce(or_, (1 << j for j, x in enumerate(row) if x), 0)
            rows.append(mask)

        ans = 0
        for mask in range(1 << len(matrix[0])):
            if mask.bit_count() != numSelect:
                continue
            t = sum((x & mask) == x for x in rows)
            ans = max(ans, t)
        return ans

```

## test_case（原始字段）

```python
matrix = [[1, 0, 1, 0, 1], [1, 0, 0, 0, 0], [0, 0, 0, 0, 0]], numSelect = 3
matrix = [[1, 1, 0, 0, 1], [0, 1, 0, 1, 0], [1, 1, 0, 1, 1]], numSelect = 1
matrix = [[1, 1, 1, 1]], numSelect = 2
matrix = [[0, 1, 1], [1, 1, 1], [0, 1, 0]], numSelect = 2
matrix = [[1, 1, 0], [1, 1, 0], [0, 1, 1], [1, 1, 1]], numSelect = 2
matrix = [[0, 0], [1, 0], [1, 1], [0, 0]], numSelect = 2
matrix = [[0, 1, 1, 0, 1], [0, 0, 0, 0, 0]], numSelect = 1
matrix = [[0, 1, 1], [1, 1, 0]], numSelect = 2
matrix = [[0, 0, 1], [0, 1, 1]], numSelect = 2
matrix = [[0, 1], [1, 0], [0, 1], [1, 0]], numSelect = 2
matrix = [[1, 0, 0, 0], [0, 1, 1, 1]], numSelect = 4
matrix = [[0, 1, 1, 1, 0], [1, 0, 1, 1, 1]], numSelect = 3
matrix = [[1], [1]], numSelect = 1
matrix = [[0, 1], [1, 0], [1, 0], [1, 1]], numSelect = 2
matrix = [[1, 0, 1], [1, 0, 0]], numSelect = 1
matrix = [[0]], numSelect = 1
matrix = [[0, 1, 0, 1], [1, 0, 1, 1], [0, 0, 0, 1], [1, 1, 1, 0]], numSelect = 3
matrix = [[1, 0], [0, 0], [0, 1], [0, 1]], numSelect = 2
matrix = [[0, 1, 0], [0, 0, 1]], numSelect = 3
matrix = [[0], [1], [1], [0], [0]], numSelect = 1
matrix = [[0, 0, 1, 1], [1, 1, 1, 0]], numSelect = 4
matrix = [[0, 0], [0, 0], [1, 0], [1, 0]], numSelect = 2
matrix = [[1, 0, 0, 1], [0, 1, 0, 0], [1, 1, 0, 1]], numSelect = 3
matrix = [[1, 1, 1], [1, 1, 0], [1, 1, 1], [0, 0, 1], [1, 0, 1]], numSelect = 1
matrix = [[1], [1], [0]], numSelect = 1
matrix = [[1, 1], [1, 1], [1, 1], [0, 1], [0, 0]], numSelect = 1
matrix = [[1, 1, 0, 0, 0]], numSelect = 2
matrix = [[1, 1, 1, 1, 0], [1, 0, 0, 1, 0]], numSelect = 1
matrix = [[0]], numSelect = 1
matrix = [[1, 0, 1, 1], [1, 1, 0, 1], [0, 0, 0, 1], [0, 1, 0, 0], [1, 0, 0, 1]], numSelect = 2
matrix = [[0, 1, 0, 1, 0], [1, 1, 1, 1, 0], [1, 0, 1, 0, 0]], numSelect = 3
matrix = [[1, 1], [0, 0], [1, 0], [0, 1], [1, 0]], numSelect = 1
matrix = [[1, 1, 0], [0, 0, 1], [1, 1, 0], [0, 1, 0]], numSelect = 3
matrix = [[1, 1, 0, 1], [0, 0, 1, 1], [1, 0, 0, 0], [0, 0, 1, 0]], numSelect = 1
matrix = [[0], [0]], numSelect = 1
matrix = [[0], [0], [1]], numSelect = 1
matrix = [[0, 1, 0, 0], [0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 1, 0, 1]], numSelect = 2
matrix = [[0, 0, 1, 0, 1], [1, 0, 0, 1, 0], [1, 1, 0, 0, 1]], numSelect = 2
matrix = [[0, 0, 0, 0, 0], [1, 0, 1, 0, 0], [1, 0, 0, 1, 1], [0, 0, 1, 1, 1], [1, 0, 1, 1, 0]], numSelect = 3
matrix = [[1, 1, 0, 1], [1, 1, 1, 0], [1, 0, 0, 0]], numSelect = 3
matrix = [[1, 1, 1], [1, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 0]], numSelect = 3
matrix = [[1, 0, 1, 0, 0], [0, 0, 1, 0, 1], [1, 1, 1, 0, 0], [1, 1, 0, 0, 1]], numSelect = 1
matrix = [[0, 1, 0, 1]], numSelect = 2
matrix = [[0, 1, 1, 0], [0, 1, 0, 1]], numSelect = 4
matrix = [[1, 1], [0, 0], [0, 1], [0, 0]], numSelect = 1
matrix = [[0, 0], [0, 0], [0, 1]], numSelect = 2
matrix = [[0], [1], [0], [0]], numSelect = 1
matrix = [[0, 1], [0, 1], [1, 1], [0, 0]], numSelect = 1
matrix = [[1], [0], [0]], numSelect = 1
matrix = [[1], [1], [1]], numSelect = 1
matrix = [[0, 0, 0, 1, 0]], numSelect = 4
matrix = [[1, 1, 0, 1, 1], [1, 0, 1, 1, 0], [1, 0, 1, 1, 1], [0, 0, 0, 0, 0], [1, 1, 0, 1, 1]], numSelect = 4
matrix = [[0, 1, 1, 1], [1, 1, 0, 1], [1, 0, 1, 0]], numSelect = 4
matrix = [[0], [1], [0], [1], [0]], numSelect = 1
matrix = [[1, 1, 1, 0]], numSelect = 2
matrix = [[1, 0, 0], [0, 1, 0]], numSelect = 3
matrix = [[1, 0, 0, 0], [0, 1, 0, 1]], numSelect = 3
matrix = [[0, 0], [1, 0], [0, 1], [1, 1]], numSelect = 2
matrix = [[0]], numSelect = 1
matrix = [[1, 1], [0, 1], [1, 0]], numSelect = 2
matrix = [[1, 1, 1], [0, 0, 1], [0, 0, 1], [0, 1, 1]], numSelect = 3
matrix = [[1, 0, 0]], numSelect = 1
matrix = [[1, 0, 0, 1], [0, 1, 1, 0], [0, 0, 0, 0], [1, 0, 1, 1], [0, 1, 1, 0]], numSelect = 4
matrix = [[1, 0, 0, 1], [1, 1, 1, 1]], numSelect = 2
matrix = [[1, 0, 1, 0, 1], [1, 1, 1, 1, 0], [0, 1, 0, 0, 1]], numSelect = 5
matrix = [[0, 0, 1], [0, 1, 0], [1, 1, 0], [1, 0, 0]], numSelect = 3
matrix = [[0, 1, 1, 0, 1], [0, 0, 1, 1, 0], [0, 1, 1, 1, 0], [1, 0, 0, 1, 0]], numSelect = 3
matrix = [[0], [1]], numSelect = 1
matrix = [[0, 0, 0, 1, 1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 0], [1, 1, 1, 0, 0], [1, 1, 0, 0, 0]], numSelect = 5
matrix = [[1, 1, 0, 0, 0], [1, 0, 1, 0, 0], [1, 1, 1, 0, 0], [1, 0, 0, 0, 0]], numSelect = 4
matrix = [[1, 0, 0, 0]], numSelect = 2
matrix = [[1, 0, 1], [1, 0, 1], [1, 0, 1], [1, 1, 1]], numSelect = 3
matrix = [[0, 0, 0]], numSelect = 2
matrix = [[0, 0, 0]], numSelect = 3
matrix = [[0, 0, 0, 0], [1, 1, 0, 1], [0, 0, 1, 1]], numSelect = 4
matrix = [[1]], numSelect = 1
matrix = [[0, 1]], numSelect = 2
matrix = [[1, 0, 1, 0], [1, 0, 1, 1], [0, 0, 1, 0]], numSelect = 4
matrix = [[1, 0, 0, 1]], numSelect = 4
matrix = [[1, 0], [0, 1], [1, 1]], numSelect = 2
matrix = [[1, 1, 1, 0], [0, 1, 0, 1], [1, 0, 1, 1], [1, 0, 1, 1], [0, 0, 1, 1]], numSelect = 4
matrix = [[0, 1], [0, 1], [1, 1]], numSelect = 1
matrix = [[0, 1, 0, 1], [0, 1, 0, 1]], numSelect = 1
matrix = [[1, 1], [0, 1]], numSelect = 2
matrix = [[1, 1], [0, 1], [0, 0], [0, 0]], numSelect = 1
matrix = [[1, 0, 0, 1], [0, 1, 1, 1], [0, 0, 1, 1], [1, 0, 1, 1], [0, 0, 0, 1]], numSelect = 2
matrix = [[0, 0], [1, 1], [0, 1]], numSelect = 2
matrix = [[0], [0], [0]], numSelect = 1
matrix = [[0]], numSelect = 1
matrix = [[0, 1, 0, 1, 1], [0, 1, 0, 1, 1], [0, 0, 1, 0, 0], [0, 1, 0, 1, 1], [0, 0, 0, 1, 0]], numSelect = 1
matrix = [[0, 0, 1, 0, 1], [0, 1, 0, 1, 0], [0, 1, 1, 0, 1], [0, 0, 0, 0, 0], [0, 1, 0, 0, 0]], numSelect = 4
matrix = [[0, 0], [0, 0], [0, 1], [1, 0]], numSelect = 2
matrix = [[0, 1, 1]], numSelect = 1
matrix = [[0, 0, 0], [0, 1, 0], [1, 0, 1], [1, 1, 1], [1, 0, 0]], numSelect = 2
matrix = [[0, 1, 1, 1], [1, 1, 0, 1], [0, 0, 1, 0], [1, 1, 1, 1], [1, 1, 0, 1]], numSelect = 1
matrix = [[1, 1, 0], [0, 0, 0], [1, 1, 1], [0, 0, 0], [0, 1, 0]], numSelect = 3
matrix = [[1, 0, 1], [0, 0, 1], [1, 0, 1]], numSelect = 1
matrix = [[0, 0, 0, 0, 1], [0, 0, 0, 1, 1], [1, 0, 0, 0, 0]], numSelect = 4
matrix = [[0, 0, 1]], numSelect = 1
matrix = [[0], [0]], numSelect = 1
```

## test_case_generator（原始字段）

```python

from typing import List
import random

def generate_test_case() -> Tuple[List[List[int]], int, int]:
    solution = Solution()
    
    # Generate random matrix
    m = random.randint(1, 5)
    n = random.randint(1, 5)
    matrix = [[random.randint(0, 1) for _ in range(n)] for _ in range(m)]
    
    # Generate a random numSelect
    numSelect = random.randint(1, n)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.maximumRows(matrix, numSelect)

    return matrix, numSelect, expected_result

def test_generated_test_cases(num_tests: int) -> List[str]:
    test_case_generator_results = []
    for i in range(num_tests):
        matrix, numSelect, expected_result = generate_test_case()
        solution = Solution()
        assert solution.maximumRows(matrix, numSelect) == expected_result
        test_case = f"matrix = {matrix}, numSelect = {numSelect}"
        test_case_generator_results.append(test_case)
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)
    print(test_case_generator_results)

```
