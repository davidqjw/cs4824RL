# 549 — Binary Tree Longest Consecutive Sequence II

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["longestConsecutive"]}`
- 检查结论：原始 test_case 在第 1 行、第 36 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076a10>) == 1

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

Given the `root` of a binary tree, return *the length of the longest consecutive path in the tree*.


A consecutive path is a path where the values of the consecutive nodes in the path differ by one. This path can be either increasing or decreasing.


* For example, `[1,2,3,4]` and `[4,3,2,1]` are both considered valid, but the path `[1,2,4,3]` is not valid.


On the other hand, the path can be in the child-Parent-child order, where not necessarily be parent-child order.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0549.Binary%20Tree%20Longest%20Consecutive%20Sequence%20II/images/consec2-1-tree.jpg)

```

**Input:** root = [1,2,3]
**Output:** 2
**Explanation:** The longest consecutive path is [1, 2] or [2, 1].

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0549.Binary%20Tree%20Longest%20Consecutive%20Sequence%20II/images/consec2-2-tree.jpg)

```

**Input:** root = [2,1,3]
**Output:** 3
**Explanation:** The longest consecutive path is [1, 2, 3] or [3, 2, 1].

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 3 * 104]`.
* `-3 * 104 <= Node.val <= 3 * 104`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the length of the longest consecutive path in the tree</em>.</p>

<p>A consecutive path is a path where the values of the consecutive nodes in the path differ by one. This path can be either increasing or decreasing.</p>

<ul>
	<li>For example, <code>[1,2,3,4]</code> and <code>[4,3,2,1]</code> are both considered valid, but the path <code>[1,2,4,3]</code> is not valid.</li>
</ul>

<p>On the other hand, the path can be in the child-Parent-child order, where not necessarily be parent-child order.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0549.Binary%20Tree%20Longest%20Consecutive%20Sequence%20II/images/consec2-1-tree.jpg" style="width: 207px; height: 183px;" />
<pre>
<strong>Input:</strong> root = [1,2,3]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The longest consecutive path is [1, 2] or [2, 1].
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0549.Binary%20Tree%20Longest%20Consecutive%20Sequence%20II/images/consec2-2-tree.jpg" style="width: 207px; height: 183px;" />
<pre>
<strong>Input:</strong> root = [2,1,3]
<strong>Output:</strong> 3
<strong>Explanation:</strong> The longest consecutive path is [1, 2, 3] or [3, 2, 1].
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 3 * 10<sup>4</sup>]</code>.</li>
	<li><code>-3 * 10<sup>4</sup> &lt;= Node.val &lt;= 3 * 10<sup>4</sup></code></li>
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
    def longestConsecutive(self, root: TreeNode) -> int:
        def dfs(root):
            if root is None:
                return [0, 0]
            nonlocal ans
            incr = decr = 1
            i1, d1 = dfs(root.left)
            i2, d2 = dfs(root.right)
            if root.left:
                if root.left.val + 1 == root.val:
                    incr = i1 + 1
                if root.left.val - 1 == root.val:
                    decr = d1 + 1
            if root.right:
                if root.right.val + 1 == root.val:
                    incr = max(incr, i2 + 1)
                if root.right.val - 1 == root.val:
                    decr = max(decr, d2 + 1)
            ans = max(ans, incr + decr - 1)
            return [incr, decr]

        ans = 0
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076a10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d010>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076650>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d010>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076610>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d190>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d050>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076a10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd89fddbd0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a076a10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d450>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cf10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d310>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d050>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09cfd0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d250>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d590>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d6d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d410>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d690>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d650>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d710>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d890>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d7d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d950>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09da50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d010>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d810>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09dad0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09dc10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d790>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d910>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d8d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ddd0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d9d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09dd10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e0d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09de50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ded0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09d990>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09df10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09dd50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09df90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e190>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e410>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e350>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e490>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e390>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e4d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e650>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e750>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e310>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e6d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e710>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e8d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e590>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09dfd0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e1d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e850>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ead0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ec10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09eb10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e890>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e210>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ea10>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ed90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ed50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ee90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ef50>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09ea90>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09efd0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09e810>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f010>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f210>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f290>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f190>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f110>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f050>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f090>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f6d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f390>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f550>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f610>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f490>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f790>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f690>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f410>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f750>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f8d0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f590>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f850>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09fad0>) == 1
assert solution.longestConsecutive(<__main__.TreeNode object at 0x7fbd8a09f350>) == 1
```

## test_case_generator（原始字段）

```python

import random

# Generate random binary tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def generate_binary_tree(nodes):
    if nodes == 0:
        return None
    
    root_val = random.randint(-30000, 30000)
    root = TreeNode(root_val)
    
    if nodes == 1:
        return root
    
    left_nodes = random.randint(0, nodes-1)
    right_nodes = nodes - 1 - left_nodes
    
    root.left = generate_binary_tree(left_nodes)
    root.right = generate_binary_tree(right_nodes)
    
    return root

class Solution:
    def longestConsecutive(self, root: TreeNode) -> int:
        def dfs(root):
            if root is None:
                return [0, 0]
            nonlocal ans
            incr = decr = 1
            i1, d1 = dfs(root.left)
            i2, d2 = dfs(root.right)
            if root.left:
                if root.left.val + 1 == root.val:
                    incr = i1 + 1
                if root.left.val - 1 == root.val:
                    decr = d1 + 1
            if root.right:
                if root.right.val + 1 == root.val:
                    incr = max(incr, i2 + 1)
                if root.right.val - 1 == root.val:
                    decr = max(decr, d2 + 1)
            ans = max(ans, incr + decr - 1)
            return [incr, decr]

        ans = 0
        dfs(root)
        return ans

def generate_test_case():
    solution = Solution()
    
    # Generate random binary tree
    root = generate_binary_tree(random.randint(1, 10))
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.longestConsecutive(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.longestConsecutive(root) == expected_result
        print(f"assert solution.longestConsecutive({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.longestConsecutive({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
