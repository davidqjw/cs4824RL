# 104 — Maximum Depth of Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["maxDepth"]}`
- 检查结论：原始 test_case 在第 1 行、第 26 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3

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

Given the `root` of a binary tree, return *its maximum depth*.


A binary tree's **maximum depth** is the number of nodes along the longest path from the root node down to the farthest leaf node.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0104.Maximum%20Depth%20of%20Binary%20Tree/images/tmp-tree.jpg)

```

**Input:** root = [3,9,20,null,null,15,7]
**Output:** 3

```

**Example 2:**



```

**Input:** root = [1,null,2]
**Output:** 2

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 104]`.
* `-100 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>its maximum depth</em>.</p>

<p>A binary tree&#39;s <strong>maximum depth</strong>&nbsp;is the number of nodes along the longest path from the root node down to the farthest leaf node.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0104.Maximum%20Depth%20of%20Binary%20Tree/images/tmp-tree.jpg" style="width: 400px; height: 277px;" />
<pre>
<strong>Input:</strong> root = [3,9,20,null,null,15,7]
<strong>Output:</strong> 3
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [1,null,2]
<strong>Output:</strong> 2
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 10<sup>4</sup>]</code>.</li>
	<li><code>-100 &lt;= Node.val &lt;= 100</code></li>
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
    def maxDepth(self, root: TreeNode) -> int:
        if root is None:
            return 0
        l, r = self.maxDepth(root.left), self.maxDepth(root.right)
        return 1 + max(l, r)

```

## test_case（原始字段）

```python
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf22cc50>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf22cc50>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf22ce10>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf22ce10>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf356590>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf356590>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf356590>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 1
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206890>) == 4
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 3
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206850>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206450>) == 2
assert solution.maxDepth(<__main__.TreeNode object at 0x7f7caf206490>) == 4
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def maxDepth(self, root):
        if root is None:
            return 0
        l, r = self.maxDepth(root.left), self.maxDepth(root.right)
        return 1 + max(l, r)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def generate_test_case():
    solution = Solution()
    
    # Generate a binary tree
    tree = generate_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.maxDepth(tree)

    return tree, expected_result

def generate_tree():
    nodes = [TreeNode(val=random.randint(-100, 100)) for _ in range(random.randint(1, 10))]
    root = nodes[0]
    for i in range(len(nodes)):
        if 2*i+1 < len(nodes):
            nodes[i].left = nodes[2*i+1]
        if 2*i+2 < len(nodes):
            nodes[i].right = nodes[2*i+2]
    return root

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        tree, expected_result = generate_test_case()
        solution = Solution()
        assert solution.maxDepth(tree) == expected_result
        print(f"assert solution.maxDepth({tree}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.maxDepth({tree}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)
    print(test_case_generator_results)

```
