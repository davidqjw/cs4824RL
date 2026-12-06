# 530 — Minimum Absolute Difference in BST

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["getMinimumDifference"]}`
- 检查结论：原始 test_case 在第 1 行、第 38 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee707b2d0>) == 1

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

Given the `root` of a Binary Search Tree (BST), return *the minimum absolute difference between the values of any two different nodes in the tree*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0530.Minimum%20Absolute%20Difference%20in%20BST/images/bst1.jpg)

```

**Input:** root = [4,2,6,1,3]
**Output:** 1

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0530.Minimum%20Absolute%20Difference%20in%20BST/images/bst2.jpg)

```

**Input:** root = [1,0,48,null,null,12,49]
**Output:** 1

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[2, 104]`.
* `0 <= Node.val <= 105`


 


**Note:** This question is the same as 783: <https://leetcode.com/problems/minimum-distance-between-bst-nodes/>



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a Binary Search Tree (BST), return <em>the minimum absolute difference between the values of any two different nodes in the tree</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0530.Minimum%20Absolute%20Difference%20in%20BST/images/bst1.jpg" style="width: 292px; height: 301px;" />
<pre>
<strong>Input:</strong> root = [4,2,6,1,3]
<strong>Output:</strong> 1
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0530.Minimum%20Absolute%20Difference%20in%20BST/images/bst2.jpg" style="width: 282px; height: 301px;" />
<pre>
<strong>Input:</strong> root = [1,0,48,null,null,12,49]
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[2, 10<sup>4</sup>]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 10<sup>5</sup></code></li>
</ul>

<p>&nbsp;</p>
<p><strong>Note:</strong> This question is the same as 783: <a href="https://leetcode.com/problems/minimum-distance-between-bst-nodes/" target="_blank">https://leetcode.com/problems/minimum-distance-between-bst-nodes/</a></p>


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
    def getMinimumDifference(self, root: TreeNode) -> int:
        def dfs(root):
            if root is None:
                return
            dfs(root.left)
            nonlocal ans, prev
            ans = min(ans, abs(prev - root.val))
            prev = root.val
            dfs(root.right)

        ans = prev = inf
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee707b2d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8dd0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2410>) == 7
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2810>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2450>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8dd0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee707b2d0>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8dd0>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2850>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee707b2d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2450>) == 10
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee721c990>) == 8
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70b2850>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee707b2d0>) == 8
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8d90>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8dd0>) == 6
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8e50>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9190>) == 11
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9050>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8d10>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8ed0>) == 80
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8c90>) == 6
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d90d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d8e90>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d92d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9450>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9650>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9490>) == 19
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d95d0>) == 35
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9210>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9290>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9410>) == 6
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9510>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9390>) == 49
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9790>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9010>) == 6
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d96d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9950>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9710>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9990>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9bd0>) == 15
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9c10>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9a50>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9810>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9e90>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9ed0>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9ad0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9d10>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9d90>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d94d0>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da110>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9e10>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da0d0>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da010>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da090>) == 16
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da250>) == 9
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da050>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9cd0>) == 81
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da510>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da410>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da210>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da350>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da290>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da5d0>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da690>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70d9d50>) == 53
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da7d0>) == 10
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da650>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da750>) == 13
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da990>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da850>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da950>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dab10>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daa90>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dabd0>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da4d0>) == 34
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dad50>) == 7
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dacd0>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dad90>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da590>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daa50>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dab90>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70da390>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf50>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dae50>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf90>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70db050>) == 2
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dab50>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dad90>) == 17
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf10>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dac10>) == 1
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf50>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70db050>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf90>) == 6
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dae90>) == 5
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daf10>) == 18
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70db090>) == 19
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70db110>) == 3
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70daa50>) == 4
assert solution.getMinimumDifference(<__main__.TreeNode object at 0x7fcee70dafd0>) == 2
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def getMinimumDifference(self, root: TreeNode) -> int:
        def dfs(root):
            if root is None:
                return
            dfs(root.left)
            nonlocal ans, prev
            ans = min(ans, abs(prev - root.val))
            prev = root.val
            dfs(root.right)

        ans = prev = inf
        dfs(root)
        return ans

def generate_test_case():
    solution = Solution()
    
    # Generate a random binary tree
    root = generate_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.getMinimumDifference(root)

    return root, expected_result

def generate_tree():
    # Generate a random binary tree
    node_vals = random.sample(range(0, 101), random.randint(2, 10))
    nodes = [TreeNode(val=val) for val in node_vals]
    root = nodes[0]
    for node in nodes[1:]:
        insert_node(root, node)
    return root

def insert_node(root, node):
    if node.val < root.val:
        if root.left is None:
            root.left = node
        else:
            insert_node(root.left, node)
    else:
        if root.right is None:
            root.right = node
        else:
            insert_node(root.right, node)

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.getMinimumDifference(root) == expected_result
        print(f"assert solution.getMinimumDifference({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.getMinimumDifference({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
