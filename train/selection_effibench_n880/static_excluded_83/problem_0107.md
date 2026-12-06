# 107 — Binary Tree Level Order Traversal II

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["levelOrderBottom"]}`
- 检查结论：原始 test_case 在第 1 行、第 34 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d50>) == [[-135]]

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

Given the `root` of a binary tree, return *the bottom-up level order traversal of its nodes' values*. (i.e., from left to right, level by level from leaf to root).


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0107.Binary%20Tree%20Level%20Order%20Traversal%20II/images/tree1.jpg)

```

**Input:** root = [3,9,20,null,null,15,7]
**Output:** [[15,7],[9,20],[3]]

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
* `-1000 <= Node.val <= 1000`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the bottom-up level order traversal of its nodes&#39; values</em>. (i.e., from left to right, level by level from leaf to root).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0100-0199/0107.Binary%20Tree%20Level%20Order%20Traversal%20II/images/tree1.jpg" style="width: 277px; height: 302px;" />
<pre>
<strong>Input:</strong> root = [3,9,20,null,null,15,7]
<strong>Output:</strong> [[15,7],[9,20],[3]]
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
	<li><code>-1000 &lt;= Node.val &lt;= 1000</code></li>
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
    def levelOrderBottom(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if root is None:
            return ans
        q = deque([root])
        while q:
            t = []
            for _ in range(len(q)):
                node = q.popleft()
                t.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t)
        return ans[::-1]

```

## test_case（原始字段）

```python
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d50>) == [[-135]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e10>) == [[-112, 682, 333, 660], [388, 831], [-992]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f50>) == [[106], [414, 271, -39, -891], [-279, 515], [251]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380fd0>) == [[165], [-261]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e10>) == [[-710, 174, -557], [529, -519, -714, 21], [-106, 154], [-938]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[-198, -766, 8], [103, 317], [879]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380dd0>) == [[-402, 626], [873, -271, 167, -671], [-572, 426], [569]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[216, -120, 103], [-253, 541], [-138]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381210>) == [[905, 329, 662], [-313, 763], [-189]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d3813d0>) == [[-492], [-455, -137], [646]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d50>) == [[618], [-999, -842, 259, 136], [574, -131], [718]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f10>) == [[-695], [-597, -706, -590, -774], [219, -397], [401]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d10>) == [[2], [-645, 298, -953, -939], [906, 167], [879]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380fd0>) == [[682, 738], [285]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[-773, -739, -231, 822], [-366, 504], [975]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[222, -355, -878], [-875, 361, 214, -219], [280, 746], [854]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f10>) == [[-590, -343, -872], [720, 640], [112]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e90>) == [[381], [-533, -244], [-68]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[-112, 476], [379]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-193, -259], [0, 216], [966]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e90>) == [[-406], [859, -10], [679]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[351], [-957]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d3813d0>) == [[-294], [-657, 105, 134, -336], [-597, -759], [-222]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380dd0>) == [[308, -154], [687, -871, -387, 63], [558, 933], [-777]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d90>) == [[-490, 268, 397, 346], [385, -440], [357]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-53, -512], [-705, 588], [-7]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380dd0>) == [[-834], [112, 252], [-94]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381410>) == [[487, -785], [869, -930], [-296]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381190>) == [[227, -559], [-619, 680], [-525]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380dd0>) == [[213, -381], [-777]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381410>) == [[547], [602, -107], [-933]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[341, 785, -579, -910], [387, -851], [-499]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d50>) == [[-285]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380fd0>) == [[213], [788]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e50>) == [[-414], [-637, 75, 421, -341], [89, 957], [736]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f10>) == [[-961]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-628, 311], [-120, 423, 191, -190], [-45, 529], [404]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380fd0>) == [[-950, 70, -817], [-530, -476, 203, 685], [-417, -254], [-995]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d10>) == [[-485]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[807]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-696, 811], [-180]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d10>) == [[851], [154, 466], [-202]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[292, 878], [-494, -69, 651, -717], [886, 455], [-790]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-157], [-24, -661], [-311]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d10>) == [[-178], [-291, 399], [-590]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[-474, 28], [282]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381290>) == [[-17]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f10>) == [[469, 603], [-209, 598], [896]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381190>) == [[613, -240, -898], [259, 296], [278]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381150>) == [[-120], [951]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f10>) == [[347, -171], [217]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381210>) == [[-958, 203, 725], [864, -954], [161]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[782, -39, -942, -35], [441, 579], [-461]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381110>) == [[-675, -663, -838], [69, -291], [-107]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380dd0>) == [[-916, -811], [464]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[440, 639], [359, 973, 628, -50], [46, 418], [-185]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381190>) == [[900, 977, 725], [990, 945], [-724]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d90>) == [[768], [-34, 286, -809, -476], [577, -860], [133]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381210>) == [[465, 25, 964, 552], [946, 940], [-733]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f90>) == [[35], [675, -365], [-273]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381390>) == [[-763, -472, -911, -36], [-985, 808], [-383]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d3811d0>) == [[-395, -171], [-676]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f90>) == [[131, 132, 224], [559, -931, 25, 763], [-963, 989], [-713]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381390>) == [[-756, -237], [110]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381190>) == [[-96, -262], [175, -501], [-741]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f90>) == [[412, 781], [-819]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381390>) == [[-432, 368, 140], [-277, -925, 765, 445], [-296, 817], [751]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[271, 606, -515], [-369, 479, 274, 795], [911, 398], [-584]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380f90>) == [[-850], [437, 7], [-151]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381390>) == [[-902], [311]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[148, -215], [462, -453, 194, 384], [224, -146], [-212]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381410>) == [[443, -343], [283, -928], [550]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[-584], [446, 998], [-834]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381450>) == [[-296], [-562, -894], [-410]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381390>) == [[-632, -845, 991, 797], [0, -620], [281]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380d10>) == [[284, 384], [636, 111], [181]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e50>) == [[34, -681, -133], [-37, -682], [326]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[111, -517], [-24]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381110>) == [[-346], [83, 297], [737]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[-736, 951], [605]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e50>) == [[-202], [-422]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381110>) == [[310, 947, -385], [743, -69, -393, 666], [657, -447], [-638]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381250>) == [[806, 848, -215], [-892, -889, -63, -722], [-980, 665], [845]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381410>) == [[-233]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d3813d0>) == [[631, -168, -638, -158], [-476, -442], [-242]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381110>) == [[-301], [-772, 390, 488, 259], [-345, 384], [-375]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d381190>) == [[51, -377], [-498]]
assert solution.levelOrderBottom(None) == []
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[-930], [-675]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d3813d0>) == [[-68], [-80, 575, 350, -658], [-766, -163], [464]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380e90>) == [[228], [-586, 181], [-485]]
assert solution.levelOrderBottom(<__main__.TreeNode object at 0x7fa87d380ed0>) == [[-722], [-32]]
```

## test_case_generator（原始字段）

```python

import random
from collections import deque
from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrderBottom(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if root is None:
            return ans
        q = deque([root])
        while q:
            t = []
            for _ in range(len(q)):
                node = q.popleft()
                t.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(t)
        return ans[::-1]

def generate_test_case():
    solution = Solution()

    # Generate binary tree node values
    values = random.choices(range(-1000, 1001), k=random.randint(0, 10))
    
    # Generate binary tree nodes
    nodes = [TreeNode(val) for val in values]
  
    # Assign left and right pointers
    for i in range(len(nodes)):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        if left_index < len(nodes):
            nodes[i].left = nodes[left_index]
        if right_index < len(nodes):
            nodes[i].right = nodes[right_index]

    # Generate root node
    root = nodes[0] if nodes else None

    # Calculate the expected result using the provided Solution class
    expected_result = solution.levelOrderBottom(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.levelOrderBottom(root) == expected_result
        print(f"assert solution.levelOrderBottom({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.levelOrderBottom({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
