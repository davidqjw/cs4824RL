# 1120 — Maximum Average Subtree

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["maximumAverageSubtree"]}`
- 检查结论：原始 test_case 在第 1 行、第 39 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55010>) == 56789.0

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

Given the `root` of a binary tree, return *the maximum **average** value of a **subtree** of that tree*. Answers within `10-5` of the actual answer will be accepted.


A **subtree** of a tree is any node of that tree plus all its descendants.


The **average** value of a tree is the sum of its values, divided by the number of nodes.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1100-1199/1120.Maximum%20Average%20Subtree/images/1308_example_1.png)

```

**Input:** root = [5,6,1]
**Output:** 6.00000
**Explanation:** 
For the node with value = 5 we have an average of (5 + 6 + 1) / 3 = 4.
For the node with value = 6 we have an average of 6 / 1 = 6.
For the node with value = 1 we have an average of 1 / 1 = 1.
So the answer is 6 which is the maximum.

```

**Example 2:**



```

**Input:** root = [0,null,1]
**Output:** 1.00000

```

 


**Constraints:**


* The number of nodes in the tree is in the range `[1, 104]`.
* `0 <= Node.val <= 105`



````

## description（原始字段）

```html


<p>Given the <code>root</code> of a binary tree, return <em>the maximum <strong>average</strong> value of a <strong>subtree</strong> of that tree</em>. Answers within <code>10<sup>-5</sup></code> of the actual answer will be accepted.</p>

<p>A <strong>subtree</strong> of a tree is any node of that tree plus all its descendants.</p>

<p>The <strong>average</strong> value of a tree is the sum of its values, divided by the number of nodes.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1100-1199/1120.Maximum%20Average%20Subtree/images/1308_example_1.png" style="width: 132px; height: 123px;" />
<pre>
<strong>Input:</strong> root = [5,6,1]
<strong>Output:</strong> 6.00000
<strong>Explanation:</strong> 
For the node with value = 5 we have an average of (5 + 6 + 1) / 3 = 4.
For the node with value = 6 we have an average of 6 / 1 = 6.
For the node with value = 1 we have an average of 1 / 1 = 1.
So the answer is 6 which is the maximum.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> root = [0,null,1]
<strong>Output:</strong> 1.00000
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the tree is in the range <code>[1, 10<sup>4</sup>]</code>.</li>
	<li><code>0 &lt;= Node.val &lt;= 10<sup>5</sup></code></li>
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
    def maximumAverageSubtree(self, root: Optional[TreeNode]) -> float:
        def dfs(root):
            if root is None:
                return 0, 0
            ls, ln = dfs(root.left)
            rs, rn = dfs(root.right)
            s = root.val + ls + rs
            n = 1 + ln + rn
            nonlocal ans
            ans = max(ans, s / n)
            return s, n

        ans = 0
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55010>) == 56789.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55190>) == 96225.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55090>) == 94970.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55290>) == 81796.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55110>) == 69574.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55290>) == 49469.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b550d0>) == 68819.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55290>) == 40525.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55110>) == 79669.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b550d0>) == 48984.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55450>) == 66708.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b54fd0>) == 53622.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55390>) == 67652.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55290>) == 59807.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55510>) == 83686.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b555d0>) == 73012.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55490>) == 69087.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55250>) == 48509.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55410>) == 393.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55110>) == 59707.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55150>) == 77516.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55690>) == 91078.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55790>) == 92716.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55990>) == 64550.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55890>) == 73880.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55950>) == 56829.6
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55b50>) == 52247.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b558d0>) == 75958.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55a90>) == 3752.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55d50>) == 78475.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55050>) == 39076.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55b10>) == 42748.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b554d0>) == 46123.333333333336
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55ad0>) == 91333.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55090>) == 75526.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55dd0>) == 82676.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55f90>) == 62224.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55e10>) == 83821.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55c10>) == 29447.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55e50>) == 62891.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55e90>) == 83913.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56190>) == 93113.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56110>) == 60125.333333333336
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b561d0>) == 71848.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56410>) == 59250.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56090>) == 65471.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56490>) == 53105.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b565d0>) == 96641.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b55ed0>) == 57035.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56690>) == 33851.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56510>) == 79411.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56450>) == 94204.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56650>) == 65345.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56350>) == 4418.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b567d0>) == 44018.375
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56990>) == 44408.8
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56890>) == 47015.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56a90>) == 28622.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b563d0>) == 68488.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56790>) == 65222.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56b10>) == 60600.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56710>) == 50733.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56a50>) == 47195.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b569d0>) == 90688.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56d50>) == 48508.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56f10>) == 30452.6
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56cd0>) == 96634.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56e10>) == 99886.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56d10>) == 69649.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57090>) == 74868.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56f90>) == 94937.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57010>) == 76849.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57110>) == 87125.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b564d0>) == 68995.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b570d0>) == 98406.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56b90>) == 90042.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56d10>) == 94947.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b568d0>) == 70100.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57110>) == 40819.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56b90>) == 89305.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57010>) == 86138.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b568d0>) == 90480.33333333333
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57250>) == 32645.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56fd0>) == 79523.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b571d0>) == 25299.5
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57210>) == 63712.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56d10>) == 99171.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b564d0>) == 71415.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57250>) == 66112.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b57010>) == 67069.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b568d0>) == 60036.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56c90>) == 58689.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b571d0>) == 19434.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56ed0>) == 29257.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b568d0>) == 70655.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56c90>) == 98641.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b572d0>) == 65314.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56ed0>) == 81200.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b56fd0>) == 54759.0
assert solution.maximumAverageSubtree(<__main__.TreeNode object at 0x7f82d6b564d0>) == 87560.0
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
    def maximumAverageSubtree(self, root: Optional[TreeNode]) -> float:
        def dfs(root):
            if root is None:
                return 0, 0
            ls, ln = dfs(root.left)
            rs, rn = dfs(root.right)
            s = root.val + ls + rs
            n = 1 + ln + rn
            nonlocal ans
            ans = max(ans, s / n)
            return s, n

        ans = 0
        dfs(root)
        return ans

def generate_test_case():
    solution = Solution()
    
    # Generate binary tree
    def create_tree(node_count):
        if node_count <= 0:
            return None
        root_val = random.randint(0, 100001)
        root = TreeNode(val=root_val)
        node_count -= 1
        left_node_count = random.randint(0, node_count)
        right_node_count = node_count - left_node_count
        root.left = create_tree(left_node_count)
        root.right = create_tree(right_node_count)
        return root
    
    root = create_tree(random.randint(1, 10))
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.maximumAverageSubtree(root)

    return root, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()
        assert solution.maximumAverageSubtree(root) == expected_result
        print(f"assert solution.maximumAverageSubtree({root}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.maximumAverageSubtree({root}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
