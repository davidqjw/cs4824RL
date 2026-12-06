# 437 — Path Sum III

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["pathSum"]}`
- 检查结论：原始 test_case 在第 1 行、第 25 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4bce90>, -913) == 0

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

Given the `root` of a binary tree and an integer `targetSum`, return *the number of paths where the sum of the values along the path equals* `targetSum`.


The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes).


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0400-0499/0437.Path%20Sum%20III/images/pathsum3-1-tree.jpg)

```

**Input:** root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
**Output:** 3
**Explanation:** The paths that sum to 8 are shown.

```

**Example 2:**



```

**Input:** root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
**Output:** 3

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 1000]`.
* `-109 <= Node.val <= 109`
* `-1000 <= targetSum <= 1000`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree and an integer <code>targetSum</code>, return <em>the number of paths where the sum of the values&nbsp;along the path equals</em>&nbsp;<code>targetSum</code>.</p>

<p>The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0400-0499/0437.Path%20Sum%20III/images/pathsum3-1-tree.jpg" style="width: 450px; height: 386px;" />
<pre>
<strong>Input:</strong> root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
<strong>Output:</strong> 3
<strong>Explanation:</strong> The paths that sum to 8 are shown.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
<strong>Output:</strong> 3
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 1000]</code>.</li>
	<li><code>-10<sup>9</sup> &lt;= Node.val &lt;= 10<sup>9</sup></code></li>
	<li><code>-1000 &lt;= targetSum &lt;= 1000</code></li>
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
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        def dfs(node, s):
            if node is None:
                return 0
            s += node.val
            ans = cnt[s - targetSum]
            cnt[s] += 1
            ans += dfs(node.left, s)
            ans += dfs(node.right, s)
            cnt[s] -= 1
            return ans

        cnt = Counter({0: 1})
        return dfs(root, 0)

```

## test_case（原始字段）

```python
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4bce90>, -913) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4bd0d0>, -321) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c7cd0>, 506) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c5bd0>, 608) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4df710>, -541) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d5c90>, 936) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e6010>, -645) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4bf690>, 874) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a3410>, 512) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a0910>, 800) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d6e50>, 11) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e5110>, 674) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2d3650>, -847) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2cb8d0>, -994) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2bb450>, 490) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2cb6d0>, 275) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b82d0>, 605) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2c3490>, 796) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b0950>, 69) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2c90d0>, -305) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b8090>, 60) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a9390>, -380) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a8110>, 806) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a2e10>, -493) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c7890>, -528) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c5c10>, 164) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c6650>, 783) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d7d90>, 70) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b60fcd0>, -521) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4be190>, -715) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a1490>, 306) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c9450>, -879) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e45d0>, -126) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e16d0>, -967) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e3310>, -183) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2df6d0>, 231) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b3082d0>, 965) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b319b10>, -415) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b311690>, 982) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2fa650>, -679) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b302550>, 783) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b3084d0>, -137) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2ecbd0>, -582) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b60c150>, -594) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4c4ad0>, 397) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2cbad0>, -129) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2c8c90>, 147) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d6c50>, -320) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2d3190>, -590) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2d0050>, -859) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4dc2d0>, 336) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e6c90>, 969) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e6f10>, -718) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e7850>, 162) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b34f310>, 273) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b359190>, -313) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b33db50>, 548) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b334150>, -532) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b348ad0>, -443) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b327850>, -71) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b335f50>, -538) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2bbf90>, -182) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b1f90>, -397) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e6590>, 867) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2d2590>, 500) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2ca2d0>, 535) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e6590>, -562) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2aba50>, -780) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a12d0>, 489) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a8f10>, -534) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4be5d0>, -858) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b5f9610>, -876) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b31a710>, 517) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b319250>, -314) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b60d010>, -825) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2eebd0>, -320) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b311990>, -31) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b301250>, -754) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2fb910>, 230) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2ee7d0>, -180) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4e00d0>, -873) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d5b50>, -56) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4d48d0>, -318) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a1990>, 837) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4bfb50>, -962) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e2f10>, 350) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2d2450>, -728) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2a2d50>, 288) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b4dd810>, -997) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b2450>, -524) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b334850>, 200) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b337fd0>, 293) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2b80d0>, -602) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b337950>, 307) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b336590>, -491) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b33e210>, 564) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b34e290>, -85) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b34ba90>, 980) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b34ca90>, -892) == 0
assert solution.pathSum(<__main__.TreeNode object at 0x7f938b2e6750>, 977) == 0
```

## test_case_generator（原始字段）

```python

import random
from collections import Counter
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        def dfs(node, s):
            if node is None:
                return 0
            s += node.val
            ans = cnt[s - targetSum]
            cnt[s] += 1
            ans += dfs(node.left, s)
            ans += dfs(node.right, s)
            cnt[s] -= 1
            return ans

        cnt = Counter({0: 1})
        return dfs(root, 0)

def generate_test_case():
    solution = Solution()

    # Generate binary tree
    # Number of nodes can range from 0 to 1000
    num_nodes = random.randint(0, 1000)
    tree_nodes = []
    for i in range(num_nodes):
        tree_nodes.append(TreeNode(val=i))
    
    # Connect nodes to form a tree
    for i in range(num_nodes):
        node = tree_nodes[i]
        left = random.choice(tree_nodes) if i > 0 else None
        right = random.choice(tree_nodes) if i > 0 else None
        node.left = left
        node.right = right

    # Generate target sum
    targetSum = random.randint(-1000, 1000)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.pathSum(tree_nodes[0], targetSum)

    return tree_nodes[0], targetSum, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, targetSum, expected_result = generate_test_case()
        solution = Solution()
        assert solution.pathSum(root, targetSum) == expected_result
        print(f"assert solution.pathSum({root}, {targetSum}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.pathSum({root}, {targetSum}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
