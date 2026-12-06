# 1157 — Online Majority Element In Subarray

- 分类：自定义类入口未支持（5）
- 标准解类/方法：`{"Node": ["__init__"], "SegmentTree": ["__init__", "build", "query", "pushup"], "MajorityChecker": ["__init__", "query"]}`
- 检查结论：当前 Solution/solution/self 接口不适配该题的自定义类；构造参数、状态初始化和测试内容仍需核对，不能据此认定只改类名即可修复。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "prompt",
  "reason": "EffiBench problem 1157: Expected exactly one Solution class in EffiBench canonical_solution"
}
```

## markdown_description（原始字段）

````markdown

Design a data structure that efficiently finds the **majority element** of a given subarray.


The **majority element** of a subarray is an element that occurs `threshold` times or more in the subarray.


Implementing the `MajorityChecker` class:


* `MajorityChecker(int[] arr)` Initializes the instance of the class with the given array `arr`.
* `int query(int left, int right, int threshold)` returns the element in the subarray `arr[left...right]` that occurs at least `threshold` times, or `-1` if no such element exists.


 


**Example 1:**



```

**Input**
["MajorityChecker", "query", "query", "query"]
[[[1, 1, 2, 2, 1, 1]], [0, 5, 4], [0, 3, 3], [2, 3, 2]]
**Output**
[null, 1, -1, 2]

**Explanation**
MajorityChecker majorityChecker = new MajorityChecker([1, 1, 2, 2, 1, 1]);
majorityChecker.query(0, 5, 4); // return 1
majorityChecker.query(0, 3, 3); // return -1
majorityChecker.query(2, 3, 2); // return 2

```

 


**Constraints:**


* `1 <= arr.length <= 2 * 104`
* `1 <= arr[i] <= 2 * 104`
* `0 <= left <= right < arr.length`
* `threshold <= right - left + 1`
* `2 * threshold > right - left + 1`
* At most `104` calls will be made to `query`.



````

## description（原始字段）

```html


<p>Design a data structure that efficiently finds the <strong>majority element</strong> of a given subarray.</p>

<p>The <strong>majority element</strong> of a subarray is an element that occurs <code>threshold</code> times or more in the subarray.</p>

<p>Implementing the <code>MajorityChecker</code> class:</p>

<ul>
	<li><code>MajorityChecker(int[] arr)</code> Initializes the instance of the class with the given array <code>arr</code>.</li>
	<li><code>int query(int left, int right, int threshold)</code> returns the element in the subarray <code>arr[left...right]</code> that occurs at least <code>threshold</code> times, or <code>-1</code> if no such element exists.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input</strong>
[&quot;MajorityChecker&quot;, &quot;query&quot;, &quot;query&quot;, &quot;query&quot;]
[[[1, 1, 2, 2, 1, 1]], [0, 5, 4], [0, 3, 3], [2, 3, 2]]
<strong>Output</strong>
[null, 1, -1, 2]

<strong>Explanation</strong>
MajorityChecker majorityChecker = new MajorityChecker([1, 1, 2, 2, 1, 1]);
majorityChecker.query(0, 5, 4); // return 1
majorityChecker.query(0, 3, 3); // return -1
majorityChecker.query(2, 3, 2); // return 2
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= arr.length &lt;= 2 * 10<sup>4</sup></code></li>
	<li><code>1 &lt;= arr[i] &lt;= 2 * 10<sup>4</sup></code></li>
	<li><code>0 &lt;= left &lt;= right &lt; arr.length</code></li>
	<li><code>threshold &lt;= right - left + 1</code></li>
	<li><code>2 * threshold &gt; right - left + 1</code></li>
	<li>At most <code>10<sup>4</sup></code> calls will be made to <code>query</code>.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class Node:
    __slots__ = ("l", "r", "x", "cnt")

    def __init__(self):
        self.l = self.r = 0
        self.x = self.cnt = 0


class SegmentTree:
    def __init__(self, nums):
        self.nums = nums
        n = len(nums)
        self.tr = [Node() for _ in range(n << 2)]
        self.build(1, 1, n)

    def build(self, u, l, r):
        self.tr[u].l, self.tr[u].r = l, r
        if l == r:
            self.tr[u].x = self.nums[l - 1]
            self.tr[u].cnt = 1
            return
        mid = (l + r) >> 1
        self.build(u << 1, l, mid)
        self.build(u << 1 | 1, mid + 1, r)
        self.pushup(u)

    def query(self, u, l, r):
        if self.tr[u].l >= l and self.tr[u].r <= r:
            return self.tr[u].x, self.tr[u].cnt
        mid = (self.tr[u].l + self.tr[u].r) >> 1
        if r <= mid:
            return self.query(u << 1, l, r)
        if l > mid:
            return self.query(u << 1 | 1, l, r)
        x1, cnt1 = self.query(u << 1, l, r)
        x2, cnt2 = self.query(u << 1 | 1, l, r)
        if x1 == x2:
            return x1, cnt1 + cnt2
        if cnt1 >= cnt2:
            return x1, cnt1 - cnt2
        else:
            return x2, cnt2 - cnt1

    def pushup(self, u):
        if self.tr[u << 1].x == self.tr[u << 1 | 1].x:
            self.tr[u].x = self.tr[u << 1].x
            self.tr[u].cnt = self.tr[u << 1].cnt + self.tr[u << 1 | 1].cnt
        elif self.tr[u << 1].cnt >= self.tr[u << 1 | 1].cnt:
            self.tr[u].x = self.tr[u << 1].x
            self.tr[u].cnt = self.tr[u << 1].cnt - self.tr[u << 1 | 1].cnt
        else:
            self.tr[u].x = self.tr[u << 1 | 1].x
            self.tr[u].cnt = self.tr[u << 1 | 1].cnt - self.tr[u << 1].cnt


class MajorityChecker:
    def __init__(self, arr: List[int]):
        self.tree = SegmentTree(arr)
        self.d = defaultdict(list)
        for i, x in enumerate(arr):
            self.d[x].append(i)

    def query(self, left: int, right: int, threshold: int) -> int:
        x, _ = self.tree.query(1, left + 1, right + 1)
        l = bisect_left(self.d[x], left)
        r = bisect_left(self.d[x], right + 1)
        return x if r - l >= threshold else -1


# Your MajorityChecker object will be instantiated and called as such:
# obj = MajorityChecker(arr)
# param_1 = obj.query(left,right,threshold)

```

## test_case（原始字段）

```python
assert solution.query(14, 40, 12) == -1
assert solution.query(9, 9, 1) == 4770
assert solution.query(44, 78, 32) == -1
assert solution.query(15, 17, 3) == -1
assert solution.query(32, 33, 1) == 5897
assert solution.query(6, 26, 2) == -1
assert solution.query(27, 30, 2) == -1
assert solution.query(27, 30, 2) == -1
assert solution.query(8, 10, 2) == -1
assert solution.query(33, 34, 2) == -1
assert solution.query(5, 6, 2) == -1
assert solution.query(24, 59, 7) == -1
assert solution.query(26, 48, 17) == -1
assert solution.query(20, 20, 1) == 13064
assert solution.query(98, 99, 2) == -1
assert solution.query(7, 18, 11) == -1
assert solution.query(3, 16, 11) == -1
assert solution.query(8, 60, 39) == -1
assert solution.query(16, 29, 3) == -1
assert solution.query(80, 81, 2) == -1
assert solution.query(37, 43, 3) == -1
assert solution.query(24, 28, 2) == -1
assert solution.query(65, 75, 3) == -1
assert solution.query(27, 27, 1) == 13984
assert solution.query(24, 41, 17) == -1
assert solution.query(91, 91, 1) == 1701
assert solution.query(70, 82, 1) == 4842
assert solution.query(76, 79, 3) == -1
assert solution.query(45, 77, 21) == -1
assert solution.query(35, 46, 2) == -1
assert solution.query(33, 41, 1) == 13270
assert solution.query(0, 44, 28) == -1
assert solution.query(13, 20, 1) == 13900
assert solution.query(10, 60, 6) == -1
assert solution.query(1, 19, 4) == -1
assert solution.query(12, 12, 1) == 16600
assert solution.query(5, 54, 5) == -1
assert solution.query(3, 20, 1) == 14833
assert solution.query(56, 74, 4) == -1
assert solution.query(39, 39, 1) == 2001
assert solution.query(4, 12, 2) == -1
assert solution.query(10, 18, 4) == -1
assert solution.query(78, 88, 6) == -1
assert solution.query(42, 42, 1) == 5200
assert solution.query(6, 57, 26) == -1
assert solution.query(26, 32, 1) == 12708
assert solution.query(4, 4, 1) == 18729
assert solution.query(0, 13, 3) == -1
assert solution.query(2, 5, 3) == -1
assert solution.query(68, 69, 1) == 8818
assert solution.query(19, 38, 11) == -1
assert solution.query(34, 49, 14) == -1
assert solution.query(24, 59, 20) == -1
assert solution.query(48, 48, 1) == 2887
assert solution.query(0, 2, 1) == 15823
assert solution.query(45, 53, 1) == 4377
assert solution.query(8, 9, 1) == 5094
assert solution.query(26, 26, 1) == 7766
assert solution.query(3, 34, 8) == -1
assert solution.query(30, 34, 1) == 9377
assert solution.query(46, 47, 2) == -1
assert solution.query(21, 30, 6) == -1
assert solution.query(16, 20, 2) == -1
assert solution.query(41, 48, 2) == -1
assert solution.query(1, 1, 1) == 9883
assert solution.query(58, 62, 3) == -1
assert solution.query(25, 26, 2) == -1
assert solution.query(15, 15, 1) == 3265
assert solution.query(0, 0, 1) == 8764
assert solution.query(5, 35, 29) == -1
assert solution.query(9, 25, 17) == -1
assert solution.query(4, 5, 1) == 554
assert solution.query(5, 6, 2) == -1
assert solution.query(46, 46, 1) == 915
assert solution.query(39, 73, 10) == -1
assert solution.query(5, 35, 25) == -1
assert solution.query(53, 54, 1) == 4176
assert solution.query(1, 25, 8) == -1
assert solution.query(21, 25, 5) == -1
assert solution.query(17, 17, 1) == 10427
assert solution.query(40, 40, 1) == 12410
assert solution.query(5, 25, 11) == -1
assert solution.query(7, 9, 3) == -1
assert solution.query(3, 13, 3) == -1
assert solution.query(82, 92, 10) == -1
assert solution.query(26, 38, 3) == -1
assert solution.query(35, 39, 2) == -1
assert solution.query(58, 82, 4) == -1
assert solution.query(5, 7, 2) == -1
assert solution.query(62, 64, 2) == -1
assert solution.query(36, 39, 4) == -1
assert solution.query(28, 44, 8) == -1
assert solution.query(2, 3, 2) == -1
assert solution.query(40, 41, 1) == 3699
assert solution.query(83, 89, 4) == -1
assert solution.query(27, 27, 1) == 9242
assert solution.query(31, 37, 1) == 5787
assert solution.query(54, 69, 14) == -1
assert solution.query(29, 30, 1) == 5606
assert solution.query(70, 88, 10) == -1
```

## test_case_generator（原始字段）

```python

import random
from typing import List
from collections import defaultdict
from bisect import bisect_left

class Node:
    __slots__ = ("l", "r", "x", "cnt")

    def __init__(self):
        self.l = self.r = 0
        self.x = self.cnt = 0


class SegmentTree:
    def __init__(self, nums):
        self.nums = nums
        n = len(nums)
        self.tr = [Node() for _ in range(n << 2)]
        self.build(1, 1, n)

    def build(self, u, l, r):
        self.tr[u].l, self.tr[u].r = l, r
        if l == r:
            self.tr[u].x = self.nums[l - 1]
            self.tr[u].cnt = 1
            return
        mid = (l + r) >> 1
        self.build(u << 1, l, mid)
        self.build(u << 1 | 1, mid + 1, r)
        self.pushup(u)

    def query(self, u, l, r):
        if self.tr[u].l >= l and self.tr[u].r <= r:
            return self.tr[u].x, self.tr[u].cnt
        mid = (self.tr[u].l + self.tr[u].r) >> 1
        if r <= mid:
            return self.query(u << 1, l, r)
        if l > mid:
            return self.query(u << 1 | 1, l, r)
        x1, cnt1 = self.query(u << 1, l, r)
        x2, cnt2 = self.query(u << 1 | 1, l, r)
        if x1 == x2:
            return x1, cnt1 + cnt2
        if cnt1 >= cnt2:
            return x1, cnt1 - cnt2
        else:
            return x2, cnt2 - cnt1

    def pushup(self, u):
        if self.tr[u << 1].x == self.tr[u << 1 | 1].x:
            self.tr[u].x = self.tr[u << 1].x
            self.tr[u].cnt = self.tr[u << 1].cnt + self.tr[u << 1 | 1].cnt
        elif self.tr[u << 1].cnt >= self.tr[u << 1 | 1].cnt:
            self.tr[u].x = self.tr[u << 1].x
            self.tr[u].cnt = self.tr[u << 1].cnt - self.tr[u << 1 | 1].cnt
        else:
            self.tr[u].x = self.tr[u << 1 | 1].x
            self.tr[u].cnt = self.tr[u << 1 | 1].cnt - self.tr[u << 1].cnt


class MajorityChecker:
    def __init__(self, arr: List[int]):
        self.tree = SegmentTree(arr)
        self.d = defaultdict(list)
        for i, x in enumerate(arr):
            self.d[x].append(i)

    def query(self, left: int, right: int, threshold: int) -> int:
        x, _ = self.tree.query(1, left + 1, right + 1)
        l = bisect_left(self.d[x], left)
        r = bisect_left(self.d[x], right + 1)
        return x if r - l >= threshold else -1


def generate_test_case():
    arr = random.sample(range(1, 20001), random.randint(2, 100))
    left = random.randint(0, len(arr) - 1)
    right = random.randint(left, len(arr) - 1)
    threshold = random.randint(1, right - left + 1)

    solution = MajorityChecker(arr)
    expected_result = solution.query(left, right, threshold)

    return arr, left, right, threshold, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        arr, left, right, threshold, expected_result = generate_test_case()
        solution = MajorityChecker(arr)
        assert solution.query(left, right, threshold) == expected_result
        print(f"assert solution.query({left}, {right}, {threshold}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.query({left}, {right}, {threshold}) == {expected_result}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
