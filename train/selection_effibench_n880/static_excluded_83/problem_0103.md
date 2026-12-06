# 103 — Binary Tree Zigzag Level Order Traversal

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["zigzagLevelOrder"]}`
- 检查结论：原始 test_case 在第 1 行、第 34 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e90>) == [[73], [-100, -70], [-44, 1, -11, 11], [81, 33, -65]]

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

Given the `root` of a binary tree, return *the zigzag level order traversal of its nodes' values*. (i.e., from left to right, then right to left for the next level and alternate between).


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0103.Binary%20Tree%20Zigzag%20Level%20Order%20Traversal/images/tree1.jpg)

```

**Input:** root = [3,9,20,null,null,15,7]
**Output:** [[3],[20,9],[15,7]]

```

**Example 2:**



```

**Input:** root = [1]
**Output:** [[1]]

```

**Example 3:**



```

**Input:** root = []
**Output:** []

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 2000]`.
* `-100 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the zigzag level order traversal of its nodes&#39; values</em>. (i.e., from left to right, then right to left for the next level and alternate between).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0103.Binary%20Tree%20Zigzag%20Level%20Order%20Traversal/images/tree1.jpg" style="width: 277px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [3,9,20,null,null,15,7]
<strong>Output:</strong> [[3],[20,9],[15,7]]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [1]
<strong>Output:</strong> [[1]]
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = []
<strong>Output:</strong> []
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 2000]</code>.</li>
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
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if root is None:
            return ans
        q = deque([root])
        ans = []
        left = 1
        while q:
            t = []
            for _ in range(len(q)):
                node = q.popleft()
                t.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t if left else t[::-1])
            left ^= 1
        return ans

```

## test_case（原始字段）

```python
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e90>) == [[73], [-100, -70], [-44, 1, -11, 11], [81, 33, -65]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[-78], [92, 86]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1050>) == [[-67], [0, 60], [90, 57, 84, 29]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1290>) == [[-84], [3, 82], [18, -18, 80, 50], [-57]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[-50], [-95, 72], [-64, 91, -25, 53], [-82]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d13d0>) == [[-71], [47, -82], [-80]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1290>) == [[-34], [-99, -97], [-15, -1, 30, 74], [81, -50]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[16], [63, -34]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d13d0>) == [[99], [1, 95]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1290>) == [[43], [-9, -52], [-25, -71, -23, -89]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[42], [-60, -86], [1, -20, 98, -75], [57, -83, -99]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[-32], [25, 47], [58, -96, -82, 90]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[93], [-17, 18], [27, 79, -92, 95], [39, 31, 98]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[-15], [-82]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[48], [58, 44], [-86]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[45], [99, 81], [34]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[37]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[-6], [-55, -13], [42, 45, -81, -82], [78, 97, 27]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[67], [-27, 45], [-57]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[-18], [29, -29], [-8]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1310>) == [[-14], [-34, -76], [-59, -24, 27, 31], [-100]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1390>) == [[81]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1050>) == [[-49], [85, -43], [21, -28, -38, -85], [-60, 94, -65]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[-50], [-76, 41], [-82, -2, 35, -59], [26]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1050>) == [[-78], [-70, -62]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[64]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0ed0>) == [[-88], [16, -70], [40, 60, -35]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[17], [-23, -7], [88, 33, 35, 63], [-4]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[10], [45, -12], [59, 89]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1250>) == [[-93], [-46, 27], [95, 33, -22, -53], [-2]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[-65], [48]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d10d0>) == [[-81], [64, -76], [-23, 95, 5, -94]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1410>) == [[-9], [91, -1], [-72, 66]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1310>) == [[22], [-14, 84], [91, 100, -22, 61], [-10, 29, 45]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1390>) == [[92], [17, 25], [6, 94, -12, 74], [32, -84, 57]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[-92], [-21, 59], [20, -79, 21, -19]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1290>) == [[31], [7, -56], [2, 68, -2, 50]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[71], [-34, -89], [-11]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[-16], [7, -10], [-68, -95, 51, 60], [65, -21]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[65], [-20, 1], [-78, 39, 29]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[76], [-5, 10], [8, 58, -69, -57], [-57]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[22]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[60], [-36]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[-70], [-19, -30]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[86], [54, 37]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[-95], [45]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f90>) == [[80]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[22], [-4, -1]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1390>) == [[38], [26, 0], [-41, 74, 63, -53], [52]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[99], [-14, 38], [-35, 86, -91, 33], [-73]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[-96], [-28]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[50], [-93, -24], [-38, 12, -16, -95], [46]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1390>) == [[83], [77, -10], [0, 22, 49, -66]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[52], [1]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[37], [-99, -58], [-90, -78, -21]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1050>) == [[-5], [72, 100], [-13, -36, 12, -37], [-1, -85]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[-26], [46, -60], [-38, 85, -77, -36]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[-84]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1250>) == [[57]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[76], [-68, -67], [-13, 58, 76]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[-76], [14, -48]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[-99], [100, 48], [75, 95, -19]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[-43], [-74]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0ed0>) == [[-49], [93, 72], [-55, 94]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1490>) == [[-82], [5, 29], [59, -98, -8]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[15], [88, 81], [0]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[69], [66, -85], [-63, -99, 44, 36]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[-5], [-17, 56], [-68, -45, -16, 3], [-100, -78]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[18], [-40, -53]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d13d0>) == [[87], [1, -9], [-33, -12, -39, 59], [97]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[15], [-20, 6], [-98]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[99]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[-56], [-84, 49]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[-79], [9, -33], [59, 11, -46, 19], [-80, 61, 65]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[0], [-64]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[-5], [72]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[-70], [80, -56], [90, 44, 55, 90], [-11]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[-48], [-9, -53]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0fd0>) == [[-18], [-90, -80], [58, -83, -2, -68]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[73], [53, 62], [69, -79, -99]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1210>) == [[67], [76, 85], [29, -43]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1250>) == [[47], [-9, -17]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0f50>) == [[43], [37, 50], [-93, 28, 19, -55], [75, -75]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[-15], [40, 97], [35, -58, 67]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[33], [-52, 2], [-30, 4]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[67], [10, 93], [77, -55, 11, 56], [9]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[-27], [56, -22], [57, -96]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1010>) == [[45], [-46, 85], [-100, -14, 40, 26], [-76, 81, -97]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[-72], [-49]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[-61], [-41, -72], [63, -11, -42, -46], [-53]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d12d0>) == [[29], [7, 90], [-30, 39]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[-21], [23]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[22], [-47, 19], [-43]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d14d0>) == [[40], [-2, 77], [-20, 51, 38]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d0e50>) == [[-50]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1090>) == [[-71], [-29, 5], [-79, 53, 47, 0]]
assert solution.zigzagLevelOrder(<__main__.TreeNode object at 0x7fa5ac1d1510>) == [[12], [-6, -7], [-38, 16]]
```

## test_case_generator（原始字段）

```python

import random
from collections import deque
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if root is None:
            return ans
        q = deque([root])
        ans = []
        left = 1
        while q:
            t = []
            for _ in range(len(q)):
                node = q.popleft()
                t.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t if left else t[::-1])
            left ^= 1
        return ans

def generate_test_case():
    solution = Solution()

    # Create a binary tree with random values
    def create_binary_tree(arr):
        if not arr:
            return None
        nodes = [TreeNode(val) if val is not None else None for val in arr]
        n = len(nodes)
        for i in range(n):
            if nodes[i] is None:
                continue
            left_idx = 2 * i + 1
            right_idx = 2 * i + 2
            if left_idx < n:
                nodes[i].left = nodes[left_idx]
            if right_idx < n:
                nodes[i].right = nodes[right_idx]
        return nodes[0]
    
    # Generate random values for the binary tree nodes
    # We generate a random number between -100 and 100 as the node value, and use None to represent null nodes
    values = random.choices(range(-100, 101), k=random.randint(0, 10))
    root = create_binary_tree(values)
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.zigzagLevelOrder(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.zigzagLevelOrder(root) == expected_result
        if len(expected_result) != 0:
            print(f"assert solution.zigzagLevelOrder({root}) == {expected_result}")
            test_case_generator_results.append(f"assert solution.zigzagLevelOrder({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
