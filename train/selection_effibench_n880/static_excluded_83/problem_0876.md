# 876 — Middle of the Linked List

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["middleNode"]}`
- 检查结论：原始 test_case 在第 1 行、第 28 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [55, 21, 27, 80, 59, 31, 83, 35, 54, 17, 45, 81, 99]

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

Given the `head` of a singly linked list, return *the middle node of the linked list*.


If there are two middle nodes, return **the second middle** node.


 


**Example 1:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0876.Middle%20of%20the%20Linked%20List/images/lc-midlist1.jpg)

```

**Input:** head = [1,2,3,4,5]
**Output:** [3,4,5]
**Explanation:** The middle node of the list is node 3.

```

**Example 2:**


![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0876.Middle%20of%20the%20Linked%20List/images/lc-midlist2.jpg)

```

**Input:** head = [1,2,3,4,5,6]
**Output:** [4,5,6]
**Explanation:** Since the list has two middle nodes with values 3 and 4, we return the second one.

```

 


**Constraints:**


* The number of nodes in the list is in the range `[1, 100]`.
* `1 <= Node.val <= 100`



````

## description（原始字段）

```html


<p>Given the <code>head</code> of a singly linked list, return <em>the middle node of the linked list</em>.</p>

<p>If there are two middle nodes, return <strong>the second middle</strong> node.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0876.Middle%20of%20the%20Linked%20List/images/lc-midlist1.jpg" style="width: 544px; height: 65px;" />
<pre>
<strong>Input:</strong> head = [1,2,3,4,5]
<strong>Output:</strong> [3,4,5]
<strong>Explanation:</strong> The middle node of the list is node 3.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0800-0899/0876.Middle%20of%20the%20Linked%20List/images/lc-midlist2.jpg" style="width: 664px; height: 65px;" />
<pre>
<strong>Input:</strong> head = [1,2,3,4,5,6]
<strong>Output:</strong> [4,5,6]
<strong>Explanation:</strong> Since the list has two middle nodes with values 3 and 4, we return the second one.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in the list is in the range <code>[1, 100]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 100</code></li>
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
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        return slow

```

## test_case（原始字段）

```python
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [55, 21, 27, 80, 59, 31, 83, 35, 54, 17, 45, 81, 99]
assert solution.middleNode(<__main__.ListNode object at 0x7f94242b9410>) == [101, 20, 53, 36, 53, 6, 63, 23, 19, 57, 50, 82, 10, 32, 60, 50, 57, 16, 60, 76, 13, 99, 94, 44]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [6, 17, 22, 21, 51, 49, 92, 45, 25, 10, 2, 22, 14, 15, 29, 8, 68, 70, 28, 45, 56, 58, 57, 75, 20, 44, 46, 11, 92]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [87, 78, 39, 39, 45]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [71, 17, 27, 77, 98, 19, 19]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [9, 83, 53, 12, 81, 54, 5, 64, 14, 40, 87, 70, 23, 99, 93, 44, 3, 49, 34, 72, 86, 6, 48, 60, 5, 78, 38, 53, 1, 80, 20, 12, 76, 54, 21, 17, 49, 58, 9, 58, 68, 64, 28, 67, 2, 43, 18, 75]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [35, 78, 50, 1, 69, 66, 4, 26, 65, 39, 2, 65, 1, 30, 77, 59, 12, 26, 73, 29, 59, 26, 26, 91, 87, 94, 62, 78, 57, 20, 45, 97, 30, 54, 1, 9, 33, 64, 34, 44, 64, 3, 28, 34, 58, 11, 42, 74]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424239490>) == [39, 99, 58, 26, 13, 77, 88, 17, 72, 6, 19, 82, 89, 92, 13, 61, 87, 49, 43, 6, 53, 92, 14, 32, 84, 7, 68, 36, 55, 68, 62, 80, 75, 91, 60, 85, 99, 43, 48]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [6, 72, 92, 97, 32, 15, 51, 90, 39, 20, 88, 48, 51, 53, 68, 93, 80, 26, 58, 58, 18, 40, 45, 15]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [93, 7, 41, 68, 63, 85, 84, 64, 32, 37, 54, 19, 27, 100, 4, 95, 4, 25, 69, 18]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [76, 46, 49, 12, 92, 52, 58, 63, 58, 41, 23, 83, 58, 67, 100, 94, 88, 98, 61, 41, 45, 75, 22, 35, 96, 62, 7, 14, 11, 50, 51, 18, 13, 1, 82, 32, 73, 32, 33, 57, 15, 79, 51, 8]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [97, 12, 49, 68, 26, 48, 36, 41, 72, 79, 28, 15, 59, 80, 50, 22, 65, 54, 96, 26, 39, 68, 66, 76, 17, 6, 8, 29, 94, 100, 28, 4, 89]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [54, 85, 92, 31, 53, 81, 31, 101, 50, 53, 19, 96, 98]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [51, 45, 80, 69, 1, 96, 40, 10, 86, 41, 5, 47, 35, 58, 43, 40, 98, 77, 65, 3, 74, 38, 81, 90, 2, 94, 68, 29, 19]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [85, 55, 84, 80, 16, 100, 40, 81, 6, 58, 45, 47, 21, 75, 64, 47, 75, 1, 29, 41, 13, 98, 17, 30, 55, 70, 62, 71, 30, 17, 86, 35, 71, 22, 97, 35]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [83, 55, 1, 26, 70, 64, 100, 46, 20, 25, 11, 31, 9, 70, 76, 2, 57, 64, 61, 37, 5, 57, 84]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [19, 70, 59, 62, 81, 95, 84, 42, 6, 93, 83, 97, 38, 35, 71, 80, 38, 28, 53, 21, 46, 84, 51, 9, 91, 20, 54]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [76, 80, 86, 73, 21, 22, 25, 28, 28, 57, 39, 82, 69, 38, 88, 52, 16, 3, 64, 77, 35, 25, 21, 29, 2, 46, 88, 100, 95, 39, 100, 9, 4, 6]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [97, 26, 76, 31, 44, 19, 79, 91, 7, 81, 61, 13, 70]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [32, 15, 88, 10, 66, 91, 7, 101, 65, 57, 79, 81, 11, 8, 56, 52, 19, 39, 12, 31, 17, 82, 32, 4, 13, 97, 34, 17, 2, 23, 97, 37, 88, 70, 52, 94, 90, 11, 39, 49, 24, 100, 75, 20, 3, 81, 43]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [67]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [89, 14, 81, 95, 94, 54, 24, 34, 75, 25, 1, 77, 35, 29, 61, 9, 68, 89, 83, 99, 41, 66, 30, 36, 46, 2, 60, 31, 97, 94, 76, 75, 36, 4, 77, 92, 23, 97, 13, 45, 92, 24, 54, 69, 75]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [29, 84, 38, 78, 13, 94, 16, 78, 25, 88, 94, 93, 59, 13, 76, 56, 40, 89, 4, 18, 97, 76, 6, 4, 60, 37, 82, 34, 72, 97, 18, 5, 13, 54]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [30, 72, 13, 70, 37, 76, 22, 49, 79, 60, 78, 63, 14, 16, 84, 44, 94, 77, 66, 55, 34, 13, 9, 16, 10, 49, 47, 60, 94, 12, 1, 54, 80, 45, 70, 37, 75, 20, 49, 84, 65]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [47, 21, 16, 90, 30, 70, 92, 74, 80, 48, 42, 95, 78, 60]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [11, 56, 69, 17, 54, 65, 35, 1, 32, 36, 43, 44, 74, 75, 30, 57, 43, 32, 41, 40, 74, 62, 14, 93, 7, 73, 1, 97, 30, 87, 6, 47, 28, 89, 20, 98, 75, 81, 72]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [37, 94, 79, 46, 12, 9, 67, 17, 37, 2, 89, 25]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [100, 12, 81, 95, 3, 35, 100, 27, 48, 59, 2, 96, 12, 46, 52, 62, 29, 57, 33, 95, 88]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [13, 11, 18, 95, 78, 82, 95, 80, 30, 73, 74, 36, 24, 80, 11, 13, 22, 20, 7, 87, 99, 2, 35, 9, 36, 92, 84, 17, 97, 20, 81, 79, 92, 73, 95, 82, 85, 81, 94, 80, 53, 70, 87, 85, 28, 82, 85, 86, 93, 74]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [68, 75, 98, 40, 54, 73, 19, 11, 44, 69, 89, 79, 38, 18, 76, 72, 56, 74, 94, 7, 10, 31, 53, 92, 49, 68, 14, 7, 74, 90, 1, 52, 4, 96, 57, 36]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [44, 53, 47, 44, 43, 17, 80, 9, 6]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [87, 8, 60, 79, 48, 11, 87, 28, 81, 46, 91, 74, 75, 75, 50, 38, 20, 64, 99, 88, 30, 84, 95, 15, 14, 100, 63, 69, 71, 8, 40, 4, 21, 25, 98, 12, 80, 25, 6]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [40, 90, 50, 29, 91, 49, 27, 48, 67, 57, 2]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [64, 90, 73, 64, 77, 89, 101, 71, 91, 28, 101, 60, 94, 56]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [37, 36, 1, 93, 79, 17, 91, 99, 90, 97, 92, 78, 99, 49, 68, 67, 34, 83, 63, 98, 87, 24, 31, 17, 38, 85, 6, 74, 58, 6, 81, 13]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [41, 90, 63, 87, 57, 14, 83, 71, 88, 56, 48, 3, 84, 65, 29, 63, 89, 8, 27, 19, 23, 73, 65, 28, 25, 58, 8, 49, 79, 12, 92, 99, 76, 98, 95, 3, 19, 31, 78, 3, 13, 95, 74, 101]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [49, 8, 83, 60, 16, 31, 86, 84, 38, 79, 15]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [72, 38, 98, 40, 76, 22, 82, 1, 101, 14, 100, 42, 87, 63, 64, 15, 10, 27, 5, 11, 65, 77, 98, 56, 74, 23, 24, 98, 18, 64]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [56, 89, 31, 97, 21, 6, 7, 51, 84, 39, 11, 9, 83, 100, 1, 63, 29, 96, 14, 2, 77, 12, 72, 60]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [45, 62, 54, 59, 77, 97, 40, 88, 83, 34, 37, 51, 94, 33, 71, 38, 55, 90, 44, 46, 46, 60, 9, 54, 48, 4, 98, 76, 21, 77, 49, 28, 44, 88, 42, 81, 62, 91, 96, 59, 35, 68, 81, 55, 10, 31]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [62, 15, 7, 90, 78, 65, 10, 58, 15, 69, 14, 73, 77, 11, 96, 19, 34, 101, 55, 15, 36, 75, 100, 3, 9, 91, 48, 41]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [97, 67, 52, 96, 23, 44, 1, 45, 82, 59, 56, 30, 36, 74, 49, 72, 57, 20, 21, 43, 90, 71, 49, 68, 53, 7, 97, 95, 48, 27, 13, 24, 11, 67, 79, 2, 99, 81, 4, 30, 46, 19, 90, 74, 78, 81, 66, 59, 75]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [49, 83, 10, 8, 99, 5, 32, 15, 88, 7, 100, 96, 92, 6, 56, 10, 4, 63, 22, 86, 79, 67, 14, 26, 90, 21, 29, 23, 72, 56, 60, 7, 56, 63, 26]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [19, 75, 51, 29, 19, 68, 36, 82, 20, 54, 4, 60, 80, 55, 25, 79, 8, 69, 68, 36, 43, 31, 42, 90, 23]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [4, 20, 17, 56, 98, 50, 68, 10, 69, 46, 42, 74, 38, 65, 93, 58, 16, 10, 26, 48, 78, 12, 88, 100, 7, 9, 75, 92, 25, 89, 45, 18]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [68, 10, 78, 41, 78, 85, 82, 76, 99, 63, 27, 30, 93, 42, 49, 67, 51, 4, 77, 97, 49, 82, 65, 65, 97, 54, 53, 20, 91, 76, 68, 68]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [10, 89, 93, 67, 100, 45, 47, 80, 59, 82, 3, 6, 89, 22, 21, 59, 17, 20, 76, 29, 50, 65, 89, 26, 99, 7, 45, 93, 29, 70, 10, 99, 38]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [25, 38, 47, 25, 69, 84, 19, 101, 79, 56, 82, 46, 61, 23, 25, 22, 83, 82, 95, 31]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [70, 94, 65, 41, 63, 4, 20, 92, 28, 47, 80, 8, 46, 61, 32, 100, 80, 61, 39, 72, 7]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [28, 3, 82, 50, 83, 17, 27, 37, 65, 93, 45, 41, 60, 32, 38, 42, 43, 78, 71, 37, 56, 81, 34, 69, 36, 66, 86, 71, 41, 101, 4, 58, 22, 25, 86, 89, 15, 34, 44, 83, 65, 43, 64]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [46, 30, 88, 76, 52, 84, 84, 62, 27, 2, 57, 90, 100, 16, 53, 43, 18, 85, 43, 96, 25, 97, 54, 82, 87, 93, 27, 54]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [57, 20, 4, 23, 52, 43, 50, 81, 34, 92, 84, 85, 94, 81, 28, 75, 67, 57, 46, 20, 59, 97, 28, 68, 74, 14, 54, 72, 90, 37, 2, 63, 38, 29, 89, 5, 49, 21, 85, 79, 69, 57, 100, 2, 96, 32, 76, 5, 32]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [13, 16, 18, 88, 99, 66, 14, 2, 68]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [88]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [46, 94, 28, 30, 3]
assert solution.middleNode(<__main__.ListNode object at 0x7f94242baad0>) == [70, 13, 14, 83, 79]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [15, 37, 59, 11, 62, 40, 59, 43, 86, 97, 98, 85, 8, 13, 51, 20, 6, 57, 35, 15, 52, 70, 37, 96, 54]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [84, 71, 60, 7, 88, 4, 81, 82, 22, 34, 43, 60, 15, 16, 51, 16, 38, 26, 51, 2]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [40, 63, 22, 49, 94, 41, 33, 1, 44, 3, 31, 19, 43, 34, 96, 54, 3, 82, 33, 25, 32, 75, 20, 75, 13, 28, 55, 53, 80, 42, 62]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [46, 82, 58, 54, 61, 32, 46, 54, 38, 83, 42, 56, 72, 29, 95, 29, 100, 76, 42, 30, 69, 58, 60, 72, 82, 48, 84, 46, 1]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [8, 95, 80, 59, 42, 91, 20, 61, 32, 23, 17, 89, 51, 86, 95, 30, 1, 58, 31, 70]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [67, 53, 24, 23, 10, 75, 8, 34, 71, 30, 66, 88, 74, 9, 98, 30, 79, 86, 19, 28, 9, 69, 43, 11, 3, 23, 20, 54]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [92, 5, 22, 85, 84, 31, 31, 46, 9, 51, 95, 37, 90, 82, 30, 9, 68, 96, 29, 98, 66, 13, 32, 57, 15, 39, 29, 37, 88, 29, 52, 93, 15, 27, 40, 15, 93, 77, 58, 89, 16, 9, 44, 17, 89, 71, 101, 50, 2]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [21, 74, 54, 26, 1, 90, 90]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [40]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [90, 16, 77, 33, 73, 56, 36, 80, 18, 40, 25, 64, 17, 50, 60, 5, 70, 15, 85]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [93, 53, 57, 23, 27, 46, 53, 88, 2]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [10, 10, 9, 2, 11, 14, 28, 73, 38, 58, 18, 52, 97, 7, 32, 4, 68, 94, 30, 17, 68, 92, 35, 3, 101, 88, 76, 68, 20, 51, 87, 51, 62, 14]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [34, 37, 28, 15, 2, 11, 84, 68, 35, 47, 63, 3, 8, 49, 49, 43, 94, 100, 66, 24, 44, 9, 79, 2, 27, 87, 7, 16, 13, 52, 95, 11, 24, 99, 9, 68, 1, 81, 47, 32, 64]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [53]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [76, 47, 76, 43, 19, 30, 53, 66, 41, 89, 52, 54, 37, 62, 98, 51, 19, 73, 78, 52, 36, 49, 39, 85, 91, 32, 17, 33]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [26, 80, 28, 62, 23, 83, 63, 8, 38, 71, 101, 72, 100, 16, 94, 32, 66]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [19, 56, 15, 83, 44, 61, 52, 69, 24, 10, 39, 77, 94, 97, 19, 52, 30, 81, 45, 18, 56, 99, 60, 21, 37]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [9, 40, 39, 54, 64, 23, 74, 54, 28, 20, 38, 21, 22, 94, 9, 88, 41, 16, 21, 54, 37, 98, 7, 42, 46, 22, 86, 74]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [40, 85, 8, 70, 53, 48, 93, 16, 22, 9, 10, 18, 85, 9, 87, 95, 64, 8, 89, 32, 81, 83, 87, 72, 5, 46, 46, 8, 85, 72, 34, 37, 96, 80, 38, 37, 59, 61, 52, 38, 87, 95, 32, 34, 62, 71, 39, 101, 41, 43]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [86, 65, 46, 72, 87, 89, 93, 29, 71, 69, 49, 74, 73, 27]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [43, 61, 70, 26, 60, 7, 30, 54, 29, 66, 8, 90, 16, 34, 57, 52, 3, 11, 39, 3, 57, 74, 21, 63, 80, 86, 69, 21, 96, 65, 46, 4, 82, 2, 72, 23, 86, 49, 39, 55, 14, 66, 56, 61, 75]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [79, 3, 37, 1, 51, 100, 67, 10, 8, 87, 83, 32, 92, 24, 42, 63, 3, 33, 43, 63, 12, 52, 62, 74, 79]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [99, 50, 10, 54, 36, 47, 72, 52, 17, 39, 38, 51, 75, 58, 53, 61, 98, 80, 87, 63, 84, 15, 77, 12, 84, 52, 2, 27, 51, 62, 101, 31, 88, 30, 29, 9, 14, 81, 90, 99, 97, 37, 12, 21, 91, 43, 21, 13, 27, 78]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424325d50>) == [76, 82, 101, 6, 41, 21, 62, 92, 55, 68, 47, 90, 96, 41, 59, 94, 30, 92, 48, 33, 64, 36, 22, 83, 88, 71, 87, 84, 49, 8, 1, 97, 39, 48, 75, 25, 17, 39, 6, 29, 80, 25]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [44]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424257410>) == [35, 83, 80, 11, 31, 20, 89, 54, 75, 23, 38, 94, 83, 25, 18, 2, 29, 84, 63, 35, 76, 91, 82, 23, 27]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [96, 35, 51, 2, 90, 37, 4, 52, 61, 47, 2, 95, 77, 89, 31, 82, 85, 75, 90, 91, 80, 45, 69, 89, 29, 5, 71, 11, 36, 10, 97]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [55, 98, 48, 39, 1, 19, 75, 34, 84, 42, 44, 56, 64, 29, 9, 46]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [87, 25, 35]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [94, 88, 85, 51, 1, 37, 50, 100, 48, 89, 39, 51, 68, 2, 81, 66, 66, 98, 94, 79, 72, 27, 44, 16, 58, 100, 61]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [30, 45, 88, 80, 24, 37, 61, 63, 86, 43, 44]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [15, 5, 38, 50, 20, 22, 97, 70, 79, 19, 68, 92, 13, 3, 19, 83, 42, 68, 16, 54, 66, 81, 84, 33, 85, 91, 20, 56, 8, 13, 22, 74, 25, 33, 32, 88, 77, 15, 54, 9, 79, 37, 3, 95, 21, 7, 63]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424239490>) == [61, 42, 57, 14, 42, 16, 86, 56, 73, 100, 43, 44, 4, 70, 87, 38, 21]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [98, 50, 25, 78, 60, 39, 85, 50, 95, 1, 90, 74, 93, 13, 35, 47, 6, 66, 91, 61, 96, 18, 100, 47, 71, 87, 30, 33]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [20, 86, 15, 99, 50, 75, 43, 87, 3, 96, 47, 72, 64, 94, 76, 88, 83, 27, 35, 8, 32, 88, 99, 18, 76, 73, 33, 64, 12, 89, 58, 7, 18, 49, 90, 96, 26, 68, 51, 34, 61, 96, 60, 29, 74, 94]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [71, 32, 47, 89, 85, 8, 67, 66, 76, 73, 26, 82, 24, 38, 101, 54, 93, 5, 101, 96, 66, 89, 30, 23, 28, 101, 14, 88, 74, 74, 80, 25]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [90, 15, 37, 2, 82, 13, 55, 12, 18, 89, 92, 16]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [74, 4, 41, 24, 46, 83, 55, 101, 46, 16, 75, 41, 26, 63, 8, 52, 26, 12, 98, 32, 68, 92, 17, 51, 4, 92, 50, 86, 14, 52, 60, 71, 37, 65, 41, 90, 99, 73, 13, 9]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424239490>) == [60, 41, 41, 54, 85, 97, 85, 10, 52, 18, 76, 89, 79, 89, 7, 93, 83, 27, 3, 32, 90, 68, 2, 30, 14, 50, 97, 70, 46, 68, 42, 5, 101, 77, 75, 37, 41, 27, 54, 94, 41, 31, 83, 8, 61, 26, 98, 39, 5, 7]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292990>) == [43, 24, 5, 15, 21, 30, 34, 54, 38, 49, 24, 82, 39, 100, 6, 82, 8, 88, 53, 25, 46, 28, 66, 71, 93, 28, 20, 87, 100, 26, 7, 33, 83, 60, 86, 62, 66, 82, 49, 21, 59, 60, 16]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [34, 39, 7, 44, 79, 10, 1, 84, 80, 4, 86, 12, 80, 71, 79, 45, 57, 80, 26, 43, 63, 52]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292550>) == [59, 48, 31, 47, 18, 79, 85, 76, 55, 4, 34, 62, 85, 10, 28, 5, 28, 98, 35, 39, 67, 76, 62]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292590>) == [5, 43, 77, 100, 39, 15, 5, 19, 74, 66, 100, 19, 35, 33, 54, 36, 36, 11, 94, 75, 35, 43, 10, 96, 47, 32, 56, 21, 3, 19, 90, 59, 34, 59, 2, 68, 3, 66, 33, 35, 76, 72, 9]
assert solution.middleNode(<__main__.ListNode object at 0x7f9424292950>) == [11, 36, 11, 101, 78, 7, 50, 88, 4, 87, 62, 94, 46, 91, 89, 79, 68, 80, 56, 79, 87, 75, 84, 10, 79, 6, 88, 48, 94, 89, 42]
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def middleNode(self, head):
        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        return slow

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def generate_test_case():
    solution = Solution()
    
    # Generate a random list
    nodes = []
    num_nodes = random.randint(1, 101)
    for i in range(num_nodes):
        nodes.append(ListNode(val=random.randint(1, 101)))
    
    # Create the linked list
    for i in range(1, len(nodes)):
        nodes[i-1].next = nodes[i]
    
    # Calculate the expected result using the provided Solution class
    expected_result = []
    middle = solution.middleNode(nodes[0])
    while middle:
        expected_result.append(middle.val)
        middle = middle.next

    return nodes[0], expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        head, expected_result = generate_test_case()
        solution = Solution()
        middle = solution.middleNode(head)
        actual_result = []
        while middle:
            actual_result.append(middle.val)
            middle = middle.next
        assert actual_result == expected_result
        if actual_result:
            print(f"assert solution.middleNode({head}) == {expected_result}")
            test_case_generator_results.append(f"assert solution.middleNode({head}) == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
