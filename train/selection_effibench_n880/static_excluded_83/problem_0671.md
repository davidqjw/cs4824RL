# 671 — Second Minimum Node In a Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["findSecondMinimumValue"]}`
- 检查结论：原始 test_case 在第 1 行、第 40 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4ed0>) == 56

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax (effibench_tests.py, line 1)"
}
```

## markdown_description（原始字段）

````markdown

Given a non-empty special binary tree consisting of nodes with the non-negative value, where each node in this tree has exactly `two` or `zero` sub-node. If the node has two sub-nodes, then this node's value is the smaller value among its two sub-nodes. More formally, the property `root.val = min(root.left.val, root.right.val)` always holds.


Given such a binary tree, you need to output the **second minimum** value in the set made of all the nodes' value in the whole tree.


If no such second minimum value exists, output -1 instead.


 


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0671.Second%20Minimum%20Node%20In%20a%20Binary%20Tree/images/smbt1.jpg)

```

**Input:** root = [2,2,5,null,null,5,7]
**Output:** 5
**Explanation:** The smallest value is 2, the second smallest value is 5.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0671.Second%20Minimum%20Node%20In%20a%20Binary%20Tree/images/smbt2.jpg)

```

**Input:** root = [2,2,2]
**Output:** -1
**Explanation:** The smallest value is 2, but there isn't any second smallest value.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 25]`.
* `1 <= Node.val <= 231 - 1`
* `root.val == min(root.left.val, root.right.val)` for each internal node of the tree.



````

## description（原始字段）

```html


<p>Given a non-empty special binary tree consisting of nodes with the non-negative value, where each node in this tree has exactly <code>two</code> or <code>zero</code> sub-node. If the node has two sub-nodes, then this node&#39;s value is the smaller value among its two sub-nodes. More formally, the property&nbsp;<code>root.val = min(root.left.val, root.right.val)</code>&nbsp;always holds.</p>

<p>Given such a binary tree, you need to output the <b>second minimum</b> value in the set made of all the nodes&#39; value in the whole tree.</p>

<p>If no such second minimum value exists, output -1 instead.</p>

<p>&nbsp;</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0671.Second%20Minimum%20Node%20In%20a%20Binary%20Tree/images/smbt1.jpg" style="width: 431px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [2,2,5,null,null,5,7]
<strong>Output:</strong> 5
<strong>Explanation:</strong> The smallest value is 2, the second smallest value is 5.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0671.Second%20Minimum%20Node%20In%20a%20Binary%20Tree/images/smbt2.jpg" style="width: 321px; height: 182px;" />
<pre>
<strong>Input:</strong> root = [2,2,2]
<strong>Output:</strong> -1
<strong>Explanation:</strong> The smallest value is 2, but there isn&#39;t any second smallest value.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 25]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 2<sup>31</sup> - 1</code></li>
	<li><code>root.val == min(root.left.val, root.right.val)</code>&nbsp;for each internal node of the tree.</li>
</ul>


```

## canonical_solution（原始字段）

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root:
                dfs(root.left)
                dfs(root.right)
                nonlocal ans, v
                if root.val > v:
                    ans = root.val if ans == -1 else min(ans, root.val)

        ans, v = -1, root.val
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4ed0>) == 56
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4fd0>) == 17
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f50>) == 16
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5050>) == 98
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f90>) == 98
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5010>) == 6
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f10>) == 8
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5010>) == 47
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f10>) == 87
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f50>) == 69
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f10>) == 17
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f50>) == 71
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4e10>) == 63
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f50>) == 97
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f90>) == 17
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5010>) == 97
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4f10>) == 69
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4ed0>) == 65
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da4fd0>) == 71
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5110>) == 10
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5190>) == 72
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5210>) == 5
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5290>) == 8
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5310>) == 100
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5390>) == 17
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5410>) == 50
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5490>) == 26
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5510>) == 67
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5590>) == 88
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5610>) == 8
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5690>) == 3
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5710>) == 81
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5790>) == 32
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5810>) == 77
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5890>) == 43
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5910>) == 39
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5990>) == 98
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5a10>) == 48
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5a90>) == 6
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5b10>) == 14
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5b90>) == 89
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5c10>) == 67
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5c90>) == 17
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5d10>) == 54
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5d90>) == 73
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5e10>) == 46
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5e90>) == 72
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5f10>) == 40
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da5f90>) == 70
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6010>) == 15
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6090>) == 89
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6110>) == 89
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6190>) == 88
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6210>) == 100
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6290>) == 93
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6310>) == 21
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6390>) == 45
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6410>) == 38
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6490>) == 55
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6510>) == 7
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6590>) == 74
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6610>) == 90
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6690>) == 89
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6710>) == 53
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6790>) == 47
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6810>) == 69
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6890>) == 53
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6910>) == 42
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6990>) == 10
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6a10>) == 44
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6a90>) == 15
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6b10>) == 39
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6b90>) == 90
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6c10>) == 26
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6c90>) == 12
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d10>) == 37
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d90>) == 79
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6e10>) == 3
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7010>) == 37
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7090>) == 49
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6f90>) == 47
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d10>) == 3
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d90>) == 79
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6e10>) == 31
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7010>) == 65
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7090>) == 8
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6f90>) == 61
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d10>) == 55
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d90>) == 20
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6e10>) == 68
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7010>) == 69
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7090>) == 15
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6f90>) == 19
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d10>) == 5
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d90>) == 56
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6e10>) == 23
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7010>) == 9
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da7090>) == 6
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6f90>) == 55
assert solution.findSecondMinimumValue(<__main__.TreeNode object at 0x7f9286da6d10>) == 81
```

## test_case_generator（原始字段）

```python

import random
from typing import Optional, List

# Define the TreeNode class
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def findSecondMinimumValue(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root:
                dfs(root.left)
                dfs(root.right)
                nonlocal ans, v
                if root.val > v:
                    ans = root.val if ans == -1 else min(ans, root.val)

        ans, v = -1, root.val
        dfs(root)
        return ans

def generate_test_case() -> Tuple[Optional[TreeNode]]:
    solution = Solution()

    # Generate the tree structure
    root = TreeNode(2)  # The root node value is fixed at 2
    root.left = TreeNode(2)  # The left sub-node is also fixed at 2
    root.right = TreeNode(random.randint(2, 101))  # The right sub-node can be any value from 2 to 100

    # Calculate the expected result using the provided Solution class
    expected_result = solution.findSecondMinimumValue(root)

    return root, expected_result

def test_generated_test_cases(num_tests: int) -> List[str]:
    test_case_generator_results = []
    for _ in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.findSecondMinimumValue(root) == expected_result
        print(f"assert solution.findSecondMinimumValue({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.findSecondMinimumValue({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
