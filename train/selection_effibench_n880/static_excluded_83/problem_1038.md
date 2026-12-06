# 1038 — Binary Search Tree to Greater Sum Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["bstToGst"]}`
- 检查结论：原始 test_case 在第 1 行、第 26 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>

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

Given the `root` of a Binary Search Tree (BST), convert it to a Greater Tree such that every key of the original BST is changed to the original key plus the sum of all keys greater than the original key in BST.


As a reminder, a *binary search tree* is a tree that satisfies these constraints:


* The left subtree of a node contains only nodes with keys **less than** the node's key.
* The right subtree of a node contains only nodes with keys **greater than** the node's key.
* Both the left and right subtrees must also be binary search trees.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1000-1099/1038.Binary%20Search%20Tree%20to%20Greater%20Sum%20Tree/images/tree.png)

```

**Input:** root = [4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]
**Output:** [30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]

```

**Example 2:**



```

**Input:** root = [0,null,1]
**Output:** [1,null,1]

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 100]`.
* `0 <= Node.val <= 100`
* All the values in the tree are **unique**.


 


**Note:** This question is the same as 538: <https://leetcode.com/problems/convert-bst-to-greater-tree/>



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a Binary Search Tree (BST), convert it to a Greater Tree such that every key of the original BST is changed to the original key plus the sum of all keys greater than the original key in BST.</p>

<p>As a reminder, a <em>binary search tree</em> is a tree that satisfies these constraints:</p>

<ul>
	<li>The left subtree of a node contains only nodes with keys <strong>less than</strong> the node&#39;s key.</li>
	<li>The right subtree of a node contains only nodes with keys <strong>greater than</strong> the node&#39;s key.</li>
	<li>Both the left and right subtrees must also be binary search trees.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1000-1099/1038.Binary%20Search%20Tree%20to%20Greater%20Sum%20Tree/images/tree.png" style="width: 400px; height: 273px;" />
<pre>
<strong>Input:</strong> root = [4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]
<strong>Output:</strong> [30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [0,null,1]
<strong>Output:</strong> [1,null,1]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 100]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 100</code></li>
	<li>All the values in the tree are <strong>unique</strong>.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Note:</strong> This question is the same as 538: <a href="https://leetcode.com/problems/convert-bst-to-greater-tree/" target="_blank">https://leetcode.com/problems/convert-bst-to-greater-tree/</a></p>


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
    def bstToGst(self, root: TreeNode) -> TreeNode:
        s = 0
        node = root
        while root:
            if root.right is None:
                s += root.val
                root.val = s
                root = root.left
            else:
                next = root.right
                while next.left and next.left != root:
                    next = next.left
                if next.left is None:
                    next.left = root
                    root = root.right
                else:
                    s += root.val
                    root.val = s
                    next.left = None
                    root = root.left
        return node

```

## test_case（原始字段）

```python
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898e90>) == <__main__.TreeNode object at 0x7f1987898e90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898ed0>) == <__main__.TreeNode object at 0x7f1987898ed0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898ed0>) == <__main__.TreeNode object at 0x7f1987898ed0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d90>) == <__main__.TreeNode object at 0x7f1987898d90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d90>) == <__main__.TreeNode object at 0x7f1987898d90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d90>) == <__main__.TreeNode object at 0x7f1987898d90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d90>) == <__main__.TreeNode object at 0x7f1987898d90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d90>) == <__main__.TreeNode object at 0x7f1987898d90>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f198783b450>) == <__main__.TreeNode object at 0x7f198783b450>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898d10>) == <__main__.TreeNode object at 0x7f1987898d10>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898e10>) == <__main__.TreeNode object at 0x7f1987898e10>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878725d0>) == <__main__.TreeNode object at 0x7f19878725d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19878729d0>) == <__main__.TreeNode object at 0x7f19878729d0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f19879ca490>) == <__main__.TreeNode object at 0x7f19879ca490>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872990>) == <__main__.TreeNode object at 0x7f1987872990>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987898fd0>) == <__main__.TreeNode object at 0x7f1987898fd0>
assert solution.bstToGst(<__main__.TreeNode object at 0x7f1987872590>) == <__main__.TreeNode object at 0x7f1987872590>
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def bstToGst(self, root: TreeNode) -> TreeNode:
        s = 0
        node = root
        while root:
            if root.right is None:
                s += root.val
                root.val = s
                root = root.left
            else:
                next = root.right
                while next.left and next.left != root:
                    next = next.left
                if next.left is None:
                    next.left = root
                    root = root.right
                else:
                    s += root.val
                    root.val = s
                    next.left = None
                    root = root.left
        return node

def generate_test_case():
    solution = Solution()
    
    # Generate a binary tree
    root = generate_binary_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.bstToGst(root)

    return root, expected_result

def generate_binary_tree():
    num_nodes = random.randint(1, 10)
    nodes = []
    for i in range(num_nodes):
        nodes.append(random.randint(0, 100))
    root = TreeNode(nodes[0])
    for i in range(1, num_nodes):
        insert_node(root, nodes[i])
    return root

def insert_node(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_node(root.left, val)
    else:
        root.right = insert_node(root.right, val)
    return root

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.bstToGst(root) == expected_result
        print(f"assert solution.bstToGst({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.bstToGst({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
