# 1123 — Lowest Common Ancestor of Deepest Leaves

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["lcaDeepestLeaves"]}`
- 检查结论：原始 test_case 在第 1 行、第 34 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07314310>) == <__main__.TreeNode object at 0x7f0c07314310>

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

Given the `root` of a binary tree, return *the lowest common ancestor of its deepest leaves*.


Recall that:


* The node of a binary tree is a leaf if and only if it has no children
* The depth of the root of the tree is `0`. if the depth of a node is `d`, the depth of each of its children is `d + 1`.
* The lowest common ancestor of a set `S` of nodes, is the node `A` with the largest depth such that every node in `S` is in the subtree with root `A`.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1100-1199/1123.Lowest%20Common%20Ancestor%20of%20Deepest%20Leaves/images/sketch1.png)

```

**Input:** root = [3,5,1,6,2,0,8,null,null,7,4]
**Output:** [2,7,4]
**Explanation:** We return the node with value 2, colored in yellow in the diagram.
The nodes coloured in blue are the deepest leaf-nodes of the tree.
Note that nodes 6, 0, and 8 are also leaf nodes, but the depth of them is 2, but the depth of nodes 7 and 4 is 3.
```

**Example 2:**



```

**Input:** root = [1]
**Output:** [1]
**Explanation:** The root is the deepest node in the tree, and it's the lca of itself.

```

**Example 3:**



```

**Input:** root = [0,1,3,null,2]
**Output:** [2]
**Explanation:** The deepest leaf node in the tree is 2, the lca of one node is itself.

```

 


**Constraints:**


* The number of nodes in the tree will be in the range `[1, 1000]`.
* `0 <= Node.val <= 1000`
* The values of the nodes in the tree are **unique**.


 


**Note:** This question is the same as 865: <https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/>



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the lowest common ancestor of its deepest leaves</em>.</p>

<p>Recall that:</p>

<ul>
	<li>The node of a binary tree is a leaf if and only if it has no children</li>
	<li>The depth of the root of the tree is <code>0</code>. if the depth of a node is <code>d</code>, the depth of each of its children is <code>d + 1</code>.</li>
	<li>The lowest common ancestor of a set <code>S</code> of nodes, is the node <code>A</code> with the largest depth such that every node in <code>S</code> is in the subtree with root <code>A</code>.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1100-1199/1123.Lowest%20Common%20Ancestor%20of%20Deepest%20Leaves/images/sketch1.png" style="width: 600px; height: 510px;" />
<pre>
<strong>Input:</strong> root = [3,5,1,6,2,0,8,null,null,7,4]
<strong>Output:</strong> [2,7,4]
<strong>Explanation:</strong> We return the node with value 2, colored in yellow in the diagram.
The nodes coloured in blue are the deepest leaf-nodes of the tree.
Note that nodes 6, 0, and 8 are also leaf nodes, but the depth of them is 2, but the depth of nodes 7 and 4 is 3.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [1]
<strong>Output:</strong> [1]
<strong>Explanation:</strong> The root is the deepest node in the tree, and it&#39;s the lca of itself.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = [0,1,3,null,2]
<strong>Output:</strong> [2]
<strong>Explanation:</strong> The deepest leaf node in the tree is 2, the lca of one node is itself.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree will be in the range <code>[1, 1000]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 1000</code></li>
	<li>The values of the nodes in the tree are <strong>unique</strong>.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Note:</strong> This question is the same as 865: <a href="https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/" target="_blank">https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/</a></p>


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
    def lcaDeepestLeaves(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(root):
            if root is None:
                return None, 0
            l, d1 = dfs(root.left)
            r, d2 = dfs(root.right)
            if d1 > d2:
                return l, d1 + 1
            if d1 < d2:
                return r, d2 + 1
            return root, d1 + 1

        return dfs(root)[0]

```

## test_case（原始字段）

```python
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07314310>) == <__main__.TreeNode object at 0x7f0c07314310>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07304d10>) == <__main__.TreeNode object at 0x7f0c07304d10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305410>) == <__main__.TreeNode object at 0x7f0c07305410>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073059d0>) == <__main__.TreeNode object at 0x7f0c073059d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305450>) == <__main__.TreeNode object at 0x7f0c07305450>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307150>) == <__main__.TreeNode object at 0x7f0c07307150>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730bad0>) == <__main__.TreeNode object at 0x7f0c0730bad0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307690>) == <__main__.TreeNode object at 0x7f0c07307690>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730bc10>) == <__main__.TreeNode object at 0x7f0c0730bc10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730b850>) == <__main__.TreeNode object at 0x7f0c0730b850>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07309c50>) == <__main__.TreeNode object at 0x7f0c07309c50>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07308950>) == <__main__.TreeNode object at 0x7f0c07308950>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07309010>) == <__main__.TreeNode object at 0x7f0c07309010>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307ad0>) == <__main__.TreeNode object at 0x7f0c07307ad0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306750>) == <__main__.TreeNode object at 0x7f0c07306750>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307190>) == <__main__.TreeNode object at 0x7f0c07307190>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07309f10>) == <__main__.TreeNode object at 0x7f0c07309f10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07308550>) == <__main__.TreeNode object at 0x7f0c07308550>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305750>) == <__main__.TreeNode object at 0x7f0c07305750>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07304f90>) == <__main__.TreeNode object at 0x7f0c07304f90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305350>) == <__main__.TreeNode object at 0x7f0c07305350>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307c50>) == <__main__.TreeNode object at 0x7f0c07307c50>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306ad0>) == <__main__.TreeNode object at 0x7f0c07306ad0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307ad0>) == <__main__.TreeNode object at 0x7f0c07307ad0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730c790>) == <__main__.TreeNode object at 0x7f0c0730c790>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07323e90>) == <__main__.TreeNode object at 0x7f0c07323e90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07322a10>) == <__main__.TreeNode object at 0x7f0c07322a10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07323790>) == <__main__.TreeNode object at 0x7f0c07323790>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07320dd0>) == <__main__.TreeNode object at 0x7f0c07320dd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073068d0>) == <__main__.TreeNode object at 0x7f0c073068d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306fd0>) == <__main__.TreeNode object at 0x7f0c07306fd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073094d0>) == <__main__.TreeNode object at 0x7f0c073094d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453bd0>) == <__main__.TreeNode object at 0x7f0c07453bd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07320310>) == <__main__.TreeNode object at 0x7f0c07320310>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306b90>) == <__main__.TreeNode object at 0x7f0c07306b90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07447210>) == <__main__.TreeNode object at 0x7f0c07447e90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073058d0>) == <__main__.TreeNode object at 0x7f0c073058d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07451210>) == <__main__.TreeNode object at 0x7f0c07451210>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07304d10>) == <__main__.TreeNode object at 0x7f0c07304d10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306150>) == <__main__.TreeNode object at 0x7f0c07306150>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07320410>) == <__main__.TreeNode object at 0x7f0c07320410>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07452850>) == <__main__.TreeNode object at 0x7f0c07452850>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306310>) == <__main__.TreeNode object at 0x7f0c07306310>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07465290>) == <__main__.TreeNode object at 0x7f0c07465290>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c072de8d0>) == <__main__.TreeNode object at 0x7f0c072de8d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07308e10>) == <__main__.TreeNode object at 0x7f0c07308e10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07464250>) == <__main__.TreeNode object at 0x7f0c07464250>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07452d50>) == <__main__.TreeNode object at 0x7f0c07452d50>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0723ba90>) == <__main__.TreeNode object at 0x7f0c0723ba90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307850>) == <__main__.TreeNode object at 0x7f0c07307850>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073072d0>) == <__main__.TreeNode object at 0x7f0c073072d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07240050>) == <__main__.TreeNode object at 0x7f0c07240050>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07315c10>) == <__main__.TreeNode object at 0x7f0c07315c10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305690>) == <__main__.TreeNode object at 0x7f0c07305690>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07464690>) == <__main__.TreeNode object at 0x7f0c07464690>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307e90>) == <__main__.TreeNode object at 0x7f0c07307e90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07322250>) == <__main__.TreeNode object at 0x7f0c07322250>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073206d0>) == <__main__.TreeNode object at 0x7f0c073206d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07320450>) == <__main__.TreeNode object at 0x7f0c07320450>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07464050>) == <__main__.TreeNode object at 0x7f0c07464050>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07467e90>) == <__main__.TreeNode object at 0x7f0c07467e90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0723bad0>) == <__main__.TreeNode object at 0x7f0c0723bad0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07452d50>) == <__main__.TreeNode object at 0x7f0c07452d50>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07239a10>) == <__main__.TreeNode object at 0x7f0c07239a10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07464450>) == <__main__.TreeNode object at 0x7f0c07464450>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07465210>) == <__main__.TreeNode object at 0x7f0c07465210>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453250>) == <__main__.TreeNode object at 0x7f0c07453250>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07450bd0>) == <__main__.TreeNode object at 0x7f0c07450bd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453310>) == <__main__.TreeNode object at 0x7f0c07453310>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07304dd0>) == <__main__.TreeNode object at 0x7f0c07304dd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c074469d0>) == <__main__.TreeNode object at 0x7f0c074469d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07465290>) == <__main__.TreeNode object at 0x7f0c07465290>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453150>) == <__main__.TreeNode object at 0x7f0c07453150>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453dd0>) == <__main__.TreeNode object at 0x7f0c07453dd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07464410>) == <__main__.TreeNode object at 0x7f0c07464410>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306550>) == <__main__.TreeNode object at 0x7f0c07306550>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07450ed0>) == <__main__.TreeNode object at 0x7f0c07450ed0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07453610>) == <__main__.TreeNode object at 0x7f0c07453610>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07447750>) == <__main__.TreeNode object at 0x7f0c07447750>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07305010>) == <__main__.TreeNode object at 0x7f0c07305010>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c074474d0>) == <__main__.TreeNode object at 0x7f0c074474d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306590>) == <__main__.TreeNode object at 0x7f0c07306590>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07306bd0>) == <__main__.TreeNode object at 0x7f0c07306bd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07309f90>) == <__main__.TreeNode object at 0x7f0c07309f90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730a310>) == <__main__.TreeNode object at 0x7f0c0730a310>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730aa10>) == <__main__.TreeNode object at 0x7f0c0730aa10>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07467210>) == <__main__.TreeNode object at 0x7f0c07467210>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07304cd0>) == <__main__.TreeNode object at 0x7f0c07304cd0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07452690>) == <__main__.TreeNode object at 0x7f0c07452690>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c074536d0>) == <__main__.TreeNode object at 0x7f0c074536d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c074474d0>) == <__main__.TreeNode object at 0x7f0c074474d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07465350>) == <__main__.TreeNode object at 0x7f0c07465350>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07452490>) == <__main__.TreeNode object at 0x7f0c07452490>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730bb90>) == <__main__.TreeNode object at 0x7f0c0730bb90>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c0730b450>) == <__main__.TreeNode object at 0x7f0c0730b450>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07465350>) == <__main__.TreeNode object at 0x7f0c07465350>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307550>) == <__main__.TreeNode object at 0x7f0c07307550>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c073239d0>) == <__main__.TreeNode object at 0x7f0c073239d0>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07447b50>) == <__main__.TreeNode object at 0x7f0c07447b50>
assert solution.lcaDeepestLeaves(<__main__.TreeNode object at 0x7f0c07307a90>) == <__main__.TreeNode object at 0x7f0c07307a90>
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def lcaDeepestLeaves(self, root):
        def dfs(root):
            if root is None:
                return None, 0
            l, d1 = dfs(root.left)
            r, d2 = dfs(root.right)
            if d1 > d2:
                return l, d1 + 1
            if d1 < d2:
                return r, d2 + 1
            return root, d1 + 1

        return dfs(root)[0]


def generate_test_case():
    solution = Solution()
    
    # Generate random binary tree nodes
    nodes = [TreeNode(val=random.randint(0, 1000)) for _ in range(random.randint(1, 1001))]
    
    # Generate random tree structure
    for i in range(len(nodes)):
        left_idx = i * 2 + 1
        right_idx = i * 2 + 2
        if left_idx < len(nodes):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(nodes):
            nodes[i].right = nodes[right_idx]
    
    # Select root node
    root = random.choice(nodes)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.lcaDeepestLeaves(root)

    return root, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for _ in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.lcaDeepestLeaves(root) == expected_result
        print(f"assert solution.lcaDeepestLeaves({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.lcaDeepestLeaves({root}) == {expected_result}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
