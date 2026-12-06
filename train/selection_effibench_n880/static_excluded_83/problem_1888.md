# 1888 — Minimum Number of Flips to Make the Binary String Alternating

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["minFlips"]}`
- 检查结论：原始 test_case 在第 1 行、第 26 列无法通过 Python 语法解析：leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.minFlips(0011100110) == 4
```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers (effibench_tests.py, line 1)"
}
```

## markdown_description（原始字段）

````markdown

You are given a binary string `s`. You are allowed to perform two types of operations on the string in any sequence:


* **Type-1: Remove** the character at the start of the string `s` and **append** it to the end of the string.
* **Type-2: Pick** any character in `s` and **flip** its value, i.e., if its value is `'0'` it becomes `'1'` and vice-versa.


Return *the **minimum** number of **type-2** operations you need to perform* *such that* `s` *becomes **alternating**.*


The string is called **alternating** if no two adjacent characters are equal.


* For example, the strings `"010"` and `"1010"` are alternating, while the string `"0100"` is not.


 


**Example 1:**



```

**Input:** s = "111000"
**Output:** 2
**Explanation**: Use the first operation two times to make s = "100011".
Then, use the second operation on the third and sixth elements to make s = "101010".

```

**Example 2:**



```

**Input:** s = "010"
**Output:** 0
**Explanation**: The string is already alternating.

```

**Example 3:**



```

**Input:** s = "1110"
**Output:** 1
**Explanation**: Use the second operation on the second element to make s = "1010".

```

 


**Constraints:**


* `1 <= s.length <= 105`
* `s[i]` is either `'0'` or `'1'`.



````

## description（原始字段）

```html


<p>You are given a binary string <code>s</code>. You are allowed to perform two types of operations on the string in any sequence:</p>

<ul>
	<li><strong>Type-1: Remove</strong> the character at the start of the string <code>s</code> and <strong>append</strong> it to the end of the string.</li>
	<li><strong>Type-2: Pick</strong> any character in <code>s</code> and <strong>flip</strong> its value, i.e., if its value is <code>&#39;0&#39;</code> it becomes <code>&#39;1&#39;</code> and vice-versa.</li>
</ul>

<p>Return <em>the <strong>minimum</strong> number of <strong>type-2</strong> operations you need to perform</em> <em>such that </em><code>s</code> <em>becomes <strong>alternating</strong>.</em></p>

<p>The string is called <strong>alternating</strong> if no two adjacent characters are equal.</p>

<ul>
	<li>For example, the strings <code>&quot;010&quot;</code> and <code>&quot;1010&quot;</code> are alternating, while the string <code>&quot;0100&quot;</code> is not.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;111000&quot;
<strong>Output:</strong> 2
<strong>Explanation</strong>: Use the first operation two times to make s = &quot;100011&quot;.
Then, use the second operation on the third and sixth elements to make s = &quot;10<u>1</u>01<u>0</u>&quot;.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;010&quot;
<strong>Output:</strong> 0
<strong>Explanation</strong>: The string is already alternating.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;1110&quot;
<strong>Output:</strong> 1
<strong>Explanation</strong>: Use the second operation on the second element to make s = &quot;1<u>0</u>10&quot;.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s[i]</code> is either <code>&#39;0&#39;</code> or <code>&#39;1&#39;</code>.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        target = "01"
        cnt = sum(c != target[i & 1] for i, c in enumerate(s))
        ans = min(cnt, n - cnt)
        for i in range(n):
            cnt -= s[i] != target[i & 1]
            cnt += s[i] != target[(i + n) & 1]
            ans = min(ans, cnt, n - cnt)
        return ans

```

## test_case（原始字段）

```python
assert solution.minFlips(0011100110) == 4
assert solution.minFlips(111110) == 2
assert solution.minFlips(000100) == 2
assert solution.minFlips(11) == 1
assert solution.minFlips(0110000111) == 4
assert solution.minFlips(0110) == 2
assert solution.minFlips(01010) == 0
assert solution.minFlips(11010) == 0
assert solution.minFlips(111100) == 3
assert solution.minFlips(11011) == 1
assert solution.minFlips(10001110) == 2
assert solution.minFlips(010101100) == 1
assert solution.minFlips(101) == 0
assert solution.minFlips(101) == 0
assert solution.minFlips(1) == 0
assert solution.minFlips(111110) == 2
assert solution.minFlips(01100) == 1
assert solution.minFlips(1001110101) == 3
assert solution.minFlips(00100111) == 4
assert solution.minFlips(11) == 1
assert solution.minFlips(11101) == 1
assert solution.minFlips(0100) == 1
assert solution.minFlips(10110) == 0
assert solution.minFlips(1000) == 1
assert solution.minFlips(1100001) == 2
assert solution.minFlips(10101011) == 1
assert solution.minFlips(100) == 0
assert solution.minFlips(0001) == 1
assert solution.minFlips(000110100) == 2
assert solution.minFlips(1000011) == 2
assert solution.minFlips(101000) == 1
assert solution.minFlips(000011) == 3
assert solution.minFlips(100101) == 2
assert solution.minFlips(1) == 0
assert solution.minFlips(11001011) == 3
assert solution.minFlips(10010) == 0
assert solution.minFlips(00) == 1
assert solution.minFlips(100011100) == 2
assert solution.minFlips(10) == 0
assert solution.minFlips(110011) == 3
assert solution.minFlips(1011000001) == 5
assert solution.minFlips(101) == 0
assert solution.minFlips(101) == 0
assert solution.minFlips(1001001) == 2
assert solution.minFlips(0010000) == 2
assert solution.minFlips(1) == 0
assert solution.minFlips(01) == 0
assert solution.minFlips(0001100010) == 4
assert solution.minFlips(110110) == 3
assert solution.minFlips(11) == 1
assert solution.minFlips(00011011) == 4
assert solution.minFlips(111) == 1
assert solution.minFlips(1) == 0
assert solution.minFlips(0101100110) == 4
assert solution.minFlips(011) == 0
assert solution.minFlips(11110) == 1
assert solution.minFlips(11100) == 1
assert solution.minFlips(0) == 0
assert solution.minFlips(1101010011) == 3
assert solution.minFlips(1011011) == 1
assert solution.minFlips(00) == 1
assert solution.minFlips(1010) == 0
assert solution.minFlips(000101) == 1
assert solution.minFlips(111) == 1
assert solution.minFlips(11101) == 1
assert solution.minFlips(00) == 1
assert solution.minFlips(0000011000) == 5
assert solution.minFlips(010) == 0
assert solution.minFlips(01001) == 0
assert solution.minFlips(011) == 0
assert solution.minFlips(10100111) == 3
assert solution.minFlips(110010011) == 3
assert solution.minFlips(10) == 0
assert solution.minFlips(0) == 0
assert solution.minFlips(01000) == 1
assert solution.minFlips(101000) == 1
assert solution.minFlips(111001) == 3
assert solution.minFlips(11) == 1
assert solution.minFlips(11001100) == 4
assert solution.minFlips(00) == 1
assert solution.minFlips(0001) == 1
assert solution.minFlips(10) == 0
assert solution.minFlips(1110011) == 2
assert solution.minFlips(0) == 0
assert solution.minFlips(10110000) == 3
assert solution.minFlips(0010) == 1
assert solution.minFlips(1011010) == 0
assert solution.minFlips(10) == 0
assert solution.minFlips(111100) == 3
assert solution.minFlips(00011) == 1
assert solution.minFlips(0) == 0
assert solution.minFlips(01011111) == 2
assert solution.minFlips(11001) == 1
assert solution.minFlips(00011010) == 3
assert solution.minFlips(101) == 0
assert solution.minFlips(01) == 0
assert solution.minFlips(001) == 0
assert solution.minFlips(111110) == 2
assert solution.minFlips(010010) == 3
assert solution.minFlips(000010101) == 1
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        target = "01"
        cnt = sum(c != target[i & 1] for i, c in enumerate(s))
        ans = min(cnt, n - cnt)
        for i in range(n):
            cnt -= s[i] != target[i & 1]
            cnt += s[i] != target[(i + n) & 1]
            ans = min(ans, cnt, n - cnt)
        return ans


def generate_test_case():
    solution = Solution()

    # Generate a random string
    s = "".join(random.choices(["0", "1"], k=random.randint(1, 10)))

    # Calculate the expected result using the provided Solution class
    expected_result = solution.minFlips(s)

    return s, expected_result


def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        s, expected_result = generate_test_case()
        solution = Solution()
        assert solution.minFlips(s) == expected_result
        print(f"assert solution.minFlips({s}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.minFlips({s}) == {expected_result}")
    return test_case_generator_results


if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
