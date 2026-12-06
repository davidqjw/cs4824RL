# 1457 — Pseudo

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["pseudoPalindromicPaths"]}`
- 检查结论：原始 test_case 在第 1 行、第 40 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1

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

Given a binary tree where node values are digits from 1 to 9. A path in the binary tree is said to be **pseudo-palindromic** if at least one permutation of the node values in the path is a palindrome.


*Return the number of **pseudo-palindromic** paths going from the root node to leaf nodes.*


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1457.Pseudo-Palindromic%20Paths%20in%20a%20Binary%20Tree/images/palindromic_paths_1.png)



```

**Input:** root = [2,3,1,3,1,null,1]
**Output:** 2 
**Explanation:** The figure above represents the given binary tree. There are three paths going from the root node to leaf nodes: the red path [2,3,3], the green path [2,1,1], and the path [2,3,1]. Among these paths only red path and green path are pseudo-palindromic paths since the red path [2,3,3] can be rearranged in [3,2,3] (palindrome) and the green path [2,1,1] can be rearranged in [1,2,1] (palindrome).

```

**Example 2:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1457.Pseudo-Palindromic%20Paths%20in%20a%20Binary%20Tree/images/palindromic_paths_2.png)**



```

**Input:** root = [2,1,1,1,3,null,null,null,null,null,1]
**Output:** 1 
**Explanation:** The figure above represents the given binary tree. There are three paths going from the root node to leaf nodes: the green path [2,1,1], the path [2,1,3,1], and the path [2,1]. Among these paths only the green path is pseudo-palindromic since [2,1,1] can be rearranged in [1,2,1] (palindrome).

```

**Example 3:**



```

**Input:** root = [9]
**Output:** 1

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 105]`.
* `1 <= Node.val <= 9`



````

## description（原始字段）

```html


<p>Given a binary tree where node values are digits from 1 to 9. A path in the binary tree is said to be <strong>pseudo-palindromic</strong> if at least one permutation of the node values in the path is a palindrome.</p>

<p><em>Return the number of <strong>pseudo-palindromic</strong> paths going from the root node to leaf nodes.</em></p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<p><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1457.Pseudo-Palindromic%20Paths%20in%20a%20Binary%20Tree/images/palindromic_paths_1.png" style="width: 300px; height: 201px;" /></p>

<pre>
<strong>Input:</strong> root = [2,3,1,3,1,null,1]
<strong>Output:</strong> 2 
<strong>Explanation:</strong> The figure above represents the given binary tree. There are three paths going from the root node to leaf nodes: the red path [2,3,3], the green path [2,1,1], and the path [2,3,1]. Among these paths only red path and green path are pseudo-palindromic paths since the red path [2,3,3] can be rearranged in [3,2,3] (palindrome) and the green path [2,1,1] can be rearranged in [1,2,1] (palindrome).
</pre>

<p><strong class="example">Example 2:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1457.Pseudo-Palindromic%20Paths%20in%20a%20Binary%20Tree/images/palindromic_paths_2.png" style="width: 300px; height: 314px;" /></strong></p>

<pre>
<strong>Input:</strong> root = [2,1,1,1,3,null,null,null,null,null,1]
<strong>Output:</strong> 1 
<strong>Explanation:</strong> The figure above represents the given binary tree. There are three paths going from the root node to leaf nodes: the green path [2,1,1], the path [2,1,3,1], and the path [2,1]. Among these paths only the green path is pseudo-palindromic since [2,1,1] can be rearranged in [1,2,1] (palindrome).
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = [9]
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 10<sup>5</sup>]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 9</code></li>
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
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        def dfs(root: Optional[TreeNode], mask: int):
            if root is None:
                return 0
            mask ^= 1 << root.val
            if root.left is None and root.right is None:
                return int((mask & (mask - 1)) == 0)
            return dfs(root.left, mask) + dfs(root.right, mask)

        return dfs(root, 0)

```

## test_case（原始字段）

```python
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 2
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad0d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad350>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad3d0>) == 2
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad390>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad3d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad2d0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad310>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad210>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad2d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad310>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad250>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf50>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad110>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad350>) == 2
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad350>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf10>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad090>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf10>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad090>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf50>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad3d0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad1d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf50>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad3d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad110>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad150>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 2
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf50>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acfd0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19aced0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad110>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad450>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ace90>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad410>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad750>) == 2
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad350>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad710>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad750>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad710>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad750>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad550>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad050>) == 5
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad190>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad350>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19adb50>) == 3
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19acf50>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19adb10>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad010>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19adb50>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad290>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ae2d0>) == 1
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ad4d0>) == 0
assert solution.pseudoPalindromicPaths(<__main__.TreeNode object at 0x7faaa19ae290>) == 1
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        def dfs(root: Optional[TreeNode], mask: int):
            if root is None:
                return 0
            mask ^= 1 << root.val
            if root.left is None and root.right is None:
                return int((mask & (mask - 1)) == 0)
            return dfs(root.left, mask) + dfs(root.right, mask)

        return dfs(root, 0)

def generate_test_case():
    solution = Solution()
    
    # Generate the binary tree with random values
    def generate_tree(root, level):
        if level == 0:
            return None
        if random.randint(0, 1) == 0:
            return TreeNode(random.randint(1, 9))
        else:
            val = random.randint(1, 9)
            return TreeNode(val, generate_tree(None, level - 1), generate_tree(None, level - 1))

    root = generate_tree(None, random.randint(1, 10))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.pseudoPalindromicPaths(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.pseudoPalindromicPaths(root) == expected_result
        print(f"assert solution.pseudoPalindromicPaths({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.pseudoPalindromicPaths({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
