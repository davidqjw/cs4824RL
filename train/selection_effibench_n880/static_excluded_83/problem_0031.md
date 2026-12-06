# 31 — Next Permutation

- 分类：缺少输入与调用（3）
- 标准解类/方法：`{"Solution": ["nextPermutation"]}`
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

A **permutation** of an array of integers is an arrangement of its members into a sequence or linear order.


* For example, for `arr = [1,2,3]`, the following are all the permutations of `arr`: `[1,2,3], [1,3,2], [2, 1, 3], [2, 3, 1], [3,1,2], [3,2,1]`.


The **next permutation** of an array of integers is the next lexicographically greater permutation of its integer. More formally, if all the permutations of the array are sorted in one container according to their lexicographical order, then the **next permutation** of that array is the permutation that follows it in the sorted container. If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).


* For example, the next permutation of `arr = [1,2,3]` is `[1,3,2]`.
* Similarly, the next permutation of `arr = [2,3,1]` is `[3,1,2]`.
* While the next permutation of `arr = [3,2,1]` is `[1,2,3]` because `[3,2,1]` does not have a lexicographical larger rearrangement.


Given an array of integers `nums`, *find the next permutation of* `nums`.


The replacement must be **[in place](http://en.wikipedia.org/wiki/In-place_algorithm)** and use only constant extra memory.


 


**Example 1:**



```

**Input:** nums = [1,2,3]
**Output:** [1,3,2]

```

**Example 2:**



```

**Input:** nums = [3,2,1]
**Output:** [1,2,3]

```

**Example 3:**



```

**Input:** nums = [1,1,5]
**Output:** [1,5,1]

```

 


**Constraints:**


* `1 <= nums.length <= 100`
* `0 <= nums[i] <= 100`



````

## description（原始字段）

```html


<p>A <strong>permutation</strong> of an array of integers is an arrangement of its members into a sequence or linear order.</p>

<ul>
	<li>For example, for <code>arr = [1,2,3]</code>, the following are all the permutations of <code>arr</code>: <code>[1,2,3], [1,3,2], [2, 1, 3], [2, 3, 1], [3,1,2], [3,2,1]</code>.</li>
</ul>

<p>The <strong>next permutation</strong> of an array of integers is the next lexicographically greater permutation of its integer. More formally, if all the permutations of the array are sorted in one container according to their lexicographical order, then the <strong>next permutation</strong> of that array is the permutation that follows it in the sorted container. If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).</p>

<ul>
	<li>For example, the next permutation of <code>arr = [1,2,3]</code> is <code>[1,3,2]</code>.</li>
	<li>Similarly, the next permutation of <code>arr = [2,3,1]</code> is <code>[3,1,2]</code>.</li>
	<li>While the next permutation of <code>arr = [3,2,1]</code> is <code>[1,2,3]</code> because <code>[3,2,1]</code> does not have a lexicographical larger rearrangement.</li>
</ul>

<p>Given an array of integers <code>nums</code>, <em>find the next permutation of</em> <code>nums</code>.</p>

<p>The replacement must be <strong><a href="http://en.wikipedia.org/wiki/In-place_algorithm" target="_blank">in place</a></strong> and use only constant extra memory.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,2,3]
<strong>Output:</strong> [1,3,2]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [3,2,1]
<strong>Output:</strong> [1,2,3]
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,1,5]
<strong>Output:</strong> [1,5,1]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 100</code></li>
	<li><code>0 &lt;= nums[i] &lt;= 100</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        i = next((i for i in range(n - 2, -1, -1) if nums[i] < nums[i + 1]), -1)
        if ~i:
            j = next((j for j in range(n - 1, i, -1) if nums[j] > nums[i]))
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1 :] = nums[i + 1 :][::-1]

```

## test_case（原始字段）

```python
assert nums == [33, 45, 82, 42]
assert nums == [52, 58, 82]
assert nums == [60, 46, 17, 77, 28, 33, 90]
assert nums == [83, 55, 73, 14]
assert nums == [21]
assert nums == [86, 28, 80, 52, 31, 53, 48, 17, 10]
assert nums == [74, 62, 31, 75, 11, 43]
assert nums == [86, 20]
assert nums == [61, 96, 20, 44, 45]
assert nums == [64, 31, 49, 82, 80, 61]
assert nums == [69, 87]
assert nums == [5, 95, 91, 6, 29]
assert nums == [95]
assert nums == [31, 89, 40, 53, 74, 29, 56]
assert nums == [84, 47, 65, 15, 91, 56, 76, 1, 8]
assert nums == [6, 34, 58, 77, 97, 90, 55]
assert nums == [42, 33, 28, 59, 4, 92, 86]
assert nums == [18, 94, 22, 52, 100, 4, 76, 47]
assert nums == [66, 71, 86, 40]
assert nums == [57, 92, 2, 39, 14]
assert nums == [36, 24, 1]
assert nums == [33, 69, 48, 13, 94, 43, 72, 81]
assert nums == [9, 61, 29, 99, 72, 2, 14, 18, 16]
assert nums == [84, 74, 11, 42, 19, 1, 83, 98]
assert nums == [70, 24, 76, 10, 69, 67, 8, 97, 99, 25]
assert nums == [13, 4, 3, 17, 92, 33, 47, 24]
assert nums == [2, 83, 14, 24, 62]
assert nums == [64, 91, 37, 55, 3, 40, 74]
assert nums == [34, 26, 85, 65]
assert nums == [93, 75, 99, 95, 81, 10]
assert nums == [91, 87, 54, 75, 93, 49, 92]
assert nums == [24]
assert nums == [90, 40, 83]
assert nums == [59, 84, 54]
assert nums == [74]
assert nums == [85, 6, 24, 30]
assert nums == [14, 51]
assert nums == [58, 93, 62, 77, 4, 83, 87, 68, 52]
assert nums == [31, 47, 78, 66, 71, 32, 37, 15]
assert nums == [40, 38, 62, 80, 99]
assert nums == [89]
assert nums == [80, 59, 2, 9, 50, 44, 11, 98, 95]
assert nums == [76, 28, 45, 73, 96]
assert nums == [33]
assert nums == [41, 64, 76, 7, 18]
assert nums == [67, 21, 3, 84, 29, 5, 10, 91]
assert nums == [91, 13, 84, 100, 20, 76, 87, 24, 38, 45]
assert nums == [7, 24, 11, 16, 17]
assert nums == [73, 61, 38, 74, 86, 96, 95, 4, 76, 49]
assert nums == [20, 14, 83, 5]
assert nums == [69, 25, 52, 30, 24]
assert nums == [91, 66, 15]
assert nums == [22, 44, 79, 88, 7, 46, 21, 99]
assert nums == [63, 60, 17, 95, 64, 59]
assert nums == [65, 73, 23, 54, 31, 5, 32, 39, 74]
assert nums == [30, 40, 87, 26]
assert nums == [69, 88, 92, 68, 13, 24, 40, 62]
assert nums == [74, 43, 84, 88, 8, 24, 93, 59, 4, 48]
assert nums == [40, 70, 9, 52]
assert nums == [76, 99, 80, 54, 82, 69, 75]
assert nums == [73, 87, 3, 32, 74, 28, 22]
assert nums == [79, 4, 35, 20, 65, 77]
assert nums == [71, 92, 87, 42, 11, 40]
assert nums == [70, 51, 68, 33, 81, 93]
assert nums == [91, 73, 30, 96, 87, 9]
assert nums == [55, 29, 68, 95]
assert nums == [26, 65, 53, 64, 14, 16, 96]
assert nums == [14, 37, 80, 94, 65]
assert nums == [4, 10]
assert nums == [5, 86, 49]
assert nums == [56, 60, 84, 21, 39, 1]
assert nums == [23, 96, 60, 25, 91, 15, 34, 31, 79, 74]
assert nums == [72]
assert nums == [74, 12, 14, 78, 30, 52]
assert nums == [52, 23, 84, 2, 66, 3, 71, 40]
assert nums == [7, 46, 49, 48, 93, 86, 92, 76]
assert nums == [15, 47]
assert nums == [45, 82, 56, 41, 52, 75]
assert nums == [49, 69, 89, 61, 70, 51]
assert nums == [90, 89, 77, 93, 43, 18, 74]
assert nums == [98, 82, 50, 43, 100, 33]
assert nums == [31, 84, 78]
assert nums == [78, 20, 76, 34, 86, 46, 55, 44]
assert nums == [42, 99, 38, 33]
assert nums == [53, 57, 36, 65, 17, 99, 50, 32]
assert nums == [81]
assert nums == [64, 83, 42, 95, 84]
assert nums == [50, 32, 62, 60, 19]
assert nums == [5, 59, 58, 62, 47]
assert nums == [68, 81, 37, 90, 100, 10, 79, 24, 38]
assert nums == [3]
assert nums == [34, 71]
assert nums == [100, 60]
assert nums == [100, 20, 92, 94, 13, 90]
assert nums == [98, 66]
assert nums == [41, 12, 18, 16, 15, 10]
assert nums == [70, 74]
assert nums == [65, 56, 70, 64, 28, 76, 59, 50, 66, 22]
assert nums == [92]
assert nums == [48]
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def nextPermutation(self, nums):
        n = len(nums)
        i = next((i for i in range(n - 2, -1, -1) if nums[i] < nums[i + 1]), -1)
        if ~i:
            j = next((j for j in range(n - 1, i, -1) if nums[j] > nums[i]))
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1 :] = nums[i + 1 :][::-1]

def generate_test_case():
    solution = Solution()
    
    # Generate random numbers list
    nums = random.sample(range(1, 101), random.randint(1, 10))
    
    # Calculate the expected result using the provided Solution class
    nums_copy = nums.copy()
    solution.nextPermutation(nums_copy)
    expected_result = nums_copy
    
    return nums, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        nums, expected_result = generate_test_case()
        solution = Solution()
        solution.nextPermutation(nums)
        assert nums == expected_result
        print(f"assert nums == {expected_result}")
        test_case_generator_results.append(f"assert nums == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
