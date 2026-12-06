# 1530 — Number of Good Leaf Nodes Pairs

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["countPairs"]}`
- 检查结论：原始 test_case 在第 1 行、第 28 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858aaf4d0>, 8) == 1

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

You are given the `root` of a binary tree and an integer `distance`. A pair of two different **leaf** nodes of a binary tree is said to be good if the length of **the shortest path** between them is less than or equal to `distance`.


Return *the number of good leaf node pairs* in the tree.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1500-1599/1530.Number%20of%20Good%20Leaf%20Nodes%20Pairs/images/e1.jpg)

```

**Input:** root = [1,2,3,null,4], distance = 3
**Output:** 1
**Explanation:** The leaf nodes of the tree are 3 and 4 and the length of the shortest path between them is 3. This is the only good pair.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1500-1599/1530.Number%20of%20Good%20Leaf%20Nodes%20Pairs/images/e2.jpg)

```

**Input:** root = [1,2,3,4,5,6,7], distance = 3
**Output:** 2
**Explanation:** The good pairs are [4,5] and [6,7] with shortest path = 2. The pair [4,6] is not good because the length of ther shortest path between them is 4.

```

**Example 3:**



```

**Input:** root = [7,1,4,6,null,5,3,null,null,null,null,null,2], distance = 3
**Output:** 1
**Explanation:** The only good pair is [2,5].

```

 


**Constraints:**


* The number of nodes in the `tree` is in the range `[1, 210].`
* `1 <= Node.val <= 100`
* `1 <= distance <= 10`



````

## description（原始字段）

```html


<p>You are given the <code>root</code> of a binary tree and an integer <code>distance</code>. A pair of two different <strong>leaf</strong> nodes of a binary tree is said to be good if the length of <strong>the shortest path</strong> between them is less than or equal to <code>distance</code>.</p>

<p>Return <em>the number of good leaf node pairs</em> in the tree.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1500-1599/1530.Number%20of%20Good%20Leaf%20Nodes%20Pairs/images/e1.jpg" style="width: 250px; height: 250px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,null,4], distance = 3
<strong>Output:</strong> 1
<strong>Explanation:</strong> The leaf nodes of the tree are 3 and 4 and the length of the shortest path between them is 3. This is the only good pair.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1500-1599/1530.Number%20of%20Good%20Leaf%20Nodes%20Pairs/images/e2.jpg" style="width: 250px; height: 182px;" />
<pre>
<strong>Input:</strong> root = [1,2,3,4,5,6,7], distance = 3
<strong>Output:</strong> 2
<strong>Explanation:</strong> The good pairs are [4,5] and [6,7] with shortest path = 2. The pair [4,6] is not good because the length of ther shortest path between them is 4.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> root = [7,1,4,6,null,5,3,null,null,null,null,null,2], distance = 3
<strong>Output:</strong> 1
<strong>Explanation:</strong> The only good pair is [2,5].
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the <code>tree</code> is in the range <code>[1, 2<sup>10</sup>].</code></li>
	<li><code>1 &lt;= Node.val &lt;= 100</code></li>
	<li><code>1 &lt;= distance &lt;= 10</code></li>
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
    def countPairs(self, root: TreeNode, distance: int) -> int:
        def dfs(root, cnt, i):
            if root is None or i >= distance:
                return
            if root.left is None and root.right is None:
                cnt[i] += 1
                return
            dfs(root.left, cnt, i + 1)
            dfs(root.right, cnt, i + 1)

        if root is None:
            return 0
        ans = self.countPairs(root.left, distance) + self.countPairs(
            root.right, distance
        )
        cnt1 = Counter()
        cnt2 = Counter()
        dfs(root.left, cnt1, 1)
        dfs(root.right, cnt2, 1)

        for k1, v1 in cnt1.items():
            for k2, v2 in cnt2.items():
                if k1 + k2 <= distance:
                    ans += v1 * v2
        return ans

```

## test_case（原始字段）

```python
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858aaf4d0>, 8) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0d450>, 7) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0e150>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0e1d0>, 10) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0f090>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0f090>, 3) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0f110>, 5) == 3
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0e750>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0f790>, 2) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b0fe50>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b20050>, 5) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b20050>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b20050>, 9) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b20090>, 5) == 1
assert solution.countPairs(<__main__.TreeNode object at 0x7f5858b20090>, 6) == 1
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def countPairs(self, root, distance):
        def dfs(root, cnt, i):
            if root is None or i >= distance:
                return
            if root.left is None and root.right is None:
                cnt[i] += 1
                return
            dfs(root.left, cnt, i + 1)
            dfs(root.right, cnt, i + 1)

        if root is None:
            return 0
        ans = self.countPairs(root.left, distance) + self.countPairs(
            root.right, distance
        )
        cnt1 = Counter()
        cnt2 = Counter()
        dfs(root.left, cnt1, 1)
        dfs(root.right, cnt2, 1)

        for k1, v1 in cnt1.items():
            for k2, v2 in cnt2.items():
                if k1 + k2 <= distance:
                    ans += v1 * v2
        return ans

def generate_test_case():
    solution = Solution()

    # Generate random binary tree
    root = generate_tree(random.randint(1, 10))
  
    # Generate random distance
    distance = random.randint(1, 10)

    # Calculate the expected result using the provided Solution class
    expected_result = solution.countPairs(root, distance)

    return root, distance, expected_result

def generate_tree(nodes):
    def helper(node_values, index):
        if index >= len(node_values) or node_values[index] is None:
            return None
        node = TreeNode(node_values[index])
        node.left = helper(node_values, 2 * index + 1)
        node.right = helper(node_values, 2 * index + 2)
        return node
    
    node_values = []
    for i in range(nodes):
        if random.randint(0, 1) == 0:
            node_values.append(random.randint(1, 100))
        else:
            node_values.append(None)
    
    return helper(node_values, 0)

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root, distance, expected_result = generate_test_case()
        solution = Solution()
        assert solution.countPairs(root, distance) == expected_result
        if expected_result != 0:
            print(f"assert solution.countPairs({root}, {distance}) == {expected_result}")
            test_case_generator_results.append(f"assert solution.countPairs({root}, {distance}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
