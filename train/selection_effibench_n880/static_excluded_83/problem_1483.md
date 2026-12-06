# 1483 — Kth Ancestor of a Tree Node

- 分类：自定义类入口未支持（5）
- 标准解类/方法：`{"TreeAncestor": ["__init__", "getKthAncestor"]}`
- 检查结论：当前 Solution/solution/self 接口不适配该题的自定义类；构造参数、状态初始化和测试内容仍需核对，不能据此认定只改类名即可修复。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "prompt",
  "reason": "EffiBench problem 1483: Expected exactly one Solution class in EffiBench canonical_solution"
}
```

## markdown_description（原始字段）

````markdown

You are given a tree with `n` nodes numbered from `0` to `n - 1` in the form of a parent array `parent` where `parent[i]` is the parent of `ith` node. The root of the tree is node `0`. Find the `kth` ancestor of a given node.


The `kth` ancestor of a tree node is the `kth` node in the path from that node to the root node.


Implement the `TreeAncestor` class:


* `TreeAncestor(int n, int[] parent)` Initializes the object with the number of nodes in the tree and the parent array.
* `int getKthAncestor(int node, int k)` return the `kth` ancestor of the given node `node`. If there is no such ancestor, return `-1`.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1483.Kth%20Ancestor%20of%20a%20Tree%20Node/images/1528_ex1.png)

```

**Input**
["TreeAncestor", "getKthAncestor", "getKthAncestor", "getKthAncestor"]
[[7, [-1, 0, 0, 1, 1, 2, 2]], [3, 1], [5, 2], [6, 3]]
**Output**
[null, 1, 0, -1]

**Explanation**
TreeAncestor treeAncestor = new TreeAncestor(7, [-1, 0, 0, 1, 1, 2, 2]);
treeAncestor.getKthAncestor(3, 1); // returns 1 which is the parent of 3
treeAncestor.getKthAncestor(5, 2); // returns 0 which is the grandparent of 5
treeAncestor.getKthAncestor(6, 3); // returns -1 because there is no such ancestor
```

 


**Constraints:**


* `1 <= k <= n <= 5 * 104`
* `parent.length == n`
* `parent[0] == -1`
* `0 <= parent[i] < n` for all `0 < i < n`
* `0 <= node < n`
* There will be at most `5 * 104` queries.



````

## description（原始字段）

```html


<p>You are given a tree with <code>n</code> nodes numbered from <code>0</code> to <code>n - 1</code> in the form of a parent array <code>parent</code> where <code>parent[i]</code> is the parent of <code>i<sup>th</sup></code> node. The root of the tree is node <code>0</code>. Find the <code>k<sup>th</sup></code> ancestor of a given node.</p>

<p>The <code>k<sup>th</sup></code> ancestor of a tree node is the <code>k<sup>th</sup></code> node in the path from that node to the root node.</p>

<p>Implement the <code>TreeAncestor</code> class:</p>

<ul>
	<li><code>TreeAncestor(int n, int[] parent)</code> Initializes the object with the number of nodes in the tree and the parent array.</li>
	<li><code>int getKthAncestor(int node, int k)</code> return the <code>k<sup>th</sup></code> ancestor of the given node <code>node</code>. If there is no such ancestor, return <code>-1</code>.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1483.Kth%20Ancestor%20of%20a%20Tree%20Node/images/1528_ex1.png" style="width: 396px; height: 262px;" />
<pre>
<strong>Input</strong>
[&quot;TreeAncestor&quot;, &quot;getKthAncestor&quot;, &quot;getKthAncestor&quot;, &quot;getKthAncestor&quot;]
[[7, [-1, 0, 0, 1, 1, 2, 2]], [3, 1], [5, 2], [6, 3]]
<strong>Output</strong>
[null, 1, 0, -1]

<strong>Explanation</strong>
TreeAncestor treeAncestor = new TreeAncestor(7, [-1, 0, 0, 1, 1, 2, 2]);
treeAncestor.getKthAncestor(3, 1); // returns 1 which is the parent of 3
treeAncestor.getKthAncestor(5, 2); // returns 0 which is the grandparent of 5
treeAncestor.getKthAncestor(6, 3); // returns -1 because there is no such ancestor</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= k &lt;= n &lt;= 5 * 10<sup>4</sup></code></li>
	<li><code>parent.length == n</code></li>
	<li><code>parent[0] == -1</code></li>
	<li><code>0 &lt;= parent[i] &lt; n</code> for all <code>0 &lt; i &lt; n</code></li>
	<li><code>0 &lt;= node &lt; n</code></li>
	<li>There will be at most <code>5 * 10<sup>4</sup></code> queries.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class TreeAncestor:
    def __init__(self, n: int, parent: List[int]):
        self.p = [[-1] * 18 for _ in range(n)]
        for i, fa in enumerate(parent):
            self.p[i][0] = fa
        for i in range(n):
            for j in range(1, 18):
                if self.p[i][j - 1] == -1:
                    continue
                self.p[i][j] = self.p[self.p[i][j - 1]][j - 1]

    def getKthAncestor(self, node: int, k: int) -> int:
        for i in range(17, -1, -1):
            if k >> i & 1:
                node = self.p[node][i]
                if node == -1:
                    break
        return node


# Your TreeAncestor object will be instantiated and called as such:
# obj = TreeAncestor(n, parent)
# param_1 = obj.getKthAncestor(node,k)

```

## test_case（原始字段）

```python
assert solution.getKthAncestor(5, 4) == -1
assert solution.getKthAncestor(5, 5) == -1
assert solution.getKthAncestor(0, 9) == -1
assert solution.getKthAncestor(7, 9) == -1
assert solution.getKthAncestor(5, 9) == -1
assert solution.getKthAncestor(9, 4) == -1
assert solution.getKthAncestor(5, 6) == -1
assert solution.getKthAncestor(1, 3) == -1
assert solution.getKthAncestor(6, 8) == -1
assert solution.getKthAncestor(9, 2) == 1
assert solution.getKthAncestor(8, 5) == -1
assert solution.getKthAncestor(0, 7) == -1
assert solution.getKthAncestor(2, 10) == -1
assert solution.getKthAncestor(9, 2) == 1
assert solution.getKthAncestor(3, 9) == -1
assert solution.getKthAncestor(1, 10) == -1
assert solution.getKthAncestor(1, 9) == -1
assert solution.getKthAncestor(4, 5) == -1
assert solution.getKthAncestor(3, 2) == -1
assert solution.getKthAncestor(1, 4) == -1
assert solution.getKthAncestor(0, 6) == -1
assert solution.getKthAncestor(9, 6) == -1
assert solution.getKthAncestor(2, 2) == -1
assert solution.getKthAncestor(3, 4) == -1
assert solution.getKthAncestor(6, 1) == 4
assert solution.getKthAncestor(1, 3) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(8, 5) == -1
assert solution.getKthAncestor(3, 7) == -1
assert solution.getKthAncestor(4, 8) == -1
assert solution.getKthAncestor(3, 6) == -1
assert solution.getKthAncestor(5, 9) == -1
assert solution.getKthAncestor(2, 7) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(2, 3) == -1
assert solution.getKthAncestor(2, 9) == -1
assert solution.getKthAncestor(1, 5) == -1
assert solution.getKthAncestor(4, 6) == -1
assert solution.getKthAncestor(9, 5) == -1
assert solution.getKthAncestor(8, 8) == -1
assert solution.getKthAncestor(9, 4) == 0
assert solution.getKthAncestor(1, 2) == -1
assert solution.getKthAncestor(0, 8) == -1
assert solution.getKthAncestor(8, 10) == -1
assert solution.getKthAncestor(8, 9) == -1
assert solution.getKthAncestor(9, 4) == 0
assert solution.getKthAncestor(8, 7) == -1
assert solution.getKthAncestor(3, 1) == 1
assert solution.getKthAncestor(7, 2) == 0
assert solution.getKthAncestor(0, 10) == -1
assert solution.getKthAncestor(2, 8) == -1
assert solution.getKthAncestor(1, 7) == -1
assert solution.getKthAncestor(9, 6) == -1
assert solution.getKthAncestor(5, 10) == -1
assert solution.getKthAncestor(9, 2) == 2
assert solution.getKthAncestor(7, 3) == 0
assert solution.getKthAncestor(8, 8) == -1
assert solution.getKthAncestor(1, 3) == -1
assert solution.getKthAncestor(6, 10) == -1
assert solution.getKthAncestor(6, 3) == -1
assert solution.getKthAncestor(8, 8) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(7, 9) == -1
assert solution.getKthAncestor(2, 4) == -1
assert solution.getKthAncestor(9, 4) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(1, 3) == -1
assert solution.getKthAncestor(7, 7) == -1
assert solution.getKthAncestor(2, 4) == -1
assert solution.getKthAncestor(2, 2) == -1
assert solution.getKthAncestor(1, 5) == -1
assert solution.getKthAncestor(9, 8) == -1
assert solution.getKthAncestor(3, 9) == -1
assert solution.getKthAncestor(5, 7) == -1
assert solution.getKthAncestor(4, 2) == -1
assert solution.getKthAncestor(7, 4) == 0
assert solution.getKthAncestor(1, 8) == -1
assert solution.getKthAncestor(2, 4) == -1
assert solution.getKthAncestor(6, 10) == -1
assert solution.getKthAncestor(8, 10) == -1
assert solution.getKthAncestor(7, 4) == -1
assert solution.getKthAncestor(3, 1) == 2
assert solution.getKthAncestor(8, 9) == -1
assert solution.getKthAncestor(6, 7) == -1
assert solution.getKthAncestor(4, 1) == 0
assert solution.getKthAncestor(1, 8) == -1
assert solution.getKthAncestor(6, 6) == -1
assert solution.getKthAncestor(7, 8) == -1
assert solution.getKthAncestor(4, 6) == -1
assert solution.getKthAncestor(0, 7) == -1
assert solution.getKthAncestor(4, 3) == -1
assert solution.getKthAncestor(5, 1) == 4
assert solution.getKthAncestor(0, 4) == -1
assert solution.getKthAncestor(1, 6) == -1
assert solution.getKthAncestor(9, 10) == -1
assert solution.getKthAncestor(0, 6) == -1
assert solution.getKthAncestor(2, 6) == -1
assert solution.getKthAncestor(0, 4) == -1
assert solution.getKthAncestor(5, 3) == -1
```

## test_case_generator（原始字段）

```python

import random

class TreeAncestorGenerator:
    def __init__(self, n):
        self.n = n
        self.parent = [-1]  # Initialize the parent array with -1 as the root node
        self.generate_parent_array()  # Generate the parent array

    def generate_parent_array(self):
        for i in range(1, self.n):
            parent = random.randint(0, i - 1)  # Generate a random parent for the current node
            self.parent.append(parent)

    def generate_test_case(self):
        # Generate a random node and k values
        node = random.randint(0, self.n - 1)
        k = random.randint(1, self.n)

        return node, k

    def generate_expected_result(self, node, k):
        ancestor = node
        for i in range(k):
            if ancestor == -1:
                break
            ancestor = self.parent[ancestor]
        return ancestor

    def generate_test_case_and_expected_result(self):
        node, k = self.generate_test_case()
        expected_result = self.generate_expected_result(node, k)
        return node, k, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for _ in range(num_tests):
        generator = TreeAncestorGenerator(10)
        node, k, expected_result = generator.generate_test_case_and_expected_result()
        test_case_generator_results.append(f"assert solution.getKthAncestor({node}, {k}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
