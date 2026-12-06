# 101 — Symmetric Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["isSymmetric"]}`
- 检查结论：原始 test_case 在第 1 行、第 29 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False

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

Given the `root` of a binary tree, *check whether it is a mirror of itself* (i.e., symmetric around its center).


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0101.Symmetric%20Tree/images/symtree1.jpg)

```

**Input:** root = [1,2,2,3,4,4,3]
**Output:** true

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0101.Symmetric%20Tree/images/symtree2.jpg)

```

**Input:** root = [1,2,2,null,3,null,3]
**Output:** false

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 1000]`.
* `-100 <= Node.val <= 100`


 


**Follow up:** Could you solve it both recursively and iteratively?


````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, <em>check whether it is a mirror of itself</em> (i.e., symmetric around its center).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0101.Symmetric%20Tree/images/symtree1.jpg" style="width: 354px; height: 291px;" />
<pre>
<strong>Input:</strong> root = [1,2,2,3,4,4,3]
<strong>Output:</strong> true
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0101.Symmetric%20Tree/images/symtree2.jpg" style="width: 308px; height: 258px;" />
<pre>
<strong>Input:</strong> root = [1,2,2,null,3,null,3]
<strong>Output:</strong> false
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 1000]</code>.</li>
	<li><code>-100 &lt;= Node.val &lt;= 100</code></li>
</ul>

<p>&nbsp;</p>
<strong>Follow up:</strong> Could you solve it both recursively and iteratively?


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
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def dfs(root1, root2):
            if root1 is None and root2 is None:
                return True
            if root1 is None or root2 is None or root1.val != root2.val:
                return False
            return dfs(root1.left, root2.right) and dfs(root1.right, root2.left)

        return dfs(root, root)

```

## test_case（原始字段）

```python
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410f10>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410f90>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410dd0>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410dd0>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410dd0>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410dd0>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410e90>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410d90>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d410d90>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3b3410>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d411150>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d411150>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d411150>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea950>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == True
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea990>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d542750>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea590>) == False
assert solution.isSymmetric(<__main__.TreeNode object at 0x7f4e0d3ea550>) == False
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def isSymmetric(self, root):
        def dfs(root1, root2):
            if root1 is None and root2 is None:
                return True
            if root1 is None or root2 is None or root1.val != root2.val:
                return False
            return dfs(root1.left, root2.right) and dfs(root1.right, root2.left)

        return dfs(root, root)

def generate_test_case():
    solution = Solution()
    
    # Generate a binary tree
    def generate_tree(vals):
        if len(vals) == 0:
            return None
        nodes = [None if val is None else TreeNode(val) for val in vals]
        for i in range(len(vals)):
            if nodes[i] is not None:
                if 2*i+1 < len(vals):
                    nodes[i].left = nodes[2*i+1]
                if 2*i+2 < len(vals):
                    nodes[i].right = nodes[2*i+2]
        return nodes[0]

    # Generate the values for the binary tree nodes
    vals = []
    for _ in range(random.randint(1, 11)):
        vals.append(random.randint(-100, 100))
    tree = generate_tree(vals)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.isSymmetric(tree)

    return tree, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        tree, expected_result = generate_test_case()
        solution = Solution()
        assert solution.isSymmetric(tree) == expected_result
        print(f"assert solution.isSymmetric({tree}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.isSymmetric({tree}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
