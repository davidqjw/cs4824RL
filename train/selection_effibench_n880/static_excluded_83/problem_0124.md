# 124 — Binary Tree Maximum Path Sum

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["maxPathSum"]}`
- 检查结论：原始 test_case 在第 1 行、第 28 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d172890>) == 2605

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

A **path** in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence **at most once**. Note that the path does not need to pass through the root.


The **path sum** of a path is the sum of the node's values in the path.


Given the `root` of a binary tree, return *the maximum **path sum** of any **non-empty** path*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0124.Binary%20Tree%20Maximum%20Path%20Sum/images/exx1.jpg)

```

**Input:** root = [1,2,3]
**Output:** 6
**Explanation:** The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0124.Binary%20Tree%20Maximum%20Path%20Sum/images/exx2.jpg)

```

**Input:** root = [-10,9,20,null,null,15,7]
**Output:** 42
**Explanation:** The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 3 * 104]`.
* `-1000 <= Node.val <= 1000`



````

## description（原始字段）

```html


<p>A <strong>path</strong> in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence <strong>at most once</strong>. Note that the path does not need to pass through the root.</p>

<p>The <strong>path sum</strong> of a path is the sum of the node&#39;s values in the path.</p>

<p>Given the <code>root</code> of a binary tree, return <em>the maximum <strong>path sum</strong> of any <strong>non-empty</strong> path</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0124.Binary%20Tree%20Maximum%20Path%20Sum/images/exx1.jpg" style="width: 322px; height: 182px;" />
<pre>
<strong>Input:</strong> root = [1,2,3]
<strong>Output:</strong> 6
<strong>Explanation:</strong> The optimal path is 2 -&gt; 1 -&gt; 3 with a path sum of 2 + 1 + 3 = 6.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0124.Binary%20Tree%20Maximum%20Path%20Sum/images/exx2.jpg" />
<pre>
<strong>Input:</strong> root = [-10,9,20,null,null,15,7]
<strong>Output:</strong> 42
<strong>Explanation:</strong> The optimal path is 15 -&gt; 20 -&gt; 7 with a path sum of 15 + 20 + 7 = 42.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 3 * 10<sup>4</sup>]</code>.</li>
	<li><code>-1000 &lt;= Node.val &lt;= 1000</code></li>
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
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def dfs(root: Optional[TreeNode]) -> int:
            if root is None:
                return 0
            left = max(0, dfs(root.left))
            right = max(0, dfs(root.right))
            nonlocal ans
            ans = max(ans, root.val + left + right)
            return root.val + max(left, right)

        ans = -inf
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d172890>) == 2605
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d10>) == 604
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1724d0>) == 2108
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d10>) == -234
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d172490>) == 1745
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d50>) == -972
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198e10>) == 961
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d0d9950>) == 1315
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198e10>) == 1546
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d10>) == 1296
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198e10>) == 675
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d10>) == 2834
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198b90>) == 1194
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198e10>) == 714
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198b90>) == -734
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198d10>) == 484
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198e10>) == 1692
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198c10>) == 995
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199090>) == 3510
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198dd0>) == 804
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1990d0>) == -79
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199110>) == 1188
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198cd0>) == 871
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199150>) == -24
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d198fd0>) == 831
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199050>) == 2440
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199310>) == 608
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199490>) == -515
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199610>) == 769
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199250>) == 1914
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199410>) == -53
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199710>) == -99
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199810>) == 3415
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199210>) == 1740
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199690>) == 3305
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1998d0>) == 672
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1999d0>) == 1215
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199910>) == 1271
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199a50>) == 1919
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199510>) == 2094
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199790>) == 690
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199c10>) == 459
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199890>) == 713
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1993d0>) == 1533
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199b10>) == 923
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199d50>) == 433
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199e50>) == 883
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199950>) == 371
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199850>) == -53
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199d10>) == 1471
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d1995d0>) == 570
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199f50>) == 200
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a010>) == 1192
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199f10>) == 721
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199b90>) == 905
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199ed0>) == 1763
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a190>) == 578
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a350>) == 962
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199f90>) == 1865
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199d90>) == 538
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a210>) == 936
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a490>) == 86
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d199a10>) == 459
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a110>) == 701
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a1d0>) == 1949
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a250>) == 1667
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a710>) == 2156
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a850>) == 1049
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19aa10>) == 1094
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a810>) == 981
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a5d0>) == 924
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a890>) == 585
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ab10>) == 642
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ab50>) == 308
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a790>) == 1438
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a3d0>) == -116
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19add0>) == 958
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a650>) == 590
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ab90>) == 1456
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a290>) == 738
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19af90>) == 1496
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a8d0>) == 987
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ad50>) == 353
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b050>) == 695
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b110>) == 1628
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19a590>) == 2688
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b2d0>) == -380
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ac10>) == 912
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19aa90>) == -132
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ac50>) == 905
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b210>) == 1587
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b010>) == 2214
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b4d0>) == 1900
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b6d0>) == 881
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b1d0>) == 2222
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b690>) == 136
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b250>) == 841
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b390>) == 873
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19ae50>) == 903
assert solution.maxPathSum(<__main__.TreeNode object at 0x7f9a4d19b0d0>) == 1662
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def maxPathSum(self, root):
        def dfs(root):
            if root is None:
                return 0
            left = max(0, dfs(root.left))
            right = max(0, dfs(root.right))
            nonlocal ans
            ans = max(ans, root.val + left + right)
            return root.val + max(left, right)

        ans = float('-inf')
        dfs(root)
        return ans
    
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def generate_test_case():
    solution = Solution()
    
    # Generate a binary tree
    root = generate_binary_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.maxPathSum(root)

    return root, expected_result

def generate_binary_tree():
    node_values = random.sample(range(-1000, 1001), random.randint(1, 11))
    
    nodes = []
    for val in node_values:
        nodes.append(TreeNode(val))

    root = nodes[0]
    for i in range(len(nodes)):
        if 2 * i + 1 < len(nodes):
            nodes[i].left = nodes[2 * i + 1]
        if 2 * i + 2 < len(nodes):
            nodes[i].right = nodes[2 * i + 2]

    return root

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.maxPathSum(root) == expected_result
        print(f"assert solution.maxPathSum({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.maxPathSum({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
