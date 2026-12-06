# 965 — Univalued Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["isUnivalTree"]}`
- 检查结论：原始 test_case 在第 1 行、第 30 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb926750>) == True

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

A binary tree is **uni-valued** if every node in the tree has the same value.


Given the `root` of a binary tree, return `true` *if the given tree is **uni-valued**, or* `false` *otherwise.*


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0965.Univalued%20Binary%20Tree/images/unival_bst_1.png)

```

**Input:** root = [1,1,1,1,1,null,1]
**Output:** true

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0965.Univalued%20Binary%20Tree/images/unival_bst_2.png)

```

**Input:** root = [2,2,2,5,2]
**Output:** false

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 100]`.
* `0 <= Node.val < 100`



````

## description（原始字段）

```html


<p>A binary tree is <strong>uni-valued</strong> if every node in the tree has the same value.</p>

<p>Given the <code>root</code> of a binary tree, return <code>true</code><em> if the given tree is <strong>uni-valued</strong>, or </em><code>false</code><em> otherwise.</em></p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0965.Univalued%20Binary%20Tree/images/unival_bst_1.png" style="width: 265px; height: 172px;" />
<pre>
<strong>Input:</strong> root = [1,1,1,1,1,null,1]
<strong>Output:</strong> true
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0965.Univalued%20Binary%20Tree/images/unival_bst_2.png" style="width: 198px; height: 169px;" />
<pre>
<strong>Input:</strong> root = [2,2,2,5,2]
<strong>Output:</strong> false
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 100]</code>.</li>
	<li><code>0 &lt;= Node.val &lt; 100</code></li>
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
    def isUnivalTree(self, root: TreeNode) -> bool:
        def dfs(node):
            if node is None:
                return True
            return node.val == root.val and dfs(node.left) and dfs(node.right)

        return dfs(root)

```

## test_case（原始字段）

```python
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb926750>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d150>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d290>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d350>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26ebbb4c50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d290>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d650>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d7d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94da10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94db90>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ddd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ded0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e2d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e5d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e710>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e990>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94eb50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ec50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ee10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94efd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f1d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f310>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f6d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f950>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fa50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fc10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fe10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958090>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958190>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958310>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958590>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958750>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958890>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958a50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958c90>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958dd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26ebbdb490>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959350>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959490>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959610>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ffd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fc10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fad0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26ebbdb4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94fa50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f5d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f3d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94f1d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ee90>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ed90>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ecd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e8d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e850>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e710>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eba6b750>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e5d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e390>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ded0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94e0d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94ddd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94da10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94dad0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d650>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d4d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d090>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb94d110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb926b50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959490>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959290>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959190>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959110>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958e50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958c10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958950>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958b90>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958750>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958590>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb9583d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958310>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb958090>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb9598d0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959b50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959c50>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959ed0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb959fd0>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95a190>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95a350>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95a510>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95a650>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95a810>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26eb95aa10>) == True
assert solution.isUnivalTree(<__main__.generate_tree.<locals>.TreeNode object at 0x7f26ebbb4c50>) == True
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def isUnivalTree(self, root):
        def dfs(node):
            if node is None:
                return True
            return node.val == root.val and dfs(node.left) and dfs(node.right)

        return dfs(root)

def generate_test_case():
    solution = Solution()
    
    # Generate random tree
    tree = generate_tree()

    # Calculate the expected result using the provided Solution class
    expected_result = solution.isUnivalTree(tree)

    return tree, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for _ in range(num_tests):
        tree, expected_result = generate_test_case()
        solution = Solution()
        assert solution.isUnivalTree(tree) == expected_result
        print(f"assert solution.isUnivalTree({tree}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.isUnivalTree({tree}) == {expected_result}")
    return test_case_generator_results

def generate_tree():
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right
    
    def build_tree(nodes):
        if not nodes:
            return None
        node_values = nodes
        queue = [TreeNode(node_values[0])]
        i = 1
        while queue and i < len(node_values):
            current_node = queue.pop(0)
            if node_values[i] is not None:
                left_node = TreeNode(node_values[i])
                current_node.left = left_node
                queue.append(left_node)
            i += 1
            if i < len(node_values) and node_values[i] is not None:
                right_node = TreeNode(node_values[i])
                current_node.right = right_node
                queue.append(right_node)
            i += 1
        return queue[0]
    
    # Generate random node values
    node_values = random.choices(range(100), k=random.randint(1, 10))
    
    # Build the tree from the random node values
    tree = build_tree(node_values)
    
    return tree

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
