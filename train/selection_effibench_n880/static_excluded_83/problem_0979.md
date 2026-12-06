# 979 — Distribute Coins in Binary Tree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["distributeCoins"]}`
- 检查结论：原始 test_case 在第 1 行、第 33 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2446550>) == 802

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

You are given the `root` of a binary tree with `n` nodes where each `node` in the tree has `node.val` coins. There are `n` coins in total throughout the whole tree.


In one move, we may choose two adjacent nodes and move one coin from one node to another. A move may be from parent to child, or from child to parent.


Return *the **minimum** number of moves required to make every node have **exactly** one coin*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0979.Distribute%20Coins%20in%20Binary%20Tree/images/tree1.png)

```

**Input:** root = [3,0,0]
**Output:** 2
**Explanation:** From the root of the tree, we move one coin to its left child, and one coin to its right child.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0979.Distribute%20Coins%20in%20Binary%20Tree/images/tree2.png)

```

**Input:** root = [0,3,0]
**Output:** 3
**Explanation:** From the left child of the root, we move two coins to the root [taking two moves]. Then, we move one coin from the root of the tree to the right child.

```

 


**Constraints:**


* The number of nodes in the tree is `n`.
* `1 <= n <= 100`
* `0 <= Node.val <= n`
* The sum of all `Node.val` is `n`.



````

## description（原始字段）

```html


<p>You are given the <code>root</code> of a binary tree with <code>n</code> nodes where each <code>node</code> in the tree has <code>node.val</code> coins. There are <code>n</code> coins in total throughout the whole tree.</p>

<p>In one move, we may choose two adjacent nodes and move one coin from one node to another. A move may be from parent to child, or from child to parent.</p>

<p>Return <em>the <strong>minimum</strong> number of moves required to make every node have <strong>exactly</strong> one coin</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0979.Distribute%20Coins%20in%20Binary%20Tree/images/tree1.png" style="width: 250px; height: 236px;" />
<pre>
<strong>Input:</strong> root = [3,0,0]
<strong>Output:</strong> 2
<strong>Explanation: </strong>From the root of the tree, we move one coin to its left child, and one coin to its right child.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0900-0999/0979.Distribute%20Coins%20in%20Binary%20Tree/images/tree2.png" style="width: 250px; height: 236px;" />
<pre>
<strong>Input:</strong> root = [0,3,0]
<strong>Output:</strong> 3
<strong>Explanation: </strong>From the left child of the root, we move two coins to the root [taking two moves]. Then, we move one coin from the root of the tree to the right child.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is <code>n</code>.</li>
	<li><code>1 &lt;= n &lt;= 100</code></li>
	<li><code>0 &lt;= Node.val &lt;= n</code></li>
	<li>The sum of all <code>Node.val</code> is <code>n</code>.</li>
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
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return 0
            left, right = dfs(root.left), dfs(root.right)
            nonlocal ans
            ans += abs(left) + abs(right)
            return left + right + root.val - 1

        ans = 0
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2446550>) == 802
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e90>) == 480
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2444d10>) == 1475
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc24465d0>) == 858
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2444cd0>) == 728
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447f10>) == 542
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc24465d0>) == 875
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1093
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23c5350>) == 1089
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e90>) == 1181
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc257e590>) == 777
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 591
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 591
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 1351
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 610
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 954
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 848
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 699
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 781
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1270
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 619
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 732
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 627
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 914
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 654
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 433
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 903
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 723
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 779
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 1840
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 670
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 671
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1224
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 712
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 733
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 613
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 982
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 552
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 615
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1225
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 681
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 723
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 609
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 788
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 730
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 556
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 982
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 626
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1197
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 932
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 737
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 813
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 552
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 657
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 906
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1035
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 828
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 612
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 897
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 675
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 743
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 756
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1063
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1129
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 974
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 488
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 666
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 1139
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 408
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 997
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 553
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 859
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1065
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 564
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 966
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 714
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 817
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 1017
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1151
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 689
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 863
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 641
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 661
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 749
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 705
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 685
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 682
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 683
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 993
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 695
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1028
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 803
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1083
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 632
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 1505
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 758
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 740
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc2447e50>) == 837
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc244c2d0>) == 757
assert solution.distributeCoins(<__main__.TreeNode object at 0x7f8cc23819d0>) == 845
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
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return 0
            left, right = dfs(root.left), dfs(root.right)
            nonlocal ans
            ans += abs(left) + abs(right)
            return left + right + root.val - 1

        ans = 0
        dfs(root)
        return ans

def generate_test_case():
    solution = Solution()

    # Generate a binary tree with random values for each node
    def generate_tree(size):
        if size == 0:
            return None
        val = random.randint(0, size)
        left_size = random.randint(0, size - 1)
        return TreeNode(val, generate_tree(left_size), generate_tree(size - 1 - left_size))

    root = generate_tree(100)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.distributeCoins(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.distributeCoins(root) == expected_result
        print(f"assert solution.distributeCoins({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.distributeCoins({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
