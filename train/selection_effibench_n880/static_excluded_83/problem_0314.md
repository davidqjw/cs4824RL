# 314 — Binary Tree Vertical Order Traversal

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["verticalOrder"]}`
- 检查结论：原始 test_case 在第 1 行、第 31 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e534dd0>) == [[46], [-10], [49, 15, -46], [-80, -83]]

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

Given the `root` of a binary tree, return ***the vertical order traversal** of its nodes' values*. (i.e., from top to bottom, column by column).


If two nodes are in the same row and column, the order should be from **left to right**.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree1.jpg)

```

**Input:** root = [3,9,20,null,null,15,7]
**Output:** [[9],[3,15],[20],[7]]

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree2-1.jpg)

```

**Input:** root = [3,9,8,4,0,1,7]
**Output:** [[4],[9],[3,0,1],[8],[7]]

```

**Example 3:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree2.jpg)

```

**Input:** root = [3,9,8,4,0,1,7,null,null,null,2,5]
**Output:** [[4],[9,5],[3,0,1],[8,2],[7]]

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[0, 100]`.
* `-100 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em><strong>the vertical order traversal</strong> of its nodes&#39; values</em>. (i.e., from top to bottom, column by column).</p>

<p>If two nodes are in the same row and column, the order should be from <strong>left to right</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree1.jpg" style="width: 282px; height: 301px;" />
<pre>
<strong>Input:</strong> root = [3,9,20,null,null,15,7]
<strong>Output:</strong> [[9],[3,15],[20],[7]]
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree2-1.jpg" style="width: 462px; height: 222px;" />
<pre>
<strong>Input:</strong> root = [3,9,8,4,0,1,7]
<strong>Output:</strong> [[4],[9],[3,0,1],[8],[7]]
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0300-0399/0314.Binary%20Tree%20Vertical%20Order%20Traversal/images/vtree2.jpg" style="width: 462px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [3,9,8,4,0,1,7,null,null,null,2,5]
<strong>Output:</strong> [[4],[9,5],[3,0,1],[8,2],[7]]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[0, 100]</code>.</li>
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
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        q = deque([(root, 0)])
        d = defaultdict(list)
        while q:
            for _ in range(len(q)):
                root, offset = q.popleft()
                d[offset].append(root.val)
                if root.left:
                    q.append((root.left, offset - 1))
                if root.right:
                    q.append((root.right, offset + 1))
        return [v for _, v in sorted(d.items())]

```

## test_case（原始字段）

```python
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e534dd0>) == [[46], [-10], [49, 15, -46], [-80, -83]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e534f10>) == [[10], [-47]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5351d0>) == [[-91], [-59], [19], [82], [-38], [2]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535610>) == [[-81], [-28], [9], [-59]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535210>) == [[-1], [29, -3], [82, 13]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535690>) == [[87], [-53], [-26], [-76]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5355d0>) == [[-38]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535990>) == [[-87], [-90, -50, 31], [-35]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-4], [30], [87, -99], [-52, -25, -93], [-32]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536010>) == [[38]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535e50>) == [[6]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-8], [-47], [-94]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[63], [-23], [-10, -94, 97], [89], [61]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535d10>) == [[84], [-13], [-25, 26], [-95, 60], [52], [93]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[-86], [88], [-85, 30, -86], [99, 21]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536190>) == [[-78], [25]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5363d0>) == [[57], [-22, 50]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536110>) == [[-98], [-20]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5363d0>) == [[64], [-48, -96]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536450>) == [[92], [-68]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536710>) == [[-42]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536190>) == [[-8], [58]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536710>) == [[-46], [32], [-50]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-66], [39], [-69]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[-20], [94], [-39, 10], [-65]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-35], [-78], [56], [-64]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5363d0>) == [[75], [19], [-19, -66], [-60], [-54]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536550>) == [[28], [98, 28], [-76]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536710>) == [[25], [-63], [27], [-71]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[-8]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536690>) == [[-44], [57]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[-1]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536710>) == [[61]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5365d0>) == [[89], [-75], [-68, -98, -46], [-15]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[8], [18], [38]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535dd0>) == [[-71], [90, -25, 88], [-94]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536750>) == [[91], [36, -77], [2]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[66], [-78], [-84]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536110>) == [[17]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[82], [-37, -63], [89, -48], [-85], [76]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535d10>) == [[89], [-100], [-81], [64]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536590>) == [[2], [84], [-41], [44], [-92]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536410>) == [[80]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536410>) == [[99], [31]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[6], [77, 18], [-46, -71, -81], [-54], [-75]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536750>) == [[-56], [4]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535d10>) == [[-10], [-58]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536110>) == [[71], [76]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536290>) == [[-2]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536290>) == [[13], [-8]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536410>) == [[-59], [25, 53], [66], [-2]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-77], [-64], [-58, -63], [-6]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536790>) == [[72], [-2], [84, 20], [26]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[-94], [64, -20], [76]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536210>) == [[-53]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536150>) == [[41], [58]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536790>) == [[-46, 89], [10], [9]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536310>) == [[43], [38]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536210>) == [[95], [89], [24]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5365d0>) == [[30], [-1], [64], [-22]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536610>) == [[6], [78], [-98]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e535cd0>) == [[-28], [-45], [-18], [-11, 8]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5365d0>) == [[1], [31, 77], [88], [52]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536710>) == [[42]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536390>) == [[31], [-100], [-93]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536550>) == [[-40], [-67]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536590>) == [[-96, 80], [22], [13]]
assert solution.verticalOrder(None) == []
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536650>) == [[98], [24], [-46], [-6]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e536690>) == [[9]]
assert solution.verticalOrder(<__main__.TreeNode object at 0x7f907e5366d0>) == [[43]]
assert solution.verticalOrder(None) == []
```

## test_case_generator（原始字段）

```python

import random
from collections import deque, defaultdict
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        q = deque([(root, 0)])
        d = defaultdict(list)
        while q:
            for _ in range(len(q)):
                root, offset = q.popleft()
                d[offset].append(root.val)
                if root.left:
                    q.append((root.left, offset - 1))
                if root.right:
                    q.append((root.right, offset + 1))
        return [v for _, v in sorted(d.items())]


def generate_test_case():
    solution = Solution()

    # Generate random binary tree

    def create_tree(nodes, idx):
        if idx >= len(nodes) or nodes[idx] is None:
            return None
        root = TreeNode(nodes[idx])
        root.left = create_tree(nodes, 2 * idx + 1)
        root.right = create_tree(nodes, 2 * idx + 2)
        return root

    nodes = []
    for i in range(random.randint(1, 10)):
        if random.random() < 0.3:
            nodes.append(None)
        else:
            nodes.append(random.randint(-100, 100))
    tree = create_tree(nodes, 0)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.verticalOrder(tree)

    return tree, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        tree, expected_result = generate_test_case()
        solution = Solution()
        assert solution.verticalOrder(tree) == expected_result
        print(f"assert solution.verticalOrder({tree}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.verticalOrder({tree}) == {expected_result}")  # You can find that we construct the test case in the same format as the example
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
