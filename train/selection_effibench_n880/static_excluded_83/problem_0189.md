# 189 — Rotate Array

- 分类：缺少输入与调用（3）
- 标准解类/方法：`{"Solution": ["rotate"]}`
- 检查结论：test_case 仅保留 nums 的结果断言，缺少输入构造和待测方法调用。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "Test script never calls solution/self; unsupported or incomplete test"
}
```

## markdown_description（原始字段）

````markdown

Given an integer array `nums`, rotate the array to the right by `k` steps, where `k` is non-negative.


 


**Example 1:**



```

**Input:** nums = [1,2,3,4,5,6,7], k = 3
**Output:** [5,6,7,1,2,3,4]
**Explanation:**
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]

```

**Example 2:**



```

**Input:** nums = [-1,-100,3,99], k = 2
**Output:** [3,99,-1,-100]
**Explanation:** 
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]

```

 


**Constraints:**


* `1 <= nums.length <= 105`
* `-231 <= nums[i] <= 231 - 1`
* `0 <= k <= 105`


 


**Follow up:**


* Try to come up with as many solutions as you can. There are at least **three** different ways to solve this problem.
* Could you do it in-place with `O(1)` extra space?



````

## description（原始字段）

```html


<p>Given an integer array <code>nums</code>, rotate the array to the right by <code>k</code> steps, where <code>k</code> is non-negative.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,2,3,4,5,6,7], k = 3
<strong>Output:</strong> [5,6,7,1,2,3,4]
<strong>Explanation:</strong>
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [-1,-100,3,99], k = 2
<strong>Output:</strong> [3,99,-1,-100]
<strong>Explanation:</strong> 
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-2<sup>31</sup> &lt;= nums[i] &lt;= 2<sup>31</sup> - 1</code></li>
	<li><code>0 &lt;= k &lt;= 10<sup>5</sup></code></li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong></p>

<ul>
	<li>Try to come up with as many solutions as you can. There are at least <strong>three</strong> different ways to solve this problem.</li>
	<li>Could you do it in-place with <code>O(1)</code> extra space?</li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k %= len(nums)
        nums[:] = nums[-k:] + nums[:-k]

```

## test_case（原始字段）

```python
assert nums == [58, 82, 30, 51, 94, 99, 68, 95, 69, 60]
assert nums == [14, 66, 50, 44, 47, 88, 62, 60, 12, 61]
assert nums == [16, 93, 94, 1, 54, 86, 62]
assert nums == [56, 76, 36, 34, 14, 47]
assert nums == [34, 30, 13, 16, 25, 15, 75]
assert nums == [62, 10, 69, 90, 27, 67, 81, 48, 20]
assert nums == [18, 46, 29, 31, 23, 61, 80]
assert nums == [76, 36, 87, 11, 89, 33]
assert nums == [47, 92, 80, 3, 55, 12, 65, 77, 53]
assert nums == [76, 77, 50, 79, 45, 7]
assert nums == [13, 62, 43, 40, 51, 7, 9, 55]
assert nums == [67, 39, 11, 7, 85, 24]
assert nums == [73, 21, 25, 29, 42, 90, 63, 35, 22]
assert nums == [8, 5, 47, 4, 73, 35]
assert nums == [11, 81, 33, 80, 73, 100, 85, 62]
assert nums == [53, 52, 94, 89, 39, 27, 12, 95]
assert nums == [55, 51, 43, 52, 61, 79, 16, 46]
assert nums == [13, 95, 90, 50, 46, 72]
assert nums == [7, 71, 52, 49, 22, 57, 75]
assert nums == [95, 88, 79, 55, 91, 39, 65, 23, 38]
assert nums == [29, 15, 8, 23, 26, 98, 4, 58, 33]
assert nums == [29, 59, 33, 70, 41, 98]
assert nums == [56, 20, 36, 22, 5, 74, 85, 64]
assert nums == [54, 23, 39, 33, 16, 34]
assert nums == [54, 9, 71, 47, 55, 7]
assert nums == [51, 35, 52, 91, 75, 76, 80, 78]
assert nums == [36, 43, 92, 70, 62, 10, 77, 72]
assert nums == [68, 34, 100, 23, 7, 38, 11, 48, 27, 1]
assert nums == [9, 50, 34, 4, 87, 58, 73, 72, 60, 71]
assert nums == [79, 90, 88, 26, 36, 80]
assert nums == [67, 74, 54, 65, 30, 16]
assert nums == [20, 39, 30, 32, 83, 19, 66, 90]
assert nums == [91, 83, 77, 65, 30, 22, 44, 48]
assert nums == [76, 90, 79, 30, 70, 60, 53, 19, 1, 86]
assert nums == [97, 26, 44, 23, 92, 98, 83, 38, 52]
assert nums == [94, 92, 98, 97, 86, 6, 72, 5, 9, 41]
assert nums == [74, 80, 38, 100, 17, 2, 83, 46, 93, 6]
assert nums == [51, 20, 21, 69, 38, 53, 16]
assert nums == [58, 17, 54, 11, 89, 70, 21, 56]
assert nums == [79, 22, 43, 58, 42, 57, 10, 34]
assert nums == [97, 98, 52, 37, 84, 13]
assert nums == [42, 10, 15, 25, 52, 58, 6, 31, 2]
assert nums == [12, 71, 39, 3, 30, 79]
assert nums == [14, 88, 24, 92, 70, 26, 54]
assert nums == [20, 44, 57, 65, 99, 23, 68, 90]
assert nums == [98, 49, 8, 2, 48, 81, 30, 37, 52, 21]
assert nums == [27, 2, 83, 47, 63, 34, 49, 58, 72]
assert nums == [63, 88, 32, 67, 36, 6]
assert nums == [62, 23, 60, 20, 45, 48, 11, 88]
assert nums == [20, 57, 44, 67, 38, 100, 21, 25, 3, 75]
assert nums == [91, 53, 29, 51, 45, 59, 12, 35, 26]
assert nums == [58, 28, 71, 74, 99, 4]
assert nums == [51, 76, 10, 14, 68, 41, 42, 4, 35]
assert nums == [20, 92, 16, 22, 3, 53, 43, 51, 52]
assert nums == [57, 28, 4, 52, 54, 41, 90]
assert nums == [52, 11, 1, 32, 81, 43, 72, 56]
assert nums == [85, 29, 57, 73, 64, 48, 51, 63]
assert nums == [35, 32, 99, 18, 82, 79, 83, 95, 78, 88]
assert nums == [64, 18, 96, 55, 14, 16, 66, 95, 22, 76]
assert nums == [70, 55, 63, 6, 89, 39, 4]
assert nums == [61, 89, 40, 48, 17, 64, 58, 98, 38, 24]
assert nums == [86, 52, 1, 96, 15, 80]
assert nums == [53, 1, 71, 80, 54, 46, 13]
assert nums == [84, 20, 99, 55, 100, 29, 7, 28, 80, 2]
assert nums == [37, 67, 12, 32, 33, 42, 36, 16, 25, 41]
assert nums == [53, 28, 74, 43, 34, 23, 67, 80, 17]
assert nums == [53, 60, 25, 15, 10, 7, 11, 91, 90]
assert nums == [63, 13, 86, 96, 18, 9, 3, 48, 79, 75]
assert nums == [29, 10, 12, 45, 96, 59, 24, 11, 62]
assert nums == [65, 39, 30, 48, 80, 86]
assert nums == [4, 64, 20, 72, 37, 51, 98]
assert nums == [14, 83, 40, 30, 32, 99, 10]
assert nums == [45, 100, 64, 26, 73, 97, 81, 27, 77, 65]
assert nums == [27, 18, 58, 39, 97, 54, 11]
assert nums == [98, 40, 97, 21, 16, 39, 15, 86, 7]
assert nums == [19, 9, 11, 4, 5, 74]
assert nums == [98, 60, 89, 84, 6, 45, 21]
assert nums == [31, 49, 2, 8, 77, 66, 60, 93, 45]
assert nums == [28, 83, 54, 99, 15, 51, 70]
assert nums == [50, 26, 89, 79, 75, 72]
assert nums == [30, 39, 67, 2, 93, 92, 73, 86, 41]
assert nums == [92, 71, 38, 72, 78, 27]
assert nums == [26, 90, 20, 48, 22, 83, 75]
assert nums == [95, 73, 17, 43, 80, 38, 93]
assert nums == [100, 93, 1, 50, 72, 64]
assert nums == [53, 69, 29, 77, 47, 55, 57, 40]
assert nums == [74, 16, 91, 27, 57, 97]
assert nums == [73, 84, 88, 57, 87, 64, 37, 28, 17]
assert nums == [7, 82, 70, 78, 32, 85]
assert nums == [10, 47, 8, 23, 67, 54, 39]
assert nums == [96, 34, 53, 22, 39, 90, 68, 87, 47, 2]
assert nums == [68, 74, 25, 80, 3, 89, 8]
assert nums == [93, 44, 60, 76, 73, 62, 96, 67, 29]
assert nums == [30, 20, 67, 88, 19, 24, 33, 71, 47]
assert nums == [56, 17, 25, 43, 62, 9, 48, 60]
assert nums == [3, 34, 1, 2, 86, 38, 69]
assert nums == [50, 56, 33, 5, 11, 53, 2, 95, 52, 88]
assert nums == [65, 99, 21, 96, 100, 39]
assert nums == [27, 73, 5, 58, 69, 99, 89, 4, 70, 35]
assert nums == [69, 84, 78, 25, 18, 5, 26, 48, 35]
```

## test_case_generator（原始字段）

```python

import random
from typing import List

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k %= len(nums)
        nums[:] = nums[-k:] + nums[:-k]


def generate_test_case():
    solution = Solution()
    
    # Generate random numbers list
    nums = random.sample(range(1, 101), random.randint(6, 10))
    
    # Generate a random target sum
    k = random.randint(1, 11)

    # Rotate the nums list using the provided Solution class
    nums_copy = nums.copy()
    solution.rotate(nums_copy, k)

    return nums, k, nums_copy


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        nums, k, nums_copy = generate_test_case()
        solution = Solution()
        solution.rotate(nums, k)
        assert nums == nums_copy
        print(f"assert nums == {nums_copy}")
        test_case_generator_results.append(f"assert nums == {nums_copy}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100
    test_case_generator_results = test_generated_test_cases(num_tests)

```
