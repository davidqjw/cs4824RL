# 226 — Invert Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["invertTree"]}`
- 检查结论：原始 test_case 在第 1 行、第 28 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead090>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead090>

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

Given the `root` of a binary tree, invert the tree, and return *its root*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0226.Invert%20Binary%20Tree/images/invert1-tree.jpg)

```

**Input:** root = [4,2,7,1,3,6,9]
**Output:** [4,7,2,9,6,3,1]

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0226.Invert%20Binary%20Tree/images/invert2-tree.jpg)

```

**Input:** root = [2,1,3]
**Output:** [2,3,1]

```

**Example 3:**



```

**Input:** root = []
**Output:** []

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 100]`.
* `-100 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, invert the tree, and return <em>its root</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0226.Invert%20Binary%20Tree/images/invert1-tree.jpg" style="width: 500px; height: 165px;" />
<pre>
<strong>Input:</strong> root = [4,2,7,1,3,6,9]
<strong>Output:</strong> [4,7,2,9,6,3,1]
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0226.Invert%20Binary%20Tree/images/invert2-tree.jpg" style="width: 500px; height: 120px;" />
<pre>
<strong>Input:</strong> root = [2,1,3]
<strong>Output:</strong> [2,3,1]
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = []
<strong>Output:</strong> []
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 100]</code>.</li>
	<li><code>-100 &lt;= Node.val &lt;= 100</code></li>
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
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(root):
            if root is None:
                return
            root.left, root.right = root.right, root.left
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return root

```

## test_case（原始字段）

```python
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead090>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead090>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeade50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeade50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadcd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadcd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaedd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaedd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf990>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf990>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaffd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaffd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadc50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadc50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead3d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead3d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae290>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae290>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead890>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead890>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead190>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead190>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead950>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead950>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf490>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf490>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadb50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadb50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae410>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae410>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf990>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf990>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaed90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaed90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead3d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead3d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf1d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf1d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead350>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead350>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae810>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae810>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaee10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaee10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafd10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafd10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb88d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb88d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead810>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead810>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedfeb5d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedfeb5d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae1d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae1d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf5d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf5d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaecd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaecd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae590>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae590>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8f90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8f90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb92d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb92d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb96d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb96d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae7d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae7d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9550>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9550>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaee10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaee10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadd90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadd90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf6d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf6d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae290>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae290>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae910>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae910>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaed10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaed10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafa50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafa50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae050>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae050>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadb50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadb50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae010>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae010>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead910>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead910>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadf90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadf90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf310>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf310>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf590>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf590>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead310>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead310>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9490>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9490>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafb10>
assert solution.invertTree(None) == None
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb85d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb85d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead950>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead950>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9850>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9850>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeba590>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeba590>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaef10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaef10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9c10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9c10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafd10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafd10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb050>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb050>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadc50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeadc50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebaed0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebaed0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9690>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9690>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeba150>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeba150>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9050>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9050>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb350>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb350>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb87d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb87d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8e90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8e90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8dd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8dd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebac90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebac90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb190>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedebb190>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8a50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8a50>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9f90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9f90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9210>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb9210>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf310>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf310>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae490>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cee0fb4d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cee0fb4d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead6d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedead8d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf510>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf510>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaea90>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaea90>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf3d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf3d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaef10>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaef10>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae350>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeae350>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaefd0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf6d0>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeaf6d0>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8810>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeb8810>
assert solution.invertTree(<__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafa50>) == <__main__.generate_test_case.<locals>.generate_tree.<locals>.TreeNode object at 0x7f5cedeafa50>
```

## test_case_generator（原始字段）

```python

import random
# The test case generator function
def generate_test_case():
    solution = Solution()
    
    # Generate a binary tree randomly
    def generate_tree():
        # A class to represent a BST node
        class TreeNode:
            def __init__(self, val=0, left=None, right=None):
                self.val = val
                self.left = left
                self.right = right
        
        def insert(arr, root, i, n):
            # Base case for recursion
            if i < n:
                temp = TreeNode(arr[i])
                root = temp
        
                # Insert left child
                root.left = insert(arr, root.left, 2 * i + 1, n)
        
                # Insert right child
                root.right = insert(arr, root.right, 2 * i + 2, n)
        
            return root
        
        nums = random.sample(range(-100, 101), random.randint(0, 100))  # Generate an array of random numbers within the given range
        target = random.randint(-100, 101)  # Generate a random target value
        
        root = insert(nums, None, 0, len(nums))
        return root

    root = generate_tree()
    expected_result = solution.invertTree(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.invertTree(root) == expected_result
        test_case_generator_results.append(f"assert solution.invertTree({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
