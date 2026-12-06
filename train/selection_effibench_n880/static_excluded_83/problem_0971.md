# 971 — Flip Binary Tree To Match Preorder Traversal

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["flipMatchVoyage"]}`
- 检查结论：原始 test_case 在第 1 行、第 33 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d0b10>, [2, 3, 1]) == []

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

You are given the `root` of a binary tree with `n` nodes, where each node is uniquely assigned a value from `1` to `n`. You are also given a sequence of `n` values `voyage`, which is the **desired** [**pre-order traversal**](https://en.wikipedia.org/wiki/Tree_traversal#Pre-order) of the binary tree.


Any node in the binary tree can be **flipped** by swapping its left and right subtrees. For example, flipping node 1 will have the following effect:


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/fliptree.jpg)
Flip the **smallest** number of nodes so that the **pre-order traversal** of the tree **matches** `voyage`.


Return *a list of the values of all **flipped** nodes. You may return the answer in **any order**. If it is **impossible** to flip the nodes in the tree to make the pre-order traversal match* `voyage`*, return the list* `[-1]`.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-01.png)

```

**Input:** root = [1,2], voyage = [2,1]
**Output:** [-1]
**Explanation:** It is impossible to flip the nodes such that the pre-order traversal matches voyage.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-02.png)

```

**Input:** root = [1,2,3], voyage = [1,3,2]
**Output:** [1]
**Explanation:** Flipping node 1 swaps nodes 2 and 3, so the pre-order traversal matches voyage.
```

**Example 3:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-02.png)

```

**Input:** root = [1,2,3], voyage = [1,2,3]
**Output:** []
**Explanation:** The tree's pre-order traversal already matches voyage, so no nodes need to be flipped.

```

 


**Constraints:**


* The number of nodes in the tree is `n`.
* `n == voyage.length`
* `1 <= n <= 100`
* `1 <= Node.val, voyage[i] <= n`
* All the values in the tree are **unique**.
* All the values in `voyage` are **unique**.



````

## description（原始字段）

```html


<p>You are given the <code>root</code> of a binary tree with <code>n</code> nodes, where each node is uniquely assigned a value from <code>1</code> to <code>n</code>. You are also given a sequence of <code>n</code> values <code>voyage</code>, which is the <strong>desired</strong> <a href="https://en.wikipedia.org/wiki/Tree_traversal#Pre-order" target="_blank"><strong>pre-order traversal</strong></a> of the binary tree.</p>

<p>Any node in the binary tree can be <strong>flipped</strong> by swapping its left and right subtrees. For example, flipping node 1 will have the following effect:</p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/fliptree.jpg" style="width: 400px; height: 187px;" />
<p>Flip the <strong>smallest</strong> number of nodes so that the <strong>pre-order traversal</strong> of the tree <strong>matches</strong> <code>voyage</code>.</p>

<p>Return <em>a list of the values of all <strong>flipped</strong> nodes. You may return the answer in <strong>any order</strong>. If it is <strong>impossible</strong> to flip the nodes in the tree to make the pre-order traversal match </em><code>voyage</code><em>, return the list </em><code>[-1]</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-01.png" style="width: 150px; height: 205px;" />
<pre>
<strong>Input:</strong> root = [1,2], voyage = [2,1]
<strong>Output:</strong> [-1]
<strong>Explanation:</strong> It is impossible to flip the nodes such that the pre-order traversal matches voyage.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-02.png" style="width: 150px; height: 142px;" />
<pre>
<strong>Input:</strong> root = [1,2,3], voyage = [1,3,2]
<strong>Output:</strong> [1]
<strong>Explanation:</strong> Flipping node 1 swaps nodes 2 and 3, so the pre-order traversal matches voyage.</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0971.Flip%20Binary%20Tree%20To%20Match%20Preorder%20Traversal/images/1219-02.png" style="width: 150px; height: 142px;" />
<pre>
<strong>Input:</strong> root = [1,2,3], voyage = [1,2,3]
<strong>Output:</strong> []
<strong>Explanation:</strong> The tree&#39;s pre-order traversal already matches voyage, so no nodes need to be flipped.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is <code>n</code>.</li>
	<li><code>n == voyage.length</code></li>
	<li><code>1 &lt;= n &lt;= 100</code></li>
	<li><code>1 &lt;= Node.val, voyage[i] &lt;= n</code></li>
	<li>All the values in the tree are <strong>unique</strong>.</li>
	<li>All the values in <code>voyage</code> are <strong>unique</strong>.</li>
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
    def flipMatchVoyage(self, root: Optional[TreeNode], voyage: List[int]) -> List[int]:
        def dfs(root):
            nonlocal i, ok
            if root is None or not ok:
                return
            if root.val != voyage[i]:
                ok = False
                return
            i += 1
            if root.left is None or root.left.val == voyage[i]:
                dfs(root.left)
                dfs(root.right)
            else:
                ans.append(root.val)
                dfs(root.right)
                dfs(root.left)

        ans = []
        i = 0
        ok = True
        dfs(root)
        return ans if ok else [-1]

```

## test_case（原始字段）

```python
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d0b10>, [2, 3, 1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d0d90>, [2, 1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1aa210>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d1210>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d1210>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d1590>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d1990>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d1950>, [1, 2]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d2210>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d2250>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d2d10>, [2, 1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d2910>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d2bd0>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d26d0>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d25d0>, [2, 1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d3010>, [1]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d3410>, [1, 2]) == []
assert solution.flipMatchVoyage(<__main__.TreeNode object at 0x7f1abc1d3490>, [2, 1, 3]) == []
```

## test_case_generator（原始字段）

```python

import random

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def flipMatchVoyage(self, root, voyage):
        def dfs(root):
            nonlocal i, ok
            if root is None or not ok:
                return
            if root.val != voyage[i]:
                ok = False
                return
            i += 1
            if root.left is None or root.left.val == voyage[i]:
                dfs(root.left)
                dfs(root.right)
            else:
                ans.append(root.val)
                dfs(root.right)
                dfs(root.left)

        ans = []
        i = 0
        ok = True
        dfs(root)
        return ans if ok else [-1]

def generate_test_case():
    solution = Solution()
    
    # Generate random tree with n nodes
    n = random.randint(1, 10)
    tree_nodes = list(range(1, n + 1))
    random.shuffle(tree_nodes)
    root = TreeNode(tree_nodes[0])
    stack = [root]
    for i in range(1, n):
        node = TreeNode(tree_nodes[i])
        parent = stack[-1]
        if parent.left is None:
            parent.left = node
        else:
            parent.right = node
            stack.pop()
        stack.append(node)
    
    # Generate voyage
    voyage = random.sample(tree_nodes, n)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.flipMatchVoyage(root, voyage)

    return root, voyage, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, voyage, expected_result = generate_test_case()
        solution = Solution()
        assert solution.flipMatchVoyage(root, voyage) == expected_result
        if expected_result != [-1]:
            print(f"assert solution.flipMatchVoyage({root}, {voyage}) == {expected_result}")
            test_case_generator_results.append(f"assert solution.flipMatchVoyage({root}, {voyage}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
