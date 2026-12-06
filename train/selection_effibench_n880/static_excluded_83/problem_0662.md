# 662 — Maximum Width of Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["widthOfBinaryTree"]}`
- 检查结论：原始 test_case 在第 1 行、第 35 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 1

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

Given the `root` of a binary tree, return *the **maximum width** of the given tree*.


The **maximum width** of a tree is the maximum **width** among all levels.


The **width** of one level is defined as the length between the end-nodes (the leftmost and rightmost non-null nodes), where the null nodes between the end-nodes that would be present in a complete binary tree extending down to that level are also counted into the length calculation.


It is **guaranteed** that the answer will in the range of a **32-bit** signed integer.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/width1-tree.jpg)

```

**Input:** root = [1,3,2,5,3,null,9]
**Output:** 4
**Explanation:** The maximum width exists in the third level with length 4 (5,3,null,9).

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/maximum-width-of-binary-tree-v3.jpg)

```

**Input:** root = [1,3,2,5,null,null,9,6,null,7]
**Output:** 7
**Explanation:** The maximum width exists in the fourth level with length 7 (6,null,null,null,null,null,7).

```

**Example 3:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/width3-tree.jpg)

```

**Input:** root = [1,3,2,5]
**Output:** 2
**Explanation:** The maximum width exists in the second level with length 2 (3,2).

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 3000]`.
* `-100 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the <strong>maximum width</strong> of the given tree</em>.</p>

<p>The <strong>maximum width</strong> of a tree is the maximum <strong>width</strong> among all levels.</p>

<p>The <strong>width</strong> of one level is defined as the length between the end-nodes (the leftmost and rightmost non-null nodes), where the null nodes between the end-nodes that would be present in a complete binary tree extending down to that level are also counted into the length calculation.</p>

<p>It is <strong>guaranteed</strong> that the answer will in the range of a <strong>32-bit</strong> signed integer.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/width1-tree.jpg" style="width: 359px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [1,3,2,5,3,null,9]
<strong>Output:</strong> 4
<strong>Explanation:</strong> The maximum width exists in the third level with length 4 (5,3,null,9).
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/maximum-width-of-binary-tree-v3.jpg" style="width: 442px; height: 422px;" />
<pre>
<strong>Input:</strong> root = [1,3,2,5,null,null,9,6,null,7]
<strong>Output:</strong> 7
<strong>Explanation:</strong> The maximum width exists in the fourth level with length 7 (6,null,null,null,null,null,7).
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0662.Maximum%20Width%20of%20Binary%20Tree/images/width3-tree.jpg" style="width: 289px; height: 299px;" />
<pre>
<strong>Input:</strong> root = [1,3,2,5]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The maximum width exists in the second level with length 2 (3,2).
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 3000]</code>.</li>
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
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0
        q = deque([(root, 1)])
        while q:
            ans = max(ans, q[-1][1] - q[0][1] + 1)
            for _ in range(len(q)):
                root, i = q.popleft()
                if root.left:
                    q.append((root.left, i << 1))
                if root.right:
                    q.append((root.right, i << 1 | 1))
        return ans

```

## test_case（原始字段）

```python
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71010>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71010>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e50>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71010>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f50>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71010>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70ed0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70fd0>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71010>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f10>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70f90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70dd0>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71090>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e10>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70e90>) == 1
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f70d90>) == 2
assert solution.widthOfBinaryTree(<__main__.TreeNode object at 0x7feef4f71050>) == 2
```

## test_case_generator（原始字段）

```python

import random

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0
        q = deque([(root, 1)])
        while q:
            ans = max(ans, q[-1][1] - q[0][1] + 1)
            for _ in range(len(q)):
                root, i = q.popleft()
                if root.left:
                    q.append((root.left, i << 1))
                if root.right:
                    q.append((root.right, i << 1 | 1))
        return ans

def generate_test_case():
    solution = Solution()
    
    # Generate random tree with defined constraints
    # Randomly choose the number of tree nodes in the range [1, 5] (small test case)
    num_nodes = random.randint(1, 5)
    nodes = [TreeNode(val=random.randint(-100, 100)) for _ in range(num_nodes)]
    root = nodes[0]
    queue = deque([root])
    count = 1
    while queue:
        node = queue.popleft()
        if count < num_nodes:
            node.left = nodes[count]
            queue.append(node.left)
            count += 1
        if count < num_nodes:
            node.right = nodes[count]
            queue.append(node.right)
            count += 1
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.widthOfBinaryTree(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.widthOfBinaryTree(root) == expected_result
        test_case_generator_results.append(f"assert solution.widthOfBinaryTree({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
