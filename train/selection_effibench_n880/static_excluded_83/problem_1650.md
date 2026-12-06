# 1650 — Lowest Common Ancestor of a Binary Tree III

- 分类：题目与测试错配（1）
- 标准解类/方法：`{"Solution": ["lowestCommonAncestor"]}`
- 检查结论：题面和 canonical_solution 是 lowestCommonAncestor，test_case 及 test_case_generator 却使用 twoSum。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "prompt",
  "reason": "EffiBench problem 1650: Missing or duplicate EffiBench entry method signatures"
}
```

## markdown_description（原始字段）

````markdown

Given two nodes of a binary tree `p` and `q`, return *their lowest common ancestor (LCA)*.


Each node will have a reference to its parent node. The definition for `Node` is below:



```

class Node {
    public int val;
    public Node left;
    public Node right;
    public Node parent;
}

```

According to the **[definition of LCA on Wikipedia](https://en.wikipedia.org/wiki/Lowest_common_ancestor)**: "The lowest common ancestor of two nodes p and q in a tree T is the lowest node that has both p and q as descendants (where we allow **a node to be a descendant of itself**)."


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1650.Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree%20III/images/binarytree.png)

```

**Input:** root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
**Output:** 3
**Explanation:** The LCA of nodes 5 and 1 is 3.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1650.Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree%20III/images/binarytree.png)

```

**Input:** root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
**Output:** 5
**Explanation:** The LCA of nodes 5 and 4 is 5 since a node can be a descendant of itself according to the LCA definition.

```

**Example 3:**



```

**Input:** root = [1,2], p = 1, q = 2
**Output:** 1

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[2, 105]`.
* `-109 <= Node.val <= 109`
* All `Node.val` are **unique**.
* `p != q`
* `p` and `q` exist in the tree.



````

## description（原始字段）

```html


<p>Given two nodes of a&nbsp;binary tree <code>p</code> and <code>q</code>, return <em>their&nbsp;lowest common ancestor (LCA)</em>.</p>

<p>Each node will have a reference to its parent node. The definition for <code>Node</code> is below:</p>

<pre>
class Node {
    public int val;
    public Node left;
    public Node right;
    public Node parent;
}
</pre>

<p>According to the <strong><a href="https://en.wikipedia.org/wiki/Lowest_common_ancestor" target="_blank">definition of LCA on Wikipedia</a></strong>: &quot;The lowest common ancestor of two nodes p and q in a tree T is the lowest node that has both p and q as descendants (where we allow <b>a node to be a descendant of itself</b>).&quot;</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1650.Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree%20III/images/binarytree.png" style="width: 200px; height: 190px;" />
<pre>
<strong>Input:</strong> root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
<strong>Output:</strong> 3
<strong>Explanation:</strong> The LCA of nodes 5 and 1 is 3.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1650.Lowest%20Common%20Ancestor%20of%20a%20Binary%20Tree%20III/images/binarytree.png" style="width: 200px; height: 190px;" />
<pre>
<strong>Input:</strong> root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
<strong>Output:</strong> 5
<strong>Explanation:</strong> The LCA of nodes 5 and 4 is 5 since a node can be a descendant of itself according to the LCA definition.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = [1,2], p = 1, q = 2
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[2, 10<sup>5</sup>]</code>.</li>
	<li><code>-10<sup>9</sup> &lt;= Node.val &lt;= 10<sup>9</sup></code></li>
	<li>All <code>Node.val</code> are <strong>unique</strong>.</li>
	<li><code>p != q</code></li>
	<li><code>p</code> and <code>q</code> exist in the tree.</li>
</ul>


```

## canonical_solution（原始字段）

```python
"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""


class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        a, b = p, q
        while a != b:
            a = a.parent if a.parent else q
            b = b.parent if b.parent else p
        return a

```

## test_case（原始字段）

```python
assert solution.twoSum([55, 98, 59, 97, 39, 14, 37], 114) == [0, 2]
assert solution.twoSum([23, 74, 1, 91, 10], 165) == [1, 3]
assert solution.twoSum([75, 2, 72, 39, 92, 8], 77) == [0, 1]
assert solution.twoSum([58, 9, 81, 26, 12, 91, 57], 21) == [1, 4]
assert solution.twoSum([30, 2, 12, 89, 58, 54, 66, 60, 73], 155) == [3, 6]
assert solution.twoSum([38, 52, 80, 22, 46, 8, 71, 43, 45, 31], 46) == [0, 5]
assert solution.twoSum([19, 24, 62, 46, 63, 49, 65, 58, 29], 87) == [1, 4]
assert solution.twoSum([79, 67, 88, 52, 39, 82, 57, 16, 18, 5], 98) == [5, 7]
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def twoSum(self, nums, target):
        hashtable = dict()
        for i, num in enumerate(nums):
            if target - num in hashtable:
                return [hashtable[target - num], i]
            hashtable[nums[i]] = i
        return []

def generate_test_case():
    # Generate random numbers list
    nums = random.sample(range(1, 101), random.randint(2, 10))
    
    # Generate a random target sum
    target = random.randint(1, 201)

    # Calculate the expected result using the provided Solution class
    solution = Solution()
    expected_result = solution.twoSum(nums, target)

    return nums, target, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        nums, target, expected_result = generate_test_case()
        solution = Solution()
        assert solution.twoSum(nums, target) == expected_result
        if len(expected_result) != 0:
            test_case_generator_results.append(f"assert solution.twoSum({nums}, {target}) == {expected_result}") 

    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)
    print(test_case_generator_results)

```
