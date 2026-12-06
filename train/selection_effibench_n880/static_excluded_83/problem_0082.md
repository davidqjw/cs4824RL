# 82 — Remove Duplicates from Sorted List II

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["deleteDuplicates"]}`
- 检查结论：原始 test_case 在第 1 行、第 34 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>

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

Given the `head` of a sorted linked list, *delete all nodes that have duplicate numbers, leaving only distinct numbers from the original list*. Return *the linked list **sorted** as well*.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0000-0099/0082.Remove%20Duplicates%20from%20Sorted%20List%20II/images/linkedlist1.jpg)

```

**Input:** head = [1,2,3,3,4,4,5]
**Output:** [1,2,5]

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0000-0099/0082.Remove%20Duplicates%20from%20Sorted%20List%20II/images/linkedlist2.jpg)

```

**Input:** head = [1,1,1,2,3]
**Output:** [2,3]

```

 


**Constraints:**


* The number of nodes in the list is in the range `[0, 300]`.
* `-100 <= Node.val <= 100`
* The list is guaranteed to be **sorted** in ascending order.



````

## description（原始字段）

```html


<p>Given the <code>head</code> of a sorted linked list, <em>delete all nodes that have duplicate numbers, leaving only distinct numbers from the original list</em>. Return <em>the linked list <strong>sorted</strong> as well</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0000-0099/0082.Remove%20Duplicates%20from%20Sorted%20List%20II/images/linkedlist1.jpg" style="width: 500px; height: 142px;" />
<pre>
<strong>Input:</strong> head = [1,2,3,3,4,4,5]
<strong>Output:</strong> [1,2,5]
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0000-0099/0082.Remove%20Duplicates%20from%20Sorted%20List%20II/images/linkedlist2.jpg" style="width: 500px; height: 205px;" />
<pre>
<strong>Input:</strong> head = [1,1,1,2,3]
<strong>Output:</strong> [2,3]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the list is in the range <code>[0, 300]</code>.</li>
	<li><code>-100 &lt;= Node.val &lt;= 100</code></li>
	<li>The list is guaranteed to be <strong>sorted</strong> in ascending order.</li>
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
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = pre = ListNode(next=head)
        cur = head
        while cur:
            while cur.next and cur.next.val == cur.val:
                cur = cur.next
            if pre.next == cur:
                pre = cur
            else:
                pre.next = cur.next
            cur = cur.next
        return dummy.next

```

## test_case（原始字段）

```python
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e10>) == <__main__.ListNode object at 0x7f8f11494e10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f10>) == <__main__.ListNode object at 0x7f8f11494f10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494fd0>) == <__main__.ListNode object at 0x7f8f11494fd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494dd0>) == <__main__.ListNode object at 0x7f8f11494dd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f50>) == <__main__.ListNode object at 0x7f8f11494f50>
assert solution.deleteDuplicates(None) == None
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e10>) == <__main__.ListNode object at 0x7f8f11494e10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114950d0>) == <__main__.ListNode object at 0x7f8f114950d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e50>) == <__main__.ListNode object at 0x7f8f11494e50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495190>) == <__main__.ListNode object at 0x7f8f11495190>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d50>) == <__main__.ListNode object at 0x7f8f11494d50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f50>) == <__main__.ListNode object at 0x7f8f11494f50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494dd0>) == <__main__.ListNode object at 0x7f8f11494dd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494ed0>) == <__main__.ListNode object at 0x7f8f11494ed0>
assert solution.deleteDuplicates(None) == None
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495150>) == <__main__.ListNode object at 0x7f8f11495150>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495190>) == <__main__.ListNode object at 0x7f8f11495190>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495210>) == <__main__.ListNode object at 0x7f8f11495210>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f10>) == <__main__.ListNode object at 0x7f8f11494f10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e50>) == <__main__.ListNode object at 0x7f8f11494e50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495190>) == <__main__.ListNode object at 0x7f8f11495190>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495010>) == <__main__.ListNode object at 0x7f8f11495010>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e50>) == <__main__.ListNode object at 0x7f8f11494e50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f10>) == <__main__.ListNode object at 0x7f8f11494f10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114951d0>) == <__main__.ListNode object at 0x7f8f114951d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114950d0>) == <__main__.ListNode object at 0x7f8f114950d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495010>) == <__main__.ListNode object at 0x7f8f11495010>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494dd0>) == <__main__.ListNode object at 0x7f8f11494dd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495150>) == <__main__.ListNode object at 0x7f8f11495150>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114950d0>) == <__main__.ListNode object at 0x7f8f114950d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495050>) == <__main__.ListNode object at 0x7f8f11495050>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494ed0>) == <__main__.ListNode object at 0x7f8f11494ed0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d90>) == <__main__.ListNode object at 0x7f8f11494d90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495210>) == <__main__.ListNode object at 0x7f8f11495210>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114950d0>) == <__main__.ListNode object at 0x7f8f114950d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495010>) == <__main__.ListNode object at 0x7f8f11495010>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e10>) == <__main__.ListNode object at 0x7f8f11494e10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114951d0>) == <__main__.ListNode object at 0x7f8f114951d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f50>) == <__main__.ListNode object at 0x7f8f11494f50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d90>) == <__main__.ListNode object at 0x7f8f11494d90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494ed0>) == <__main__.ListNode object at 0x7f8f11494ed0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114951d0>) == <__main__.ListNode object at 0x7f8f114951d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d50>) == <__main__.ListNode object at 0x7f8f11494d50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495210>) == <__main__.ListNode object at 0x7f8f11495210>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114950d0>) == <__main__.ListNode object at 0x7f8f114950d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494ed0>) == <__main__.ListNode object at 0x7f8f11494ed0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494fd0>) == <__main__.ListNode object at 0x7f8f11494fd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495150>) == <__main__.ListNode object at 0x7f8f11495150>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e10>) == <__main__.ListNode object at 0x7f8f11494e10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495190>) == <__main__.ListNode object at 0x7f8f11495190>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114951d0>) == <__main__.ListNode object at 0x7f8f114951d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495110>) == <__main__.ListNode object at 0x7f8f11495110>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494dd0>) == <__main__.ListNode object at 0x7f8f11494dd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e90>) == <__main__.ListNode object at 0x7f8f11494e90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d90>) == <__main__.ListNode object at 0x7f8f11494d90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495050>) == <__main__.ListNode object at 0x7f8f11495050>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495110>) == <__main__.ListNode object at 0x7f8f11495110>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495210>) == <__main__.ListNode object at 0x7f8f11495210>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e50>) == <__main__.ListNode object at 0x7f8f11494e50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495250>) == <__main__.ListNode object at 0x7f8f11495250>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e10>) == <__main__.ListNode object at 0x7f8f11494e10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d90>) == <__main__.ListNode object at 0x7f8f11494d90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494fd0>) == <__main__.ListNode object at 0x7f8f11494fd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f10>) == <__main__.ListNode object at 0x7f8f11494f10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494e50>) == <__main__.ListNode object at 0x7f8f11494e50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495010>) == <__main__.ListNode object at 0x7f8f11495010>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494fd0>) == <__main__.ListNode object at 0x7f8f11494fd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d10>) == <__main__.ListNode object at 0x7f8f11494d10>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f114951d0>) == <__main__.ListNode object at 0x7f8f114951d0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494ed0>) == <__main__.ListNode object at 0x7f8f11494ed0>
assert solution.deleteDuplicates(None) == None
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494f90>) == <__main__.ListNode object at 0x7f8f11494f90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495250>) == <__main__.ListNode object at 0x7f8f11495250>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d50>) == <__main__.ListNode object at 0x7f8f11494d50>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
assert solution.deleteDuplicates(None) == None
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495010>) == <__main__.ListNode object at 0x7f8f11495010>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494d90>) == <__main__.ListNode object at 0x7f8f11494d90>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11494dd0>) == <__main__.ListNode object at 0x7f8f11494dd0>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495050>) == <__main__.ListNode object at 0x7f8f11495050>
assert solution.deleteDuplicates(<__main__.ListNode object at 0x7f8f11495090>) == <__main__.ListNode object at 0x7f8f11495090>
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = pre = ListNode(next=head)
        cur = head
        while cur:
            while cur.next and cur.next.val == cur.val:
                cur = cur.next
            if pre.next == cur:
                pre = cur
            else:
                pre.next = cur.next
            cur = cur.next
        return dummy.next

def generate_test_case():
    solution = Solution()

    # Generate test case
    nums = random.sample(range(1, 101), random.randint(0, 10))
    linked_list = None
    for num in nums[::-1]:
        linked_list = ListNode(num, linked_list)

    # Calculate the expected result using the provided Solution class
    expected_result = linked_list
    linked_list = solution.deleteDuplicates(linked_list)

    return linked_list, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        linked_list, expected_result = generate_test_case()
        solution = Solution()
        assert linked_list == expected_result
        test_case_generator_results.append(f"assert solution.deleteDuplicates({linked_list}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
