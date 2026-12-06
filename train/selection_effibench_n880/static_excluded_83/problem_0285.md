# 285 — Inorder Successor in BST

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["inorderSuccessor"]}`
- 检查结论：原始 test_case 在第 1 行、第 34 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 97) == <__main__.TreeNode object at 0x7f44338acd50>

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

Given the `root` of a binary search tree and a node `p` in it, return *the in-order successor of that node in the BST*. If the given node has no in-order successor in the tree, return `null`.


The successor of a node `p` is the node with the smallest key greater than `p.val`.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0285.Inorder%20Successor%20in%20BST/images/285_example_1.png)

```

**Input:** root = [2,1,3], p = 1
**Output:** 2
**Explanation:** 1's in-order successor node is 2. Note that both p and the return value is of TreeNode type.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0285.Inorder%20Successor%20in%20BST/images/285_example_2.png)

```

**Input:** root = [5,3,6,2,4,null,null,1], p = 6
**Output:** null
**Explanation:** There is no in-order successor of the current node, so the answer is null.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 104]`.
* `-105 <= Node.val <= 105`
* All Nodes will have unique values.



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary search tree and a node <code>p</code> in it, return <em>the in-order successor of that node in the BST</em>. If the given node has no in-order successor in the tree, return <code>null</code>.</p>

<p>The successor of a node <code>p</code> is the node with the smallest key greater than <code>p.val</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0285.Inorder%20Successor%20in%20BST/images/285_example_1.png" style="width: 122px; height: 117px;" />
<pre>
<strong>Input:</strong> root = [2,1,3], p = 1
<strong>Output:</strong> 2
<strong>Explanation:</strong> 1&#39;s in-order successor node is 2. Note that both p and the return value is of TreeNode type.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0285.Inorder%20Successor%20in%20BST/images/285_example_2.png" style="width: 246px; height: 229px;" />
<pre>
<strong>Input:</strong> root = [5,3,6,2,4,null,null,1], p = 6
<strong>Output:</strong> null
<strong>Explanation:</strong> There is no in-order successor of the current node, so the answer is <code>null</code>.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 10<sup>4</sup>]</code>.</li>
	<li><code>-10<sup>5</sup> &lt;= Node.val &lt;= 10<sup>5</sup></code></li>
	<li>All Nodes will have unique values.</li>
</ul>


```

## canonical_solution（原始字段）

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
        ans = None
        while root:
            if root.val > p.val:
                ans = root
                root = root.left
            else:
                root = root.right
        return ans

```

## test_case（原始字段）

```python
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 97) == <__main__.TreeNode object at 0x7f44338acd50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace10>, 61) == <__main__.TreeNode object at 0x7f44338aced0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 50) == <__main__.TreeNode object at 0x7f44338acdd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf10>, 8) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 58) == <__main__.TreeNode object at 0x7f44338ad010>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad1d0>, 77) == <__main__.TreeNode object at 0x7f44338ad190>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 78) == <__main__.TreeNode object at 0x7f44338ace50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad0d0>, 85) == <__main__.TreeNode object at 0x7f44338ace10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc90>, 70) == <__main__.TreeNode object at 0x7f44338ad010>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace50>, 35) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acfd0>, 23) == <__main__.TreeNode object at 0x7f44338acc90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf10>, 87) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acfd0>, 37) == <__main__.TreeNode object at 0x7f44338aced0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad050>, 69) == <__main__.TreeNode object at 0x7f44338acf10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acdd0>, 48) == <__main__.TreeNode object at 0x7f44338acdd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad110>, 59) == <__main__.TreeNode object at 0x7f44338ad050>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace90>, 61) == <__main__.TreeNode object at 0x7f44338ace90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 38) == <__main__.TreeNode object at 0x7f44338acfd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad0d0>, 32) == <__main__.TreeNode object at 0x7f44338ad1d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 73) == <__main__.TreeNode object at 0x7f44338ad110>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338accd0>, 53) == <__main__.TreeNode object at 0x7f44338accd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 16) == <__main__.TreeNode object at 0x7f44338ad150>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad190>, 31) == <__main__.TreeNode object at 0x7f44338ad190>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 52) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 99) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 52) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 56) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 97) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 43) == <__main__.TreeNode object at 0x7f44338acc10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 10) == <__main__.TreeNode object at 0x7f44338ad010>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 52) == <__main__.TreeNode object at 0x7f44338acc50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace10>, 73) == <__main__.TreeNode object at 0x7f44338acf50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 99) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc90>, 10) == <__main__.TreeNode object at 0x7f44338ad0d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 27) == <__main__.TreeNode object at 0x7f44338acfd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad1d0>, 29) == <__main__.TreeNode object at 0x7f44338ad1d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 29) == <__main__.TreeNode object at 0x7f44338acd10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace10>, 7) == <__main__.TreeNode object at 0x7f44338accd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 18) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acdd0>, 37) == <__main__.TreeNode object at 0x7f44338acdd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 68) == <__main__.TreeNode object at 0x7f44338ad0d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace10>, 89) == <__main__.TreeNode object at 0x7f44338ad090>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad190>, 70) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd10>, 62) == <__main__.TreeNode object at 0x7f44338accd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 70) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc90>, 49) == <__main__.TreeNode object at 0x7f44338acc90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 2) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 85) == <__main__.TreeNode object at 0x7f44338acd10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace90>, 7) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 60) == <__main__.TreeNode object at 0x7f44338acc90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acfd0>, 95) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 78) == <__main__.TreeNode object at 0x7f44338acbd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acfd0>, 36) == <__main__.TreeNode object at 0x7f44338acfd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad190>, 37) == <__main__.TreeNode object at 0x7f44338aced0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 73) == <__main__.TreeNode object at 0x7f44338acc10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 8) == <__main__.TreeNode object at 0x7f44338acc50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace10>, 75) == <__main__.TreeNode object at 0x7f44338ace50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd10>, 92) == <__main__.TreeNode object at 0x7f44338ad1d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338accd0>, 74) == <__main__.TreeNode object at 0x7f44338ad110>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 4) == <__main__.TreeNode object at 0x7f44338acf90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 89) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd10>, 57) == <__main__.TreeNode object at 0x7f44338ace90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338accd0>, 90) == <__main__.TreeNode object at 0x7f44338acc50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace50>, 91) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 15) == <__main__.TreeNode object at 0x7f44338accd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace50>, 64) == <__main__.TreeNode object at 0x7f44338acd10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad190>, 32) == <__main__.TreeNode object at 0x7f44338ad190>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ace90>, 10) == <__main__.TreeNode object at 0x7f44338ace50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 25) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 39) == <__main__.TreeNode object at 0x7f44338ad150>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 95) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acfd0>, 42) == <__main__.TreeNode object at 0x7f44338acfd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 3) == <__main__.TreeNode object at 0x7f44338acf50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf90>, 11) == <__main__.TreeNode object at 0x7f44338ace10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 18) == <__main__.TreeNode object at 0x7f44338acc50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338aced0>, 96) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad0d0>, 47) == <__main__.TreeNode object at 0x7f44338ad0d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338aced0>, 10) == <__main__.TreeNode object at 0x7f44338ace90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad010>, 9) == <__main__.TreeNode object at 0x7f44338acdd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad150>, 70) == <__main__.TreeNode object at 0x7f44338acd10>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 4) == <__main__.TreeNode object at 0x7f44338acf50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad090>, 27) == <__main__.TreeNode object at 0x7f44338ad1d0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acbd0>, 51) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad190>, 71) == <__main__.TreeNode object at 0x7f44338aced0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad010>, 71) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad090>, 31) == <__main__.TreeNode object at 0x7f44338ad190>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad010>, 68) == <__main__.TreeNode object at 0x7f44338ad010>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad1d0>, 98) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acd90>, 48) == <__main__.TreeNode object at 0x7f44338acd90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338aced0>, 25) == <__main__.TreeNode object at 0x7f44338acdd0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acf50>, 71) == <__main__.TreeNode object at 0x7f44338acf90>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad090>, 51) == <__main__.TreeNode object at 0x7f44338ad090>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 49) == <__main__.TreeNode object at 0x7f44338ad150>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 97) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 32) == <__main__.TreeNode object at 0x7f44338acf50>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 57) == None
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc50>, 81) == <__main__.TreeNode object at 0x7f44338ad150>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338acc10>, 34) == <__main__.TreeNode object at 0x7f44338aced0>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad110>, 30) == <__main__.TreeNode object at 0x7f44338ad110>
assert solution.inorderSuccessor(<__main__.TreeNode object at 0x7f44338ad0d0>, 37) == <__main__.TreeNode object at 0x7f44338ad0d0>
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
        ans = None
        while root:
            if root.val > p.val:
                ans = root
                root = root.left
            else:
                root = root.right
        return ans


def generate_test_case():
    solution = Solution()

    # Generate a binary search tree
    root = generate_bst()

    # Generate a random node value to search for its in-order successor
    p_val = random.randint(1, 100)

    # Create the node to search for its in-order successor
    p = TreeNode(p_val)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.inorderSuccessor(root, p)

    return root, p, expected_result


def generate_bst():
    # Generate a sorted list of unique values
    nums = sorted(random.sample(range(1, 101), random.randint(2, 10)))

    # Convert the list of values into a binary search tree
    return convert_to_bst(nums, 0, len(nums) - 1)


def convert_to_bst(nums, left, right):
    if left > right:
        return None
    mid = (left + right) // 2
    root = TreeNode(nums[mid])
    root.left = convert_to_bst(nums, left, mid - 1)
    root.right = convert_to_bst(nums, mid + 1, right)
    return root


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, p, expected_result = generate_test_case()
        solution = Solution()
        assert solution.inorderSuccessor(root, p) == expected_result
        print(f"assert solution.inorderSuccessor({root}, {p.val}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.inorderSuccessor({root}, {p.val}) == {expected_result}") 
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
