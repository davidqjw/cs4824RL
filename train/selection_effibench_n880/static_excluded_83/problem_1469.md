# 1469 — Find All The Lonely Nodes

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["getLonelyNodes"]}`
- 检查结论：原始 test_case 在第 1 行、第 32 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec48ed0>) == [672978]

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

In a binary tree, a **lonely** node is a node that is the only child of its parent node. The root of the tree is not lonely because it does not have a parent node.


Given the `root` of a binary tree, return *an array containing the values of all lonely nodes* in the tree. Return the list **in any order**.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/e1.png)

```

**Input:** root = [1,2,3,null,4]
**Output:** [4]
**Explanation:** Light blue node is the only lonely node.
Node 1 is the root and is not lonely.
Nodes 2 and 3 have the same parent and are not lonely.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/e2.png)

```

**Input:** root = [7,1,4,6,null,5,3,null,null,null,null,null,2]
**Output:** [6,2]
**Explanation:** Light blue nodes are lonely nodes.
Please remember that order doesn't matter, [2,6] is also an acceptable answer.

```

**Example 3:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/tree.png)

```

**Input:** root = [11,99,88,77,null,null,66,55,null,null,44,33,null,null,22]
**Output:** [77,55,33,66,44,22]
**Explanation:** Nodes 99 and 88 share the same parent. Node 11 is the root.
All other nodes are lonely.

```

 


**Constraints:**


* The number of nodes in the `tree` is in the range `[1, 1000].`
* `1 <= Node.val <= 106`



````

## description（原始字段）

```html


<p>In a binary tree, a <strong>lonely</strong> node is a node that is the only child of its parent node. The root of the tree is not lonely because it does not have a parent node.</p>

<p>Given the <code>root</code> of a binary tree, return <em>an array containing the values of all lonely nodes</em> in the tree. Return the list <strong>in any order</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/e1.png" style="width: 203px; height: 202px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,null,4]
<strong>Output:</strong> [4]
<strong>Explanation:</strong> Light blue node is the only lonely node.
Node 1 is the root and is not lonely.
Nodes 2 and 3 have the same parent and are not lonely.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/e2.png" style="width: 442px; height: 282px;" />
<pre>
<strong>Input:</strong> root = [7,1,4,6,null,5,3,null,null,null,null,null,2]
<strong>Output:</strong> [6,2]
<strong>Explanation:</strong> Light blue nodes are lonely nodes.
Please remember that order doesn&#39;t matter, [2,6] is also an acceptable answer.
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1400-1499/1469.Find%20All%20The%20Lonely%20Nodes/images/tree.png" style="width: 363px; height: 202px;" />
<pre>
<strong>
Input:</strong> root = [11,99,88,77,null,null,66,55,null,null,44,33,null,null,22]
<strong>Output:</strong> [77,55,33,66,44,22]
<strong>Explanation:</strong> Nodes 99 and 88 share the same parent. Node 11 is the root.
All other nodes are lonely.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the <code>tree</code> is in the range <code>[1, 1000].</code></li>
	<li><code>1 &lt;= Node.val &lt;= 10<sup>6</sup></code></li>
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
    def getLonelyNodes(self, root: Optional[TreeNode]) -> List[int]:
        def dfs(root):
            if root is None or (root.left is None and root.right is None):
                return
            if root.left is None:
                ans.append(root.right.val)
            if root.right is None:
                ans.append(root.left.val)
            dfs(root.left)
            dfs(root.right)

        ans = []
        dfs(root)
        return ans

```

## test_case（原始字段）

```python
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec48ed0>) == [672978]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5bcd0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec48ed0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5bd50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e390>) == [823605]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5bf50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e310>) == [366440]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec6c850>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec680d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec6ca10>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec49610>) == [750238]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5bf50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e090>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e2d0>) == [12893]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4bed0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8ed50>) == [743065]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeea469d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec77550>) == [315960]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5f290>) == [751313]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5efd0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8ed50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec613d0>) == [962905]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeea4c6d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeea4cad0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f610>) == [17359]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec49a90>) == [372820]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4bed0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec49a90>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed9a450>) == [951767]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f590>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed98b50>) == [11365]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f6d0>) == [464251]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4b810>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4b490>) == [708093]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a590>) == [814842]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f4d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5d990>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5f8d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5ff50>) == [861266]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb36d0>) == [217872]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4b150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f6d0>) == [55640]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec6bb50>) == [988425]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed983d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb3810>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed9b290>) == [314766]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f250>) == [209271]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb0b10>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec6a110>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a010>) == [497658]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88150>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4bf10>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec53650>) == [790053]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec53790>) == [333919]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb1350>) == [424713]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8ed50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb1350>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb1450>) == [143541]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb3e50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed99cd0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb05d0>) == [191810]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5cc50>) == [444078]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb3810>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f890>) == [746425]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88050>) == [270304]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb0910>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec53dd0>) == [573429]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4b950>) == [10364]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a050>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed9ab90>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a690>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeedb37d0>) == [323765]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeea4d890>) == [386861]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed86590>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed9a790>) == [739931]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeea4d8d0>) == [687569]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88050>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f250>) == [257971]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4af50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec64890>) == [526848]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec64910>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec646d0>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed98a50>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88050>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed98a50>) == [599502]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed99050>) == [865997]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5de90>) == [541757]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f510>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4b1d0>) == [121176]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f590>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeed8f610>) == [14090]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec5e910>) == []
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeeb88150>) == [708509]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4ff50>) == [424595]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec57dd0>) == [174228]
assert solution.getLonelyNodes(<__main__.TreeNode object at 0x7efeeec4a090>) == []
```

## test_case_generator（原始字段）

```python

import random

# Test case generator for the given task
def generate_test_case():
    solution = Solution()

    # Generate a binary tree with random values
    root = generate_binary_tree()

    # Calculate the expected result using the provided Solution class
    expected_result = solution.getLonelyNodes(root)

    return root, expected_result

# Helper function to generate a binary tree
def generate_binary_tree():
    # Generate a random number between 1 and 1000 for the number of nodes
    num_nodes = random.randint(1, 1000)

    # Generate random values for the nodes
    values = random.sample(range(1, 1000001), num_nodes)

    # Create TreeNode objects for each value
    nodes = [TreeNode(val) for val in values]

    # Connect the nodes to create a binary tree
    for i in range(num_nodes):
        if i * 2 + 1 < num_nodes:
            nodes[i].left = nodes[i * 2 + 1]
        if i * 2 + 2 < num_nodes:
            nodes[i].right = nodes[i * 2 + 2]

    # Return the root of the binary tree
    return nodes[0]

# Test function that generates and tests multiple test cases
def test_generated_test_cases(num_tests):
    test_case_generator_results = []

    for i in range(num_tests):
        root, expected_result = generate_test_case()
        solution = Solution()

        # Construct the test case in the desired format
        test_case = f"assert solution.getLonelyNodes({root}) == {expected_result}"

        # Print the test case for reference
        print(test_case)

        # Append the test case to the list
        test_case_generator_results.append(test_case)

    return test_case_generator_results

if __name__ == "__main__":
    # Number of test cases to generate
    num_tests = 100

    # Generate and test the test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
