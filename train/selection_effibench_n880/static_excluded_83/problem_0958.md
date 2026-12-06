# 958 — Check Completeness of a Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["isCompleteTree"]}`
- 检查结论：原始 test_case 在第 1 行、第 32 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True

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

Given the `root` of a binary tree, determine if it is a *complete binary tree*.


In a **[complete binary tree](http://en.wikipedia.org/wiki/Binary_tree#Types_of_binary_trees)**, every level, except possibly the last, is completely filled, and all nodes in the last level are as far left as possible. It can have between `1` and `2h` nodes inclusive at the last level `h`.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0958.Check%20Completeness%20of%20a%20Binary%20Tree/images/complete-binary-tree-1.png)

```

**Input:** root = [1,2,3,4,5,6]
**Output:** true
**Explanation:** Every level before the last is full (ie. levels with node-values {1} and {2, 3}), and all nodes in the last level ({4, 5, 6}) are as far left as possible.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0958.Check%20Completeness%20of%20a%20Binary%20Tree/images/complete-binary-tree-2.png)

```

**Input:** root = [1,2,3,4,5,null,7]
**Output:** false
**Explanation:** The node with value 7 isn't as far left as possible.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 100]`.
* `1 <= Node.val <= 1000`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, determine if it is a <em>complete binary tree</em>.</p>

<p>In a <strong><a href="http://en.wikipedia.org/wiki/Binary_tree#Types_of_binary_trees" target="_blank">complete binary tree</a></strong>, every level, except possibly the last, is completely filled, and all nodes in the last level are as far left as possible. It can have between <code>1</code> and <code>2<sup>h</sup></code> nodes inclusive at the last level <code>h</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0958.Check%20Completeness%20of%20a%20Binary%20Tree/images/complete-binary-tree-1.png" style="width: 180px; height: 145px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,4,5,6]
<strong>Output:</strong> true
<strong>Explanation:</strong> Every level before the last is full (ie. levels with node-values {1} and {2, 3}), and all nodes in the last level ({4, 5, 6}) are as far left as possible.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0958.Check%20Completeness%20of%20a%20Binary%20Tree/images/complete-binary-tree-2.png" style="width: 200px; height: 145px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,4,5,null,7]
<strong>Output:</strong> false
<strong>Explanation:</strong> The node with value 7 isn&#39;t as far left as possible.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 100]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 1000</code></li>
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
    def isCompleteTree(self, root: TreeNode) -> bool:
        q = deque([root])
        while q:
            node = q.popleft()
            if node is None:
                break
            q.append(node.left)
            q.append(node.right)
        return all(node is None for node in q)

```

## test_case（原始字段）

```python
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8ccd50>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8ccd50>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8ccd10>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == False
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == False
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6850>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6810>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6410>) == True
assert solution.isCompleteTree(<__main__.TreeNode object at 0x7fe65d8a6450>) == True
```

## test_case_generator（原始字段）

```python

import random
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isCompleteTree(self, root: TreeNode) -> bool:
        q = deque([root])
        while q:
            node = q.popleft()
            if node is None:
                break
            q.append(node.left)
            q.append(node.right)
        return all(node is None for node in q)


def generate_test_case():
    solution = Solution()
    node_vals = random.sample(range(1, 101), random.randint(1, 10))
    nodes = {}
    root = None
    for val in node_vals:
        node = TreeNode(val)
        nodes[val] = node
        if not root:
            root = node

    for val in node_vals:
        node = nodes[val]
        if 2 * val in nodes:
            node.left = nodes[2 * val]
        if 2 * val + 1 in nodes:
            node.right = nodes[2 * val + 1]

    return root

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root = generate_test_case()
        solution = Solution()
        expected_result = solution.isCompleteTree(root)
        test_case = f"assert solution.isCompleteTree({root}) == {expected_result}"
        test_case_generator_results.append(test_case)
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)
    print(*test_case_generator_results, sep="\n")

```
