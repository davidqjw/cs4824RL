# 1315 — Sum of Nodes with Even

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["sumEvenGrandparent"]}`
- 检查结论：原始 test_case 在第 1 行、第 36 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65788e3450>) == 0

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

Given the `root` of a binary tree, return *the sum of values of nodes with an **even-valued grandparent***. If there are no nodes with an **even-valued grandparent**, return `0`.


A **grandparent** of a node is the parent of its parent if it exists.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1300-1399/1315.Sum%20of%20Nodes%20with%20Even-Valued%20Grandparent/images/even1-tree.jpg)

```

**Input:** root = [6,7,8,2,7,1,3,9,null,1,4,null,null,null,5]
**Output:** 18
**Explanation:** The red nodes are the nodes with even-value grandparent while the blue nodes are the even-value grandparents.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1300-1399/1315.Sum%20of%20Nodes%20with%20Even-Valued%20Grandparent/images/even2-tree.jpg)

```

**Input:** root = [1]
**Output:** 0

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 104]`.
* `1 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the sum of values of nodes with an <strong>even-valued grandparent</strong></em>. If there are no nodes with an <strong>even-valued grandparent</strong>, return <code>0</code>.</p>

<p>A <strong>grandparent</strong> of a node is the parent of its parent if it exists.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1300-1399/1315.Sum%20of%20Nodes%20with%20Even-Valued%20Grandparent/images/even1-tree.jpg" style="width: 504px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [6,7,8,2,7,1,3,9,null,1,4,null,null,null,5]
<strong>Output:</strong> 18
<strong>Explanation:</strong> The red nodes are the nodes with even-value grandparent while the blue nodes are the even-value grandparents.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1300-1399/1315.Sum%20of%20Nodes%20with%20Even-Valued%20Grandparent/images/even2-tree.jpg" style="width: 64px; height: 65px;" />
<pre>
<strong>Input:</strong> root = [1]
<strong>Output:</strong> 0
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 10<sup>4</sup>]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 100</code></li>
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
    def sumEvenGrandparent(self, root: TreeNode) -> int:
        self.res = 0

        def dfs(g, p):
            if p is None:
                return
            if g.val % 2 == 0:
                if p.left:
                    self.res += p.left.val
                if p.right:
                    self.res += p.right.val
            dfs(p, p.left)
            dfs(p, p.right)

        dfs(root, root.left)
        dfs(root, root.right)
        return self.res

```

## test_case（原始字段）

```python
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65788e3450>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940e50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657891a9d0>) == 61
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940fd0>) == 78
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657891a5d0>) == 14
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941050>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940d90>) == 271
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940f90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657891a5d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657891a990>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940e90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941050>) == 244
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940f10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940e50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578940ed0>) == 198
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941210>) == 58
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941150>) == 190
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789411d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789414d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941690>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941610>) == 52
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941750>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789419d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941a90>) == 117
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941790>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941b50>) == 255
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941c10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941d90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941f90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941d50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941e90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578941b90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942210>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942350>) == 85
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789423d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942550>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789424d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942750>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942810>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942a10>) == 94
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942bd0>) == 272
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789429d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942cd0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942790>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942d50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942e50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943090>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942f50>) == 218
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943250>) == 233
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943490>) == 135
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943590>) == 97
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943690>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943810>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789436d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943910>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943410>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943b10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943c50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943b50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943c90>) == 78
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943ed0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943a50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943f10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c210>) == 157
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c110>) == 276
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c3d0>) == 144
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c650>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c750>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c610>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c450>) == 288
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894ca50>) == 42
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c950>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894cc50>) == 25
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894cb10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894cc10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894cd90>) == 57
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894cf10>) == 109
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894c910>) == 220
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657894d090>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65788e3450>) == 86
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943a50>) == 124
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f657891a990>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943a50>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943d90>) == 250
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943790>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943c50>) == 160
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943a90>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943a10>) == 89
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943690>) == 134
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943710>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789433d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942fd0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943590>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789430d0>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943b10>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942f90>) == 145
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943090>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f65789429d0>) == 211
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578943010>) == 0
assert solution.sumEvenGrandparent(<__main__.TreeNode object at 0x7f6578942bd0>) == 0
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def sumEvenGrandparent(self, root):
        self.res = 0

        def dfs(g, p):
            if p is None:
                return
            if g.val % 2 == 0:
                if p.left:
                    self.res += p.left.val
                if p.right:
                    self.res += p.right.val
            dfs(p, p.left)
            dfs(p, p.right)

        dfs(root, root.left)
        dfs(root, root.right)
        return self.res


def generate_test_case():
    solution = Solution()

    # Generate random binary tree
    nums = random.sample(range(1, 101), random.randint(1, 10))
    root = TreeNode(nums[0])
    nums = nums[1:]
    queue = [root]
    i = 0
    while queue:
        node = queue.pop(0)
        if i < len(nums):
            node.left = TreeNode(nums[i])
            queue.append(node.left)
            i += 1
        if i < len(nums):
            node.right = TreeNode(nums[i])
            queue.append(node.right)
            i += 1

    # Calculate the expected result using the provided Solution class
    expected_result = solution.sumEvenGrandparent(root)

    return root, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.sumEvenGrandparent(root) == expected_result
        print(f"assert solution.sumEvenGrandparent({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.sumEvenGrandparent({root}) == {expected_result}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
