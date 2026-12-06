# 1721 — Swapping Nodes in a Linked List

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["swapNodes"]}`
- 检查结论：原始 test_case 在第 1 行、第 39 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84d90>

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

You are given the `head` of a linked list, and an integer `k`.


Return *the head of the linked list after **swapping** the values of the* `kth` *node from the beginning and the* `kth` *node from the end (the list is **1-indexed**).*


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1700-1799/1721.Swapping%20Nodes%20in%20a%20Linked%20List/images/linked1.jpg)

```

**Input:** head = [1,2,3,4,5], k = 2
**Output:** [1,4,3,2,5]

```

**Example 2:**



```

**Input:** head = [7,9,6,6,7,8,3,0,9,5], k = 5
**Output:** [7,9,6,6,8,7,3,0,9,5]

```

 


**Constraints:**


* The number of nodes in the list is `n`.
* `1 <= k <= n <= 105`
* `0 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>You are given the <code>head</code> of a linked list, and an integer <code>k</code>.</p>

<p>Return <em>the head of the linked list after <strong>swapping</strong> the values of the </em><code>k<sup>th</sup></code> <em>node from the beginning and the </em><code>k<sup>th</sup></code> <em>node from the end (the list is <strong>1-indexed</strong>).</em></p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1700-1799/1721.Swapping%20Nodes%20in%20a%20Linked%20List/images/linked1.jpg" style="width: 400px; height: 112px;" />
<pre>
<strong>Input:</strong> head = [1,2,3,4,5], k = 2
<strong>Output:</strong> [1,4,3,2,5]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> head = [7,9,6,6,7,8,3,0,9,5], k = 5
<strong>Output:</strong> [7,9,6,6,8,7,3,0,9,5]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the list is <code>n</code>.</li>
	<li><code>1 &lt;= k &lt;= n &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= Node.val &lt;= 100</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fast = slow = head
        for _ in range(k - 1):
            fast = fast.next
        p = fast
        while fast.next:
            fast, slow = fast.next, slow.next
        q = slow
        p.val, q.val = q.val, p.val
        return head

```

## test_case（原始字段）

```python
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84d90>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84e10>
assert solution.swapNodes(head, 7) == <__main__.ListNode object at 0x7f39cba85190>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85210>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84e90>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85250>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85190>
assert solution.swapNodes(head, 8) == <__main__.ListNode object at 0x7f39cba84f10>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba851d0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84fd0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 10) == <__main__.ListNode object at 0x7f39cba85090>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85190>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84e90>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba85010>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba84e10>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba85210>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85250>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba851d0>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 7) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84f10>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85010>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84fd0>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84d90>
assert solution.swapNodes(head, 7) == <__main__.ListNode object at 0x7f39cba85090>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84fd0>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba85210>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba85290>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba851d0>
assert solution.swapNodes(head, 8) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba85210>
assert solution.swapNodes(head, 8) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 5) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84ed0>
assert solution.swapNodes(head, 10) == <__main__.ListNode object at 0x7f39cba84e90>
assert solution.swapNodes(head, 8) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 7) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85090>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba85250>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85050>
assert solution.swapNodes(head, 7) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84fd0>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84d90>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84e90>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba851d0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85210>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba85190>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85250>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84f50>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84e90>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84d90>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84dd0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 6) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85290>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba850d0>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba85190>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84e10>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84d90>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba85250>
assert solution.swapNodes(head, 1) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 8) == <__main__.ListNode object at 0x7f39cba85110>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85150>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba851d0>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba84e10>
assert solution.swapNodes(head, 4) == <__main__.ListNode object at 0x7f39cba84d50>
assert solution.swapNodes(head, 3) == <__main__.ListNode object at 0x7f39cba84e50>
assert solution.swapNodes(head, 2) == <__main__.ListNode object at 0x7f39cba85190>
```

## test_case_generator（原始字段）

```python

import random

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fast = slow = head
        for _ in range(k - 1):
            fast = fast.next
        p = fast
        while fast.next:
            fast, slow = fast.next, slow.next
        q = slow
        p.val, q.val = q.val, p.val
        return head

def generate_test_case():
    solution = Solution()
    
    # Generate the linked list
    nums = random.sample(range(1, 101), random.randint(2, 10))
    head = ListNode(nums[0])
    curr = head
    for num in nums[1:]:
        curr.next = ListNode(num)
        curr = curr.next
    
    # Generate a random target k
    k = random.randint(1, len(nums))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.swapNodes(head, k)

    return head, k, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        head, k, expected_result = generate_test_case()
        solution = Solution()
        assert solution.swapNodes(head, k) == expected_result
        if expected_result is not None:
            print(f"assert solution.swapNodes(head, {k}) == {expected_result}")
            test_case_generator_results.append(f"assert solution.swapNodes(head, {k}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
