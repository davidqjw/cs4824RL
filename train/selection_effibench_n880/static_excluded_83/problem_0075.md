# 75 — Sort Colors

- 分类：缺少输入与调用（3）
- 标准解类/方法：`{"Solution": ["sortColors"]}`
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

Given an array `nums` with `n` objects colored red, white, or blue, sort them **[in-place](https://en.wikipedia.org/wiki/In-place_algorithm)** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.


We will use the integers `0`, `1`, and `2` to represent the color red, white, and blue, respectively.


You must solve this problem without using the library's sort function.


 


**Example 1:**



```

**Input:** nums = [2,0,2,1,1,0]
**Output:** [0,0,1,1,2,2]

```

**Example 2:**



```

**Input:** nums = [2,0,1]
**Output:** [0,1,2]

```

 


**Constraints:**


* `n == nums.length`
* `1 <= n <= 300`
* `nums[i]` is either `0`, `1`, or `2`.


 


**Follow up:** Could you come up with a one-pass algorithm using only constant extra space?



````

## description（原始字段）

```html


<p>Given an array <code>nums</code> with <code>n</code> objects colored red, white, or blue, sort them <strong><a href="https://en.wikipedia.org/wiki/In-place_algorithm" target="_blank">in-place</a> </strong>so that objects of the same color are adjacent, with the colors in the order red, white, and blue.</p>

<p>We will use the integers <code>0</code>, <code>1</code>, and <code>2</code> to represent the color red, white, and blue, respectively.</p>

<p>You must solve this problem without using the library&#39;s sort function.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [2,0,2,1,1,0]
<strong>Output:</strong> [0,0,1,1,2,2]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [2,0,1]
<strong>Output:</strong> [0,1,2]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == nums.length</code></li>
	<li><code>1 &lt;= n &lt;= 300</code></li>
	<li><code>nums[i]</code> is either <code>0</code>, <code>1</code>, or <code>2</code>.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong>&nbsp;Could you come up with a one-pass algorithm using only&nbsp;constant extra space?</p>


```

## canonical_solution（原始字段）

```python
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        i, j, k = -1, len(nums), 0
        while k < j:
            if nums[k] == 0:
                i += 1
                nums[i], nums[k] = nums[k], nums[i]
                k += 1
            elif nums[k] == 2:
                j -= 1
                nums[j], nums[k] = nums[k], nums[j]
            else:
                k += 1

```

## test_case（原始字段）

```python
assert nums == [0, 0, 1, 2]
assert nums == [0, 2]
assert nums == [0, 0, 0, 2, 2]
assert nums == [0, 0, 0, 1, 1, 1, 1, 1]
assert nums == [0, 0, 0, 0, 0, 0, 1, 1, 2, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
assert nums == [1, 2, 2]
assert nums == [0, 0, 1, 1, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2, 2]
assert nums == [1, 1, 1, 1, 1, 1, 2]
assert nums == [0, 0, 0, 0, 0, 1, 1, 1, 2]
assert nums == [0, 0, 0, 1, 1, 2, 2, 2, 2]
assert nums == [0, 1, 1, 1, 2, 2]
assert nums == [0, 0, 1, 1, 2, 2]
assert nums == [1, 1, 1, 2, 2, 2, 2, 2]
assert nums == [0, 2]
assert nums == [0, 2]
assert nums == [0, 1, 1, 2, 2]
assert nums == [1, 1, 1, 1, 1, 2, 2, 2]
assert nums == [0, 0, 0, 1, 2]
assert nums == [0, 0, 1, 2, 2, 2, 2, 2, 2]
assert nums == [0, 0, 1]
assert nums == [0, 1, 1, 2]
assert nums == [0, 0, 0, 0, 2, 2, 2, 2, 2]
assert nums == [0, 0, 1, 1, 1, 1, 2, 2]
assert nums == [0, 0, 2, 2]
assert nums == [0, 1, 2, 2]
assert nums == [0, 0, 0, 1, 1, 2, 2, 2]
assert nums == [0, 0, 2, 2]
assert nums == [0, 1, 1]
assert nums == [0, 0, 1, 1, 1, 1, 1, 2, 2]
assert nums == [0, 1, 1, 1, 2, 2]
assert nums == [0, 1]
assert nums == [0, 0, 1, 1, 1, 2, 2, 2, 2]
assert nums == [0, 1, 1, 1, 1, 1, 1, 2, 2]
assert nums == [0, 0, 0, 0, 1, 1, 1, 1, 2, 2]
assert nums == [0, 0, 0, 0, 0, 1, 2, 2, 2]
assert nums == [0, 1, 1, 1, 2, 2, 2, 2]
assert nums == [0, 0, 1, 2]
assert nums == [0, 1]
assert nums == [0, 0, 1, 1, 2, 2, 2, 2, 2]
assert nums == [0, 0, 1, 1, 2, 2, 2]
assert nums == [0, 2, 2]
assert nums == [0, 0, 1, 1, 2, 2]
assert nums == [1, 2, 2, 2, 2]
assert nums == [0, 0, 1, 2]
assert nums == [0, 0, 1, 2]
assert nums == [1, 1]
assert nums == [0, 0, 1, 1, 1, 1, 2, 2, 2]
assert nums == [0, 1, 2, 2, 2, 2]
assert nums == [1, 1, 1, 2, 2]
assert nums == [0, 1, 1, 2]
assert nums == [0, 0, 0, 1, 2, 2, 2, 2, 2]
assert nums == [0, 0, 1, 1, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
assert nums == [0, 1, 2, 2]
assert nums == [0, 0, 0, 2, 2, 2]
assert nums == [0, 0, 2, 2, 2, 2]
assert nums == [0, 0, 0, 1]
assert nums == [0, 1, 1, 1, 1, 2, 2]
assert nums == [0, 0, 0, 0, 1, 1, 2, 2, 2]
assert nums == [0, 1, 1, 2, 2, 2, 2]
assert nums == [1, 2]
assert nums == [0, 0, 0, 0, 0, 1, 1, 2, 2, 2]
assert nums == [1, 1, 1, 2, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2]
assert nums == [0, 2, 2, 2]
assert nums == [0, 0, 0, 0, 1, 2]
assert nums == [0, 0, 2]
assert nums == [0, 0, 0, 0, 0, 1, 1, 2, 2]
assert nums == [0, 1]
assert nums == [0, 1, 1, 1, 2]
assert nums == [0, 0, 1, 2]
assert nums == [0, 0, 1, 1, 2]
assert nums == [0, 0, 0, 1, 1]
assert nums == [0, 0, 0, 0, 0, 1, 2, 2]
assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2, 2]
assert nums == [0, 1, 1, 2]
assert nums == [0, 0, 1, 1, 2, 2]
assert nums == [0, 1, 1, 1]
assert nums == [0, 1, 2, 2]
assert nums == [0, 0, 1, 1, 1, 1, 2]
assert nums == [0, 1, 2]
assert nums == [0, 0, 1, 2, 2]
assert nums == [0, 1, 2, 2]
assert nums == [0, 0, 1, 2, 2, 2]
assert nums == [0, 0, 1, 1, 2, 2]
assert nums == [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
assert nums == [0, 1, 1, 1, 1, 2]
assert nums == [0, 1, 1, 2]
assert nums == [0, 0, 1, 1, 1, 2, 2, 2]
assert nums == [0, 1, 1]
assert nums == [0, 1, 2]
assert nums == [0, 0, 1, 1, 1]
assert nums == [0, 0, 0, 0, 2, 2, 2, 2]
assert nums == [0, 0, 1, 2, 2]
assert nums == [0, 0, 1, 2]
assert nums == [0, 1, 2]
assert nums == [0, 0, 0, 0, 0, 1, 2, 2, 2, 2]
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def sortColors(self, nums):
        i, j, k = -1, len(nums), 0
        while k < j:
            if nums[k] == 0:
                i += 1
                nums[i], nums[k] = nums[k], nums[i]
                k += 1
            elif nums[k] == 2:
                j -= 1
                nums[j], nums[k] = nums[k], nums[j]
            else:
                k += 1

def generate_test_case():
    solution = Solution()

    # Generate random numbers list consisting of 0, 1, and 2
    nums = random.choices([0, 1, 2], k=random.randint(2, 10))

    # Calculate the expected result using the provided Solution class
    expected_result = sorted(nums)

    return nums, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        nums, expected_result = generate_test_case()
        solution = Solution()
        solution.sortColors(nums)
        assert nums == expected_result
        print(f"assert nums == {expected_result}")
        test_case_generator_results.append(f"assert nums == {expected_result}")
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
