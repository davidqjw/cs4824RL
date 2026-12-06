# 515 — Find Largest Value in Each Tree Row

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["largestValues"]}`
- 检查结论：原始 test_case 在第 2 行、第 31 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f90>) == [0, 2, 6, 7]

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

Given the `root` of a binary tree, return *an array of the largest value in each row* of the tree **(0-indexed)**.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0515.Find%20Largest%20Value%20in%20Each%20Tree%20Row/images/largest_e1.jpg)

```

**Input:** root = [1,3,2,5,3,null,9]
**Output:** [1,3,9]

```

**Example 2:**



```

**Input:** root = [1,2,3]
**Output:** [1,3]

```

 


**Constraints:**


* The number of nodes in the tree will be in the range `[0, 104]`.
* `-231 <= Node.val <= 231 - 1`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>an array of the largest value in each row</em> of the tree <strong>(0-indexed)</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0500-0599/0515.Find%20Largest%20Value%20in%20Each%20Tree%20Row/images/largest_e1.jpg" style="width: 300px; height: 172px;" />
<pre>
<strong>Input:</strong> root = [1,3,2,5,3,null,9]
<strong>Output:</strong> [1,3,9]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [1,2,3]
<strong>Output:</strong> [1,3]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree will be in the range <code>[0, 10<sup>4</sup>]</code>.</li>
	<li><code>-2<sup>31</sup> &lt;= Node.val &lt;= 2<sup>31</sup> - 1</code></li>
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
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        q = deque([root])
        ans = []
        while q:
            t = -inf
            for _ in range(len(q)):
                node = q.popleft()
                t = max(t, node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t)
        return ans

```

## test_case（原始字段）

```python
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f90>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f50>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931010>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f50>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931290>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931310>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931110>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 6, 8]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79312d0>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 9]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931050>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931190>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79311d0>) == [0, 1]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931050>) == [0, 1]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931190>) == [0, 1]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79311d0>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931390>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931150>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79312d0>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931150>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f90>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931010>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 8]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79312d0>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79313d0>) == [0, 2, 6]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79310d0>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 4]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f10>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 1]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79310d0>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931050>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79310d0>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931190>) == [0, 1]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7930f10>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931090>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931190>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79313d0>) == [0, 2, 5]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 6]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79312d0>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931150>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb79313d0>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 3]
assert solution.largestValues(None) == []
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931150>) == [0, 2, 6, 7]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931150>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931310>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 1]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 4]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 6, 9]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931350>) == [0]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931210>) == [0, 2, 6, 8]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931410>) == [0, 2, 3]
assert solution.largestValues(<__main__.TreeNode object at 0x7fceb7931250>) == [0, 2, 3]
```

## test_case_generator（原始字段）

```python

import random
from collections import deque
from typing import List, Optional
from math import inf

#Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        q = deque([root])
        ans = []
        while q:
            t = -inf
            for _ in range(len(q)):
                node = q.popleft()
                t = max(t, node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t)
        return ans

def generate_test_case():
    solution = Solution()

    # Generate a binary tree with random values
    def generate_tree() -> Optional[TreeNode]:
        node_list = []
        num_nodes = random.randint(0, 10)
        for i in range(num_nodes):
            node_list.append(TreeNode(i))
        
        if num_nodes == 0:
            return None
        
        for i in range(num_nodes):
            if i * 2 + 1 < num_nodes:
                node_list[i].left = node_list[i * 2 + 1]
            if i * 2 + 2 < num_nodes:
                node_list[i].right = node_list[i * 2 + 2]
        
        return node_list[0]

    # Generate a random binary tree
    tree = generate_tree()
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.largestValues(tree)

    return tree, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        tree, expected_result = generate_test_case()
        solution = Solution()
        assert solution.largestValues(tree) == expected_result
        print(f"assert solution.largestValues({tree}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.largestValues({tree}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
