# 987 — Vertical Order Traversal of a Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["verticalTraversal"]}`
- 检查结论：原始 test_case 在第 1 行、第 35 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30d50>) == [[641]]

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

Given the `root` of a binary tree, calculate the **vertical order traversal** of the binary tree.


For each node at position `(row, col)`, its left and right children will be at positions `(row + 1, col - 1)` and `(row + 1, col + 1)` respectively. The root of the tree is at `(0, 0)`.


The **vertical order traversal** of a binary tree is a list of top-to-bottom orderings for each column index starting from the leftmost column and ending on the rightmost column. There may be multiple nodes in the same row and same column. In such a case, sort these nodes by their values.


Return *the **vertical order traversal** of the binary tree*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree1.jpg)

```

**Input:** root = [3,9,20,null,null,15,7]
**Output:** [[9],[3,15],[20],[7]]
**Explanation:**
Column -1: Only node 9 is in this column.
Column 0: Nodes 3 and 15 are in this column in that order from top to bottom.
Column 1: Only node 20 is in this column.
Column 2: Only node 7 is in this column.
```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree2.jpg)

```

**Input:** root = [1,2,3,4,5,6,7]
**Output:** [[4],[2],[1,5,6],[3],[7]]
**Explanation:**
Column -2: Only node 4 is in this column.
Column -1: Only node 2 is in this column.
Column 0: Nodes 1, 5, and 6 are in this column.
          1 is at the top, so it comes first.
          5 and 6 are at the same position (2, 0), so we order them by their value, 5 before 6.
Column 1: Only node 3 is in this column.
Column 2: Only node 7 is in this column.

```

**Example 3:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree3.jpg)

```

**Input:** root = [1,2,3,4,6,5,7]
**Output:** [[4],[2],[1,5,6],[3],[7]]
**Explanation:**
This case is the exact same as example 2, but with nodes 5 and 6 swapped.
Note that the solution remains the same since 5 and 6 are in the same location and should be ordered by their values.

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 1000]`.
* `0 <= Node.val <= 1000`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, calculate the <strong>vertical order traversal</strong> of the binary tree.</p>

<p>For each node at position <code>(row, col)</code>, its left and right children will be at positions <code>(row + 1, col - 1)</code> and <code>(row + 1, col + 1)</code> respectively. The root of the tree is at <code>(0, 0)</code>.</p>

<p>The <strong>vertical order traversal</strong> of a binary tree is a list of top-to-bottom orderings for each column index starting from the leftmost column and ending on the rightmost column. There may be multiple nodes in the same row and same column. In such a case, sort these nodes by their values.</p>

<p>Return <em>the <strong>vertical order traversal</strong> of the binary tree</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree1.jpg" style="width: 431px; height: 304px;" />
<pre>
<strong>Input:</strong> root = [3,9,20,null,null,15,7]
<strong>Output:</strong> [[9],[3,15],[20],[7]]
<strong>Explanation:</strong>
Column -1: Only node 9 is in this column.
Column 0: Nodes 3 and 15 are in this column in that order from top to bottom.
Column 1: Only node 20 is in this column.
Column 2: Only node 7 is in this column.</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree2.jpg" style="width: 512px; height: 304px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,4,5,6,7]
<strong>Output:</strong> [[4],[2],[1,5,6],[3],[7]]
<strong>Explanation:</strong>
Column -2: Only node 4 is in this column.
Column -1: Only node 2 is in this column.
Column 0: Nodes 1, 5, and 6 are in this column.
          1 is at the top, so it comes first.
          5 and 6 are at the same position (2, 0), so we order them by their value, 5 before 6.
Column 1: Only node 3 is in this column.
Column 2: Only node 7 is in this column.
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0987.Vertical%20Order%20Traversal%20of%20a%20Binary%20Tree/images/vtree3.jpg" style="width: 512px; height: 304px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,4,6,5,7]
<strong>Output:</strong> [[4],[2],[1,5,6],[3],[7]]
<strong>Explanation:</strong>
This case is the exact same as example 2, but with nodes 5 and 6 swapped.
Note that the solution remains the same since 5 and 6 are in the same location and should be ordered by their values.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 1000]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 1000</code></li>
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
    def verticalTraversal(self, root: TreeNode) -> List[List[int]]:
        def dfs(root, i, j):
            if root is None:
                return
            nodes.append((i, j, root.val))
            dfs(root.left, i + 1, j - 1)
            dfs(root.right, i + 1, j + 1)

        nodes = []
        dfs(root, 0, 0)
        nodes.sort(key=lambda x: (x[1], x[0], x[2]))
        ans = []
        prev = -2000
        for i, j, v in nodes:
            if prev != j:
                ans.append([])
                prev = j
            ans[-1].append(v)
        return ans

```

## test_case（原始字段）

```python
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30d50>) == [[641]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30dd0>) == [[592, 555], [146, 731], [553, 792, 577], [544, 345]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b31650>) == [[646]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e50>) == [[822], [253, 516], [848, 370], [289], [275]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b31710>) == [[355], [111], [199]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30ed0>) == [[778, 231, 405], [178, 560, 91], [637, 778, 20, 476], [600, 421], [801]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32250>) == [[866]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30ed0>) == [[364], [552], [31]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b31ed0>) == [[404]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32250>) == [[847]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e50>) == [[209]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b318d0>) == [[579]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32410>) == [[595]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32550>) == [[714]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[47]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32850>) == [[755]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[555], [811, 427], [159], [246]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33110>) == [[586], [721], [74]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32a90>) == [[36], [492], [409, 312, 717], [753], [481]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33ad0>) == [[878], [234, 363], [222], [593]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33350>) == [[592], [737, 895], [174, 157], [701], [543]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b34390>) == [[289], [785], [833, 205, 884], [657, 226, 781], [91, 44, 375, 552], [493, 511], [741]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35150>) == [[966, 159], [946, 371], [127, 133, 564, 205, 609, 901], [505, 91, 820, 521, 913], [819, 724, 152, 384, 508], [264, 326], [364]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36290>) == [[713]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35f10>) == [[18]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b34dd0>) == [[667], [482], [662]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36290>) == [[107]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b351d0>) == [[621], [375], [290]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35650>) == [[122], [777], [465]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35350>) == [[237], [653], [24]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b363d0>) == [[982]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35310>) == [[465], [791, 197], [116], [114]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36ad0>) == [[346], [262, 193], [376], [716]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36ed0>) == [[907], [717], [230]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36bd0>) == [[0, 168], [35, 16], [187, 252, 475, 609], [501, 844], [350]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37bd0>) == [[239], [898], [862]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36ed0>) == [[236]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37c50>) == [[143], [254], [985]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33ed0>) == [[41]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33c10>) == [[440]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33810>) == [[382]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33110>) == [[921], [907], [417]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33c10>) == [[660]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b334d0>) == [[763, 630], [889, 409], [662, 101, 360, 565], [404, 922], [549, 367, 840], [498], [270]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33810>) == [[648]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33ed0>) == [[207], [517], [775]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b334d0>) == [[704], [840], [901, 712], [56, 756, 954], [718], [554]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33810>) == [[820], [840], [608, 192, 971, 987], [957, 347, 638], [966, 169, 314, 517], [772], [70]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33ed0>) == [[283]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33c10>) == [[876], [611], [89]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33810>) == [[512]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30dd0>) == [[268, 235], [695, 192], [442, 297], [607]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37290>) == [[743], [643], [223, 512, 609], [978], [333]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e90>) == [[579], [922], [904]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30dd0>) == [[514], [974], [420]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b334d0>) == [[762]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33ed0>) == [[957]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e90>) == [[279], [595, 46], [84], [439]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37290>) == [[611], [207, 400, 659], [634, 233], [344, 76, 779], [81], [11]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[229], [261], [573]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e90>) == [[60], [762, 753], [568], [653]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33110>) == [[3], [137], [756]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[936]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32c50>) == [[291], [519], [247]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33110>) == [[725]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[449]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[550, 77], [574, 887], [602, 983, 552], [948, 814]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32c50>) == [[78, 988], [16, 817], [899, 358, 434], [183], [755]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30e90>) == [[482], [849, 463], [956], [95]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37b90>) == [[7]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33110>) == [[90]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b30dd0>) == [[765], [415, 561], [896], [779]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35350>) == [[935]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[872]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35350>) == [[804], [707], [2, 109, 587], [16, 35, 72, 263], [464, 799, 932, 33, 764], [447, 218, 434, 641], [1, 373], [616]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b412d0>) == [[277]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b36bd0>) == [[378]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37ed0>) == [[722], [218], [321, 535], [738]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b35350>) == [[334], [754], [539]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b37f90>) == [[449], [457], [650, 116], [151]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b41690>) == [[408], [898, 800], [319, 536], [147], [317]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b41d50>) == [[477]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b41690>) == [[253, 28], [838, 858], [420, 665, 102], [892, 190, 333], [731]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b42750>) == [[20, 396], [644, 89, 245], [238, 901, 984, 175], [725, 296, 300, 325, 305], [828, 153], [665, 207], [215]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b43650>) == [[925], [506], [728]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b42390>) == [[91], [774], [991]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b433d0>) == [[495]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b42810>) == [[357]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b43650>) == [[226], [96], [177]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b42910>) == [[29], [719], [735, 231, 570, 908], [330, 450, 483, 562], [542, 300, 318, 152, 800, 835], [977, 224, 793], [273, 457]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[340, 456], [754, 528], [769, 962, 185], [246, 356]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32c50>) == [[534], [918], [962]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[521], [959], [86]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[275]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33c10>) == [[456]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b32c50>) == [[192]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[617]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b326d0>) == [[301]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b33c10>) == [[632], [42, 103, 376], [306, 842, 945, 427, 579], [401, 673, 870, 907], [444, 712, 331, 478]]
assert solution.verticalTraversal(<__main__.TreeNode object at 0x7f2331b329d0>) == [[299, 562], [348, 185], [445, 135, 393], [607], [93]]
```

## test_case_generator（原始字段）

```python

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def generate_test_case():
    solution = Solution()

    # Generate a binary tree
    def generate_binary_tree(node, depth, max_depth):
        if depth >= max_depth or random.randint(0, 1) == 0:
            return
        node.left = TreeNode(random.randint(0, 1000))
        node.right = TreeNode(random.randint(0, 1000))
        generate_binary_tree(node.left, depth + 1, max_depth)
        generate_binary_tree(node.right, depth + 1, max_depth)

    root = TreeNode(random.randint(0, 1000))
    generate_binary_tree(root, 0, random.randint(1, 5))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.verticalTraversal(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.verticalTraversal(root) == expected_result
        print(f"assert solution.verticalTraversal({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.verticalTraversal({root}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
