# 1022 — Sum of Root To Leaf Binary Numbers

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["sumRootToLeaf"]}`
- 检查结论：原始 test_case 在第 1 行、第 31 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 86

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

You are given the `root` of a binary tree where each node has a value `0` or `1`. Each root-to-leaf path represents a binary number starting with the most significant bit.


* For example, if the path is `0 -> 1 -> 1 -> 0 -> 1`, then this could represent `01101` in binary, which is `13`.


For all leaves in the tree, consider the numbers represented by the path from the root to that leaf. Return *the sum of these numbers*.


The test cases are generated so that the answer fits in a **32-bits** integer.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1000-1099/1022.Sum%20of%20Root%20To%20Leaf%20Binary%20Numbers/images/sum-of-root-to-leaf-binary-numbers.png)

```

**Input:** root = [1,0,1,0,1,0,1]
**Output:** 22
**Explanation:** (100) + (101) + (110) + (111) = 4 + 5 + 6 + 7 = 22

```

**Example 2:**



```

**Input:** root = [0]
**Output:** 0

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 1000]`.
* `Node.val` is `0` or `1`.



````

## description（原始字段）

```html


<p>You are given the <code>root</code> of a binary tree where each node has a value <code>0</code> or <code>1</code>. Each root-to-leaf path represents a binary number starting with the most significant bit.</p>

<ul>
	<li>For example, if the path is <code>0 -&gt; 1 -&gt; 1 -&gt; 0 -&gt; 1</code>, then this could represent <code>01101</code> in binary, which is <code>13</code>.</li>
</ul>

<p>For all leaves in the tree, consider the numbers represented by the path from the root to that leaf. Return <em>the sum of these numbers</em>.</p>

<p>The test cases are generated so that the answer fits in a <strong>32-bits</strong> integer.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1000-1099/1022.Sum%20of%20Root%20To%20Leaf%20Binary%20Numbers/images/sum-of-root-to-leaf-binary-numbers.png" style="width: 400px; height: 263px;" />
<pre>
<strong>Input:</strong> root = [1,0,1,0,1,0,1]
<strong>Output:</strong> 22
<strong>Explanation: </strong>(100) + (101) + (110) + (111) = 4 + 5 + 6 + 7 = 22
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [0]
<strong>Output:</strong> 0
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 1000]</code>.</li>
	<li><code>Node.val</code> is <code>0</code> or <code>1</code>.</li>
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
    def sumRootToLeaf(self, root: TreeNode) -> int:
        def dfs(root, t):
            if root is None:
                return 0
            t = (t << 1) | root.val
            if root.left is None and root.right is None:
                return t
            return dfs(root.left, t) + dfs(root.right, t)

        return dfs(root, 0)

```

## test_case（原始字段）

```python
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 86
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 95
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1641
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 570
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 17
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a3d0>) == 1611
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1453
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 766
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a3d0>) == 1530
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 2026
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 1402
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 58
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 4846
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 351
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 59
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 3826
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 572
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 7373
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 239
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 125
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1785
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 250
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 93
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 3987
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 616
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 63
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 8
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 850
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 2618
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1081
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 781
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 92
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1832
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 2172
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 2300
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 122
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 379
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 30
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 175
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 9923
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 642
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 51
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 2203
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 58
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 245
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 5164
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 753
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 2324
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 10233
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 3067
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 76
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 2486
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 185
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1138
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 873
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 1474
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 123
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 774
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 249
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 311
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 765
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 252
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1657
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1003
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 1722
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1203
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 19180
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 561
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 446
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1625
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 619
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1326
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1956
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 124
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 501
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 248
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 5372
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 380
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1262
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 90
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 26
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1400
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 847
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1784
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1020
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 941
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 245
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 315
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 2011
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 532
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 4091
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 142
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 991
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 405
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 88
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 1890
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 58
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fa1a7d0>) == 600
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704fb72550>) == 381
assert solution.sumRootToLeaf(<__main__.TreeNode object at 0x7f704f9e3290>) == 1533
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def sumRootToLeaf(self, root):
        def dfs(root, t):
            if root is None:
                return 0
            t = (t << 1) | root.val
            if root.left is None and root.right is None:
                return t
            return dfs(root.left, t) + dfs(root.right, t)

        return dfs(root, 0)

def generate_test_case():
    # Generate random binary tree
    nodes = random.sample(range(1, 101), random.randint(1, 10))
    root = None
    for val in nodes:
        if root is None:
            root = TreeNode(val)
        else:
            insert(root, val)

    # Calculate the expected result using the provided Solution class
    solution = Solution()
    expected_result = solution.sumRootToLeaf(root)

    return root, expected_result

def insert(root, val):
    node = TreeNode(val)
    if root is None:
        root = node
    else:
        if val < root.val:
            if root.left is None:
                root.left = node
            else:
                insert(root.left, val)
        else:
            if root.right is None:
                root.right = node 
            else:
                insert(root.right, val)

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.sumRootToLeaf(root) == expected_result
        print(f"assert solution.sumRootToLeaf({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.sumRootToLeaf({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
