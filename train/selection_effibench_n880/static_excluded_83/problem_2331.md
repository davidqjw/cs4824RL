# 2331 — Evaluate Boolean Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["evaluateTree"]}`
- 检查结论：原始 test_case 在第 1 行、第 30 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == False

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

You are given the `root` of a **full binary tree** with the following properties:


* **Leaf nodes** have either the value `0` or `1`, where `0` represents `False` and `1` represents `True`.
* **Non-leaf nodes** have either the value `2` or `3`, where `2` represents the boolean `OR` and `3` represents the boolean `AND`.


The **evaluation** of a node is as follows:


* If the node is a leaf node, the evaluation is the **value** of the node, i.e. `True` or `False`.
* Otherwise, **evaluate** the node's two children and **apply** the boolean operation of its value with the children's evaluations.


Return *the boolean result of **evaluating** the* `root` *node.*


A **full binary tree** is a binary tree where each node has either `0` or `2` children.


A **leaf node** is a node that has zero children.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2331.Evaluate%20Boolean%20Binary%20Tree/images/example1drawio1.png)

```

**Input:** root = [2,1,3,null,null,0,1]
**Output:** true
**Explanation:** The above diagram illustrates the evaluation process.
The AND node evaluates to False AND True = False.
The OR node evaluates to True OR False = True.
The root node evaluates to True, so we return true.
```

**Example 2:**



```

**Input:** root = [0]
**Output:** false
**Explanation:** The root node is a leaf node and it evaluates to false, so we return false.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 1000]`.
* `0 <= Node.val <= 3`
* Every node has either `0` or `2` children.
* Leaf nodes have a value of `0` or `1`.
* Non-leaf nodes have a value of `2` or `3`.



````

## description（原始字段）

```html


<p>You are given the <code>root</code> of a <strong>full binary tree</strong> with the following properties:</p>

<ul>
	<li><strong>Leaf nodes</strong> have either the value <code>0</code> or <code>1</code>, where <code>0</code> represents <code>False</code> and <code>1</code> represents <code>True</code>.</li>
	<li><strong>Non-leaf nodes</strong> have either the value <code>2</code> or <code>3</code>, where <code>2</code> represents the boolean <code>OR</code> and <code>3</code> represents the boolean <code>AND</code>.</li>
</ul>

<p>The <strong>evaluation</strong> of a node is as follows:</p>

<ul>
	<li>If the node is a leaf node, the evaluation is the <strong>value</strong> of the node, i.e. <code>True</code> or <code>False</code>.</li>
	<li>Otherwise, <strong>evaluate</strong> the node&#39;s two children and <strong>apply</strong> the boolean operation of its value with the children&#39;s evaluations.</li>
</ul>

<p>Return<em> the boolean result of <strong>evaluating</strong> the </em><code>root</code><em> node.</em></p>

<p>A <strong>full binary tree</strong> is a binary tree where each node has either <code>0</code> or <code>2</code> children.</p>

<p>A <strong>leaf node</strong> is a node that has zero children.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2300-2399/2331.Evaluate%20Boolean%20Binary%20Tree/images/example1drawio1.png" style="width: 700px; height: 252px;" />
<pre>
<strong>Input:</strong> root = [2,1,3,null,null,0,1]
<strong>Output:</strong> true
<strong>Explanation:</strong> The above diagram illustrates the evaluation process.
The AND node evaluates to False AND True = False.
The OR node evaluates to True OR False = True.
The root node evaluates to True, so we return true.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [0]
<strong>Output:</strong> false
<strong>Explanation:</strong> The root node is a leaf node and it evaluates to false, so we return false.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 1000]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 3</code></li>
	<li>Every node has either <code>0</code> or <code>2</code> children.</li>
	<li>Leaf nodes have a value of <code>0</code> or <code>1</code>.</li>
	<li>Non-leaf nodes have a value of <code>2</code> or <code>3</code>.</li>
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
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        if root.left is None:
            return bool(root.val)
        l = self.evaluateTree(root.left)
        r = self.evaluateTree(root.right)
        return l or r if root.val == 2 else l and r

```

## test_case（原始字段）

```python
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0fd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0fd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0fd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0fd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0fd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0dd0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f10>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0f90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0e90>) == True
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0d50>) == False
assert solution.evaluateTree(<__main__.TreeNode object at 0x7fe6baed0ed0>) == True
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        if root.left is None:
            return bool(root.val)
        l = self.evaluateTree(root.left)
        r = self.evaluateTree(root.right)
        return l or r if root.val == 2 else l and r

def generate_test_case():
    solution = Solution()
    
    # Generate random tree values
    values = random.choices([0, 1, 2, 3], k=random.randint(1, 5))

    # Generate binary tree based on the random values
    root = generate_binary_tree(values)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.evaluateTree(root)

    return root, expected_result

def generate_binary_tree(values):
    nodes = [None] * len(values)
    for i, val in enumerate(values):
        if val == 0 or val == 1:
            nodes[i] = TreeNode(val)
        else:
            left_idx = random.randint(0, i)
            right_idx = i - left_idx - 1
            nodes[i] = TreeNode(val, nodes[left_idx], nodes[right_idx])
    return nodes[-1]

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.evaluateTree(root) == expected_result
        print(f"assert solution.evaluateTree({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.evaluateTree({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
