# 333 — Largest BST Subtree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["largestBSTSubtree"]}`
- 检查结论：原始 test_case 在第 1 行、第 35 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1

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

Given the root of a binary tree, find the largest subtree, which is also a Binary Search Tree (BST), where the largest means subtree has the largest number of nodes.


A **Binary Search Tree (BST)** is a tree in which all the nodes follow the below-mentioned properties:


* The left subtree values are less than the value of their parent (root) node's value.
* The right subtree values are greater than the value of their parent (root) node's value.


**Note:** A subtree must include all of its descendants.


 


**Example 1:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0333.Largest%20BST%20Subtree/images/tmp.jpg)**



```

**Input:** root = [10,5,15,1,8,null,7]
**Output:** 3
**Explanation:** The Largest BST Subtree in this case is the highlighted one. The return value is the subtree's size, which is 3.
```

**Example 2:**



```

**Input:** root = [4,2,7,2,3,5,null,2,null,null,null,null,null,1]
**Output:** 2

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 104]`.
* `-104 <= Node.val <= 104`


 


**Follow up:** Can you figure out ways to solve it with `O(n)` time complexity?



````

## description（原始字段）

```html


<p>Given the root of a binary tree, find the largest <span data-keyword="subtree">subtree</span>, which is also a Binary Search Tree (BST), where the largest means subtree has the largest number of nodes.</p>

<p>A <strong>Binary Search Tree (BST)</strong> is a tree in which all the nodes follow the below-mentioned properties:</p>

<ul>
	<li>The left subtree values are less than the value of their parent (root) node&#39;s value.</li>
	<li>The right subtree values are greater than the value of their parent (root) node&#39;s value.</li>
</ul>

<p><strong>Note:</strong> A subtree must include all of its descendants.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0333.Largest%20BST%20Subtree/images/tmp.jpg" style="width: 571px; height: 302px;" /></strong></p>

<pre>
<strong>Input:</strong> root = [10,5,15,1,8,null,7]
<strong>Output:</strong> 3
<strong>Explanation: </strong>The Largest BST Subtree in this case is the highlighted one. The return value is the subtree&#39;s size, which is 3.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [4,2,7,2,3,5,null,2,null,null,null,null,null,1]
<strong>Output:</strong> 2
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 10<sup>4</sup>]</code>.</li>
	<li><code>-10<sup>4</sup> &lt;= Node.val &lt;= 10<sup>4</sup></code></li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong> Can you figure out ways to solve it with <code>O(n)</code> time complexity?</p>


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
    def largestBSTSubtree(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return inf, -inf, 0
            lmi, lmx, ln = dfs(root.left)
            rmi, rmx, rn = dfs(root.right)
            nonlocal ans
            if lmx < root.val < rmi:
                ans = max(ans, ln + rn + 1)
                return min(lmi, root.val), max(rmx, root.val), ln + rn + 1
            return -inf, inf, 0

        ans = 0
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909050>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909050>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909350>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f908fd0>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909210>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909050>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909210>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909050>) == 1
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 5
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909010>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909190>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909650>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909510>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f9091d0>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 2
assert solution.largestBSTSubtree(None) == 0
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 2
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 1
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 4
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909b50>) == 3
assert solution.largestBSTSubtree(<__main__.TreeNode object at 0x7f6b0f909d90>) == 1
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def largestBSTSubtree(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return inf, -inf, 0
            lmi, lmx, ln = dfs(root.left)
            rmi, rmx, rn = dfs(root.right)
            nonlocal ans
            if lmx < root.val < rmi:
                ans = max(ans, ln + rn + 1)
                return min(lmi, root.val), max(rmx, root.val), ln + rn + 1
            return -inf, inf, 0

        ans = 0
        dfs(root)
        return ans

# Test case generator
def generate_test_case():
    solution = Solution()
    
    # Generate the tree
    tree = generate_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.largestBSTSubtree(tree)

    return tree, expected_result

def generate_tree():
    # Generate a random number of nodes
    num_nodes = random.randint(0, 10)
    if num_nodes == 0:
        return None

    # Generate random values for the nodes
    node_values = random.sample(range(-10000, 10001), num_nodes)

    # Create the tree based on the node values
    nodes = [TreeNode(val) for val in node_values]
    for i in range(1, num_nodes):
        if i % 2 == 0:
            nodes[i // 2 - 1].right = nodes[i]
        else:
            nodes[i // 2].left = nodes[i]

    return nodes[0]

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        tree, expected_result = generate_test_case()
        if tree:
            test_case_generator_results.append(f"assert solution.largestBSTSubtree({tree}) == {expected_result}")
            print(f"assert solution.largestBSTSubtree({tree}) == {expected_result}")
        else:
            test_case_generator_results.append(f"assert solution.largestBSTSubtree(None) == {expected_result}")
            print(f"assert solution.largestBSTSubtree(None) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
