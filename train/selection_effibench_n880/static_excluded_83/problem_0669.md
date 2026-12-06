# 669 — Trim a Binary Search Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["trimBST"]}`
- 检查结论：原始 test_case 在第 2 行、第 41 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.trimBST(root, 6, 31) == <__main__.TreeNode object at 0x7fefeceb4fd0>

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax (effibench_tests.py, line 2)"
}
```

## markdown_description（原始字段）

````markdown

Given the `root` of a binary search tree and the lowest and highest boundaries as `low` and `high`, trim the tree so that all its elements lies in `[low, high]`. Trimming the tree should **not** change the relative structure of the elements that will remain in the tree (i.e., any node's descendant should remain a descendant). It can be proven that there is a **unique answer**.


Return *the root of the trimmed binary search tree*. Note that the root may change depending on the given bounds.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0669.Trim%20a%20Binary%20Search%20Tree/images/trim1.jpg)

```

**Input:** root = [1,0,2], low = 1, high = 2
**Output:** [1,null,2]

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0669.Trim%20a%20Binary%20Search%20Tree/images/trim2.jpg)

```

**Input:** root = [3,0,4,null,2,null,null,1], low = 1, high = 3
**Output:** [3,2,null,1]

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 104]`.
* `0 <= Node.val <= 104`
* The value of each node in the tree is **unique**.
* `root` is guaranteed to be a valid binary search tree.
* `0 <= low <= high <= 104`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary search tree and the lowest and highest boundaries as <code>low</code> and <code>high</code>, trim the tree so that all its elements lies in <code>[low, high]</code>. Trimming the tree should <strong>not</strong> change the relative structure of the elements that will remain in the tree (i.e., any node&#39;s descendant should remain a descendant). It can be proven that there is a <strong>unique answer</strong>.</p>

<p>Return <em>the root of the trimmed binary search tree</em>. Note that the root may change depending on the given bounds.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0669.Trim%20a%20Binary%20Search%20Tree/images/trim1.jpg" style="width: 450px; height: 126px;" />
<pre>
<strong>Input:</strong> root = [1,0,2], low = 1, high = 2
<strong>Output:</strong> [1,null,2]
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0600-0699/0669.Trim%20a%20Binary%20Search%20Tree/images/trim2.jpg" style="width: 450px; height: 277px;" />
<pre>
<strong>Input:</strong> root = [3,0,4,null,2,null,null,1], low = 1, high = 3
<strong>Output:</strong> [3,2,null,1]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 10<sup>4</sup>]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 10<sup>4</sup></code></li>
	<li>The value of each node in the tree is <strong>unique</strong>.</li>
	<li><code>root</code> is guaranteed to be a valid binary search tree.</li>
	<li><code>0 &lt;= low &lt;= high &lt;= 10<sup>4</sup></code></li>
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
    def trimBST(
        self, root: Optional[TreeNode], low: int, high: int
    ) -> Optional[TreeNode]:
        def dfs(root):
            if root is None:
                return root
            if root.val > high:
                return dfs(root.left)
            if root.val < low:
                return dfs(root.right)
            root.left = dfs(root.left)
            root.right = dfs(root.right)
            return root

        return dfs(root)

```

## test_case（原始字段）

```python
assert solution.trimBST(root, 41, 47) == None
assert solution.trimBST(root, 6, 31) == <__main__.TreeNode object at 0x7fefeceb4fd0>
assert solution.trimBST(root, 1, 20) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 83, 91) == None
assert solution.trimBST(root, 30, 76) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 24, 96) == <__main__.TreeNode object at 0x7fefeceb5090>
assert solution.trimBST(root, 100, 100) == None
assert solution.trimBST(root, 45, 64) == <__main__.TreeNode object at 0x7fefeceb4f50>
assert solution.trimBST(root, 29, 64) == <__main__.TreeNode object at 0x7fefeceb5150>
assert solution.trimBST(root, 27, 68) == <__main__.TreeNode object at 0x7fefeceb4f10>
assert solution.trimBST(root, 62, 63) == None
assert solution.trimBST(root, 29, 76) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 68, 74) == <__main__.TreeNode object at 0x7fefeceb5010>
assert solution.trimBST(root, 20, 51) == <__main__.TreeNode object at 0x7fefeceb4fd0>
assert solution.trimBST(root, 88, 97) == <__main__.TreeNode object at 0x7fefeceb4e50>
assert solution.trimBST(root, 19, 26) == None
assert solution.trimBST(root, 36, 57) == None
assert solution.trimBST(root, 54, 100) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 71, 80) == None
assert solution.trimBST(root, 10, 23) == <__main__.TreeNode object at 0x7fefeceb5010>
assert solution.trimBST(root, 43, 65) == <__main__.TreeNode object at 0x7fefeceb5150>
assert solution.trimBST(root, 99, 99) == None
assert solution.trimBST(root, 77, 100) == None
assert solution.trimBST(root, 29, 74) == <__main__.TreeNode object at 0x7fefeceb4f90>
assert solution.trimBST(root, 95, 95) == None
assert solution.trimBST(root, 11, 29) == None
assert solution.trimBST(root, 80, 98) == <__main__.TreeNode object at 0x7fefeceb4e10>
assert solution.trimBST(root, 17, 20) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 44, 51) == <__main__.TreeNode object at 0x7fefeceb4e10>
assert solution.trimBST(root, 46, 61) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 89, 93) == None
assert solution.trimBST(root, 4, 14) == None
assert solution.trimBST(root, 25, 28) == <__main__.TreeNode object at 0x7fefeceb4e50>
assert solution.trimBST(root, 46, 66) == None
assert solution.trimBST(root, 88, 95) == <__main__.TreeNode object at 0x7fefeceb53d0>
assert solution.trimBST(root, 54, 62) == <__main__.TreeNode object at 0x7fefeceb5090>
assert solution.trimBST(root, 7, 73) == <__main__.TreeNode object at 0x7fefeceb53d0>
assert solution.trimBST(root, 59, 90) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 65, 88) == <__main__.TreeNode object at 0x7fefeceb4e50>
assert solution.trimBST(root, 52, 69) == <__main__.TreeNode object at 0x7fefeceb4e90>
assert solution.trimBST(root, 31, 61) == None
assert solution.trimBST(root, 88, 95) == <__main__.TreeNode object at 0x7fefeceb5010>
assert solution.trimBST(root, 25, 61) == <__main__.TreeNode object at 0x7fefeceb5510>
assert solution.trimBST(root, 15, 23) == <__main__.TreeNode object at 0x7fefeceb5690>
assert solution.trimBST(root, 73, 73) == None
assert solution.trimBST(root, 48, 68) == None
assert solution.trimBST(root, 28, 79) == <__main__.TreeNode object at 0x7fefeceb5510>
assert solution.trimBST(root, 33, 91) == <__main__.TreeNode object at 0x7fefeceb5010>
assert solution.trimBST(root, 87, 99) == None
assert solution.trimBST(root, 91, 98) == <__main__.TreeNode object at 0x7fefeceb5610>
assert solution.trimBST(root, 42, 97) == <__main__.TreeNode object at 0x7fefeceb4f10>
assert solution.trimBST(root, 22, 54) == <__main__.TreeNode object at 0x7fefeceb4e10>
assert solution.trimBST(root, 86, 98) == None
assert solution.trimBST(root, 69, 69) == None
assert solution.trimBST(root, 60, 91) == <__main__.TreeNode object at 0x7fefeceb4f10>
assert solution.trimBST(root, 73, 92) == <__main__.TreeNode object at 0x7fefeceb5610>
assert solution.trimBST(root, 29, 99) == <__main__.TreeNode object at 0x7fefeceb4f10>
assert solution.trimBST(root, 46, 50) == <__main__.TreeNode object at 0x7fefeceb5950>
assert solution.trimBST(root, 51, 82) == <__main__.TreeNode object at 0x7fefeceb4f10>
assert solution.trimBST(root, 59, 83) == <__main__.TreeNode object at 0x7fefeceb5990>
assert solution.trimBST(root, 50, 93) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 42, 45) == None
assert solution.trimBST(root, 9, 41) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 19, 40) == None
assert solution.trimBST(root, 99, 99) == <__main__.TreeNode object at 0x7fefeceb5950>
assert solution.trimBST(root, 99, 100) == None
assert solution.trimBST(root, 73, 87) == None
assert solution.trimBST(root, 56, 57) == None
assert solution.trimBST(root, 74, 97) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 22, 42) == <__main__.TreeNode object at 0x7fefeceb5b50>
assert solution.trimBST(root, 85, 91) == None
assert solution.trimBST(root, 76, 82) == None
assert solution.trimBST(root, 43, 90) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 97, 97) == None
assert solution.trimBST(root, 59, 88) == None
assert solution.trimBST(root, 19, 52) == None
assert solution.trimBST(root, 64, 73) == <__main__.TreeNode object at 0x7fefeceb5610>
assert solution.trimBST(root, 28, 98) == <__main__.TreeNode object at 0x7fefeceb5b50>
assert solution.trimBST(root, 91, 94) == None
assert solution.trimBST(root, 63, 91) == None
assert solution.trimBST(root, 53, 68) == <__main__.TreeNode object at 0x7fefeceb5610>
assert solution.trimBST(root, 1, 28) == <__main__.TreeNode object at 0x7fefeceb5790>
assert solution.trimBST(root, 34, 68) == None
assert solution.trimBST(root, 96, 99) == None
assert solution.trimBST(root, 31, 89) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 92, 96) == None
assert solution.trimBST(root, 34, 51) == <__main__.TreeNode object at 0x7fefeceb5b10>
assert solution.trimBST(root, 94, 97) == None
assert solution.trimBST(root, 83, 83) == None
assert solution.trimBST(root, 18, 32) == <__main__.TreeNode object at 0x7fefeceb61d0>
assert solution.trimBST(root, 73, 81) == <__main__.TreeNode object at 0x7fefeceb6090>
assert solution.trimBST(root, 2, 3) == None
assert solution.trimBST(root, 20, 72) == <__main__.TreeNode object at 0x7fefeceb62d0>
assert solution.trimBST(root, 30, 67) == <__main__.TreeNode object at 0x7fefeceb61d0>
assert solution.trimBST(root, 64, 66) == None
assert solution.trimBST(root, 92, 95) == None
assert solution.trimBST(root, 21, 80) == <__main__.TreeNode object at 0x7fefeceb62d0>
assert solution.trimBST(root, 48, 81) == <__main__.TreeNode object at 0x7fefeceb61d0>
assert solution.trimBST(root, 88, 93) == None
assert solution.trimBST(root, 49, 82) == <__main__.TreeNode object at 0x7fefeceb61d0>
```

## test_case_generator（原始字段）

```python

import random

# Test case generator function
def generate_test_case():
    solution = Solution()
    
    # Generate the binary search tree
    root = generate_tree()
    
    # Generate the lower and upper boundaries
    low = random.randint(0, 100)
    high = random.randint(low, 100)
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.trimBST(root, low, high)

    return root, low, high, expected_result


# Helper function to generate a binary search tree
def generate_tree():
    # Generate a random list of values
    values = random.sample(range(0, 100), random.randint(1, 10))
    
    # Create the tree nodes using the values
    nodes = [TreeNode(val) for val in values]
    
    # Randomly connect the nodes to form a binary search tree
    root = None
    for i, node in enumerate(nodes):
        if i == 0:
            root = node
        else:
            curr_node = root
            while True:
                if node.val <= curr_node.val:
                    if curr_node.left is None:
                        curr_node.left = node
                        break
                    else:
                        curr_node = curr_node.left
                else:
                    if curr_node.right is None:
                        curr_node.right = node
                        break
                    else:
                        curr_node = curr_node.right

    return root


# Testing the generated test cases
def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for _ in range(num_tests):
        root, low, high, expected_result = generate_test_case()
        
        # Format the test case for assert statement
        test_case = f"assert solution.trimBST(root, {low}, {high}) == {expected_result}"
        test_case_generator_results.append(test_case)
    
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)
    print(test_case_generator_results)

```
