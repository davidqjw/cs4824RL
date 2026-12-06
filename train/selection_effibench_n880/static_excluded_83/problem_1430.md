# 1430 — Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["isValidSequence"]}`
- 检查结论：原始 test_case 在第 1 行、第 33 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec895ef310>, [8, 3]) == False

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

Given a binary tree where each path going from the root to any leaf form a **valid sequence**, check if a given string is a **valid sequence** in such binary tree. 


We get the given string from the concatenation of an array of integers `arr` and the concatenation of all values of the nodes along a path results in a **sequence** in the given binary tree.


 


**Example 1:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_1.png)**



```

**Input:** root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,0,1]
**Output:** true
**Explanation:**The path 0 -> 1 -> 0 -> 1 is a valid sequence (green color in the figure). 
Other valid sequences are: 
0 -> 1 -> 1 -> 0 
0 -> 0 -> 0

```

**Example 2:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_2.png)**



```

**Input:** root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,0,1]
**Output:** false 
**Explanation:** The path 0 -> 0 -> 1 does not exist, therefore it is not even a sequence.

```

**Example 3:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_3.png)**



```

**Input:** root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,1]
**Output:** false
**Explanation:** The path 0 -> 1 -> 1 is a sequence, but it is not a valid sequence.

```

 


**Constraints:**


* `1 <= arr.length <= 5000`
* `0 <= arr[i] <= 9`
* Each node's value is between [0 - 9].



````

## description（原始字段）

```html


<p>Given a binary tree where each path going from the root to any leaf form a <strong>valid sequence</strong>, check if a given string&nbsp;is a <strong>valid sequence</strong> in such binary tree.&nbsp;</p>

<p>We get the given string from the concatenation of an array of integers <code>arr</code> and the concatenation of all&nbsp;values of the nodes along a path results in a <strong>sequence</strong> in the given binary tree.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_1.png" style="width: 333px; height: 250px;" /></strong></p>

<pre>
<strong>Input:</strong> root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,0,1]
<strong>Output:</strong> true
<strong>Explanation: 
</strong>The path 0 -&gt; 1 -&gt; 0 -&gt; 1 is a valid sequence (green color in the figure). 
Other valid sequences are: 
0 -&gt; 1 -&gt; 1 -&gt; 0 
0 -&gt; 0 -&gt; 0
</pre>

<p><strong class="example">Example 2:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_2.png" style="width: 333px; height: 250px;" /></strong></p>

<pre>
<strong>Input:</strong> root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,0,1]
<strong>Output:</strong> false 
<strong>Explanation:</strong> The path 0 -&gt; 0 -&gt; 1 does not exist, therefore it is not even a sequence.
</pre>

<p><strong class="example">Example 3:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1430.Check%20If%20a%20String%20Is%20a%20Valid%20Sequence%20from%20Root%20to%20Leaves%20Path%20in%20a%20Binary%20Tree/images/leetcode_testcase_3.png" style="width: 333px; height: 250px;" /></strong></p>

<pre>
<strong>Input:</strong> root = [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,1]
<strong>Output:</strong> false
<strong>Explanation: </strong>The path 0 -&gt; 1 -&gt; 1 is a sequence, but it is not a valid sequence.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= arr.length &lt;= 5000</code></li>
	<li><code>0 &lt;= arr[i] &lt;= 9</code></li>
	<li>Each node&#39;s value is between [0 - 9].</li>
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
    def isValidSequence(self, root: TreeNode, arr: List[int]) -> bool:
        def dfs(root, u):
            if root is None or root.val != arr[u]:
                return False
            if u == len(arr) - 1:
                return root.left is None and root.right is None
            return dfs(root.left, u + 1) or dfs(root.right, u + 1)

        return dfs(root, 0)

```

## test_case（原始字段）

```python
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec895ef310>, [8, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cc90>, [8, 3, 0, 6, 1, 6, 2, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89626850>, [6, 3, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89626450>, [5, 8, 3, 8, 3, 2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89626490>, [1, 6, 2, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cc90>, [8, 2, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89792610>, [1, 3, 3, 5, 6, 8, 7, 2, 2, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ced0>, [4, 4, 4, 2, 3, 5, 6, 2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ce10>, [2, 2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89792610>, [6, 7, 3, 6, 2, 5, 0, 5, 7, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ce10>, [7, 8, 5, 9, 2, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89626490>, [7, 1, 8, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cf90>, [8, 4, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec89792610>, [7, 4, 1, 3, 4, 2, 9, 9, 8, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cf90>, [3, 1, 3, 0, 8, 6, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cbd0>, [6, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d190>, [0, 7, 4, 2, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964cd90>, [6, 7, 7, 5, 2, 1, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d2d0>, [1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d110>, [5, 3, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d450>, [8, 3, 1, 6, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d210>, [7, 1, 0, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d390>, [0, 8, 3, 4, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d1d0>, [3, 0, 6, 0, 4, 5, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d650>, [1, 1, 8, 1, 6, 2, 8, 8, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d790>, [3, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d910>, [5, 4, 2, 9, 5, 6, 8, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964da90>, [2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964db50>, [1, 2, 3, 2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d8d0>, [7, 8, 5, 7, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964dc50>, [8, 6, 7, 4, 1, 7, 1, 8, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964dcd0>, [5, 9, 9, 3, 9, 0, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d990>, [9, 4, 8, 4, 9, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ddd0>, [1, 3, 6, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964dfd0>, [3, 7, 5, 0, 8, 1, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964dd90>, [3, 5, 8, 5, 3, 4, 2, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e150>, [0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e310>, [1, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e250>, [3, 0, 0, 8, 2, 1, 2, 3, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e0d0>, [2, 6, 4, 8, 8, 3, 1, 0, 5, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e010>, [5, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e590>, [5, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e710>, [7, 3, 1, 9, 3, 0, 6, 0, 7, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d5d0>, [3, 0, 2, 4, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e490>, [0, 9, 7, 0, 1, 3, 6, 8, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e090>, [0, 6, 8, 0, 1, 5, 9, 1, 2]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ea90>, [1, 3, 3, 2, 8, 2, 0, 8, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e650>, [4, 6, 0, 9, 8, 5, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e9d0>, [3, 7, 8, 6, 0, 6, 9, 2, 6, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e690>, [9, 8, 9, 9, 2, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ed50>, [4, 3, 6, 5, 4, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ea10>, [6, 1, 8, 0, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964eed0>, [8, 5, 4, 2, 0, 4, 1, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f010>, [6, 4, 6, 5, 9, 4, 9, 0, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f190>, [7, 2, 4, 1, 7, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f090>, [1, 2, 2, 5, 1, 9, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ec50>, [0, 1, 2, 6, 7, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f250>, [6, 5, 4, 4, 2, 4, 2, 7, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f390>, [1, 8, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f490>, [1, 9, 0, 0, 3, 6, 8, 0, 1, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964efd0>, [3, 0, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f610>, [8, 3, 9, 7, 4, 3, 9, 6, 1, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f810>, [2, 7, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f890>, [6, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f750>, [1, 0, 7, 6, 4, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f950>, [4, 9, 9, 0, 7, 6, 1, 8, 2, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f4d0>, [2, 5, 0, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f510>, [7, 2, 8, 3, 5, 7]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f410>, [9, 9, 2, 7, 1, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fbd0>, [2, 1, 8, 2, 7, 7, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fd50>, [4, 5, 2, 7, 5, 3, 2, 8, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fed0>, [5, 2, 7, 1, 6, 4, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ffd0>, [9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ff50>, [0, 1, 6, 0, 4, 8, 5, 1, 8]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c310>, [0, 6, 2, 2, 8, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fa50>, [7, 0, 5, 0, 9, 7, 2, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c490>, [0, 2, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c290>, [0, 2, 6, 7, 7, 4, 7, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c590>, [0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c510>, [8, 8, 5, 3, 3, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c710>, [2, 9]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c8d0>, [5, 4, 8, 8, 6, 6, 2, 6, 6, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c7d0>, [3, 2, 7, 9, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c190>, [5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965c850>, [9, 2, 6, 5, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965cb10>, [9, 5, 3, 7, 2, 1, 2, 2, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965ccd0>, [2, 7, 3, 4, 7, 3, 5, 8, 2, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8965cb90>, [4, 0, 7, 8, 4, 2, 4, 3, 2, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fc50>, [7, 0, 3, 6, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f2d0>, [3, 8, 1, 0, 4, 1, 2, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f350>, [5, 6, 9, 3, 4, 0, 0]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f150>, [6, 9, 1, 6, 0, 1]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964fb50>, [7, 6, 6, 3]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964ed10>, [6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964dbd0>, [1, 3, 9, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964e1d0>, [8, 5]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964d810>, [9, 8, 1, 6]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964de50>, [4, 4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964db10>, [4]) == False
assert solution.isValidSequence(<__main__.TreeNode object at 0x7fec8964f150>, [8, 2, 9, 8, 2, 6, 0, 6, 7]) == False
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def isValidSequence(self, root, arr):
        def dfs(root, u):
            if root is None or root.val != arr[u]:
                return False
            if u == len(arr) - 1:
                return root.left is None and root.right is None
            return dfs(root.left, u + 1) or dfs(root.right, u + 1)

        return dfs(root, 0)


def generate_test_case():
    solution = Solution()

    # Generate a random binary tree
    root = generate_binary_tree()
    
    # Generate a random array
    arr = random.choices(range(10), k=random.randint(1, 10))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.isValidSequence(root, arr)

    return root, arr, expected_result


def generate_binary_tree():
    nodes = []
    num_nodes = random.randint(1, 10)
    for i in range(num_nodes):
        nodes.append(TreeNode(val=random.randint(0, 9)))

    root = nodes[0]
    for i in range(num_nodes):
        node = nodes[i]
        if i * 2 + 1 < num_nodes:
            node.left = nodes[i * 2 + 1]
        if i * 2 + 2 < num_nodes:
            node.right = nodes[i * 2 + 2]

    return root


def test_generated_test_cases(num_tests):
    test_case_generator_results = []

    for i in range(num_tests):
        root, arr, expected_result = generate_test_case()
        solution = Solution()
        assert solution.isValidSequence(root, arr) == expected_result
        print(f"assert solution.isValidSequence({root}, {arr}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.isValidSequence({root}, {arr}) == {expected_result}")

    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
