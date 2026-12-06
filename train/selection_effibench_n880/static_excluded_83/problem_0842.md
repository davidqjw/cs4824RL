# 842 — Split Array into Fibonacci Sequence

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["splitIntoFibonacci"]}`
- 检查结论：原始 test_case 在第 17 行、第 36 列无法通过 Python 语法解析：leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.splitIntoFibonacci(04746) == []
```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers (effibench_tests.py, line 17)"
}
```

## markdown_description（原始字段）

````markdown

You are given a string of digits `num`, such as `"123456579"`. We can split it into a Fibonacci-like sequence `[123, 456, 579]`.


Formally, a **Fibonacci-like** sequence is a list `f` of non-negative integers such that:


* `0 <= f[i] < 231`, (that is, each integer fits in a **32-bit** signed integer type),
* `f.length >= 3`, and
* `f[i] + f[i + 1] == f[i + 2]` for all `0 <= i < f.length - 2`.


Note that when splitting the string into pieces, each piece must not have extra leading zeroes, except if the piece is the number `0` itself.


Return any Fibonacci-like sequence split from `num`, or return `[]` if it cannot be done.


 


**Example 1:**



```

**Input:** num = "1101111"
**Output:** [11,0,11,11]
**Explanation:** The output [110, 1, 111] would also be accepted.

```

**Example 2:**



```

**Input:** num = "112358130"
**Output:** []
**Explanation:** The task is impossible.

```

**Example 3:**



```

**Input:** num = "0123"
**Output:** []
**Explanation:** Leading zeroes are not allowed, so "01", "2", "3" is not valid.

```

 


**Constraints:**


* `1 <= num.length <= 200`
* `num` contains only digits.



````

## description（原始字段）

```html


<p>You are given a string of digits <code>num</code>, such as <code>&quot;123456579&quot;</code>. We can split it into a Fibonacci-like sequence <code>[123, 456, 579]</code>.</p>

<p>Formally, a <strong>Fibonacci-like</strong> sequence is a list <code>f</code> of non-negative integers such that:</p>

<ul>
	<li><code>0 &lt;= f[i] &lt; 2<sup>31</sup></code>, (that is, each integer fits in a <strong>32-bit</strong> signed integer type),</li>
	<li><code>f.length &gt;= 3</code>, and</li>
	<li><code>f[i] + f[i + 1] == f[i + 2]</code> for all <code>0 &lt;= i &lt; f.length - 2</code>.</li>
</ul>

<p>Note that when splitting the string into pieces, each piece must not have extra leading zeroes, except if the piece is the number <code>0</code> itself.</p>

<p>Return any Fibonacci-like sequence split from <code>num</code>, or return <code>[]</code> if it cannot be done.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> num = &quot;1101111&quot;
<strong>Output:</strong> [11,0,11,11]
<strong>Explanation:</strong> The output [110, 1, 111] would also be accepted.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> num = &quot;112358130&quot;
<strong>Output:</strong> []
<strong>Explanation:</strong> The task is impossible.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> num = &quot;0123&quot;
<strong>Output:</strong> []
<strong>Explanation:</strong> Leading zeroes are not allowed, so &quot;01&quot;, &quot;2&quot;, &quot;3&quot; is not valid.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= num.length &lt;= 200</code></li>
	<li><code>num</code> contains only digits.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        def dfs(i):
            if i == n:
                return len(ans) > 2
            x = 0
            for j in range(i, n):
                if j > i and num[i] == '0':
                    break
                x = x * 10 + int(num[j])
                if x > 2**31 - 1 or (len(ans) > 2 and x > ans[-2] + ans[-1]):
                    break
                if len(ans) < 2 or ans[-2] + ans[-1] == x:
                    ans.append(x)
                    if dfs(j + 1):
                        return True
                    ans.pop()
            return False

        n = len(num)
        ans = []
        dfs(0)
        return ans

```

## test_case（原始字段）

```python
assert solution.splitIntoFibonacci(4257458) == []
assert solution.splitIntoFibonacci(8692072) == []
assert solution.splitIntoFibonacci(120) == []
assert solution.splitIntoFibonacci(32) == []
assert solution.splitIntoFibonacci(81) == []
assert solution.splitIntoFibonacci(12167) == []
assert solution.splitIntoFibonacci(53) == []
assert solution.splitIntoFibonacci(56978735) == []
assert solution.splitIntoFibonacci(4) == []
assert solution.splitIntoFibonacci(995) == []
assert solution.splitIntoFibonacci(353867757) == []
assert solution.splitIntoFibonacci(629) == []
assert solution.splitIntoFibonacci(4786967) == []
assert solution.splitIntoFibonacci(3985965492) == []
assert solution.splitIntoFibonacci(97) == []
assert solution.splitIntoFibonacci(5678) == []
assert solution.splitIntoFibonacci(04746) == []
assert solution.splitIntoFibonacci(06995) == []
assert solution.splitIntoFibonacci(46025407) == []
assert solution.splitIntoFibonacci(9608) == []
assert solution.splitIntoFibonacci(657015) == []
assert solution.splitIntoFibonacci(9) == []
assert solution.splitIntoFibonacci(06680616) == []
assert solution.splitIntoFibonacci(0519545087) == []
assert solution.splitIntoFibonacci(54839) == []
assert solution.splitIntoFibonacci(881) == []
assert solution.splitIntoFibonacci(25376713) == []
assert solution.splitIntoFibonacci(52) == []
assert solution.splitIntoFibonacci(6) == []
assert solution.splitIntoFibonacci(6300216808) == []
assert solution.splitIntoFibonacci(7) == []
assert solution.splitIntoFibonacci(443) == []
assert solution.splitIntoFibonacci(5) == []
assert solution.splitIntoFibonacci(7808422) == []
assert solution.splitIntoFibonacci(989515) == []
assert solution.splitIntoFibonacci(1804562) == []
assert solution.splitIntoFibonacci(21817) == []
assert solution.splitIntoFibonacci(107) == []
assert solution.splitIntoFibonacci(337) == []
assert solution.splitIntoFibonacci(2) == []
assert solution.splitIntoFibonacci(759) == []
assert solution.splitIntoFibonacci(55716617) == []
assert solution.splitIntoFibonacci(11) == []
assert solution.splitIntoFibonacci(153) == []
assert solution.splitIntoFibonacci(287081244) == []
assert solution.splitIntoFibonacci(299) == []
assert solution.splitIntoFibonacci(0713426) == []
assert solution.splitIntoFibonacci(42636352) == []
assert solution.splitIntoFibonacci(028706) == []
assert solution.splitIntoFibonacci(1755237) == []
assert solution.splitIntoFibonacci(314) == [3, 1, 4]
assert solution.splitIntoFibonacci(8823) == []
assert solution.splitIntoFibonacci(7659917107) == []
assert solution.splitIntoFibonacci(6066885) == []
assert solution.splitIntoFibonacci(5709) == []
assert solution.splitIntoFibonacci(321133933) == []
assert solution.splitIntoFibonacci(91) == []
assert solution.splitIntoFibonacci(011) == [0, 1, 1]
assert solution.splitIntoFibonacci(976574) == []
assert solution.splitIntoFibonacci(9642125) == []
assert solution.splitIntoFibonacci(03502) == []
assert solution.splitIntoFibonacci(683) == []
assert solution.splitIntoFibonacci(37) == []
assert solution.splitIntoFibonacci(2) == []
assert solution.splitIntoFibonacci(640913) == []
assert solution.splitIntoFibonacci(82757) == []
assert solution.splitIntoFibonacci(068347378) == []
assert solution.splitIntoFibonacci(675430) == []
assert solution.splitIntoFibonacci(35318606) == []
assert solution.splitIntoFibonacci(3487) == []
assert solution.splitIntoFibonacci(48261) == []
assert solution.splitIntoFibonacci(2747464) == []
assert solution.splitIntoFibonacci(542) == []
assert solution.splitIntoFibonacci(731) == []
assert solution.splitIntoFibonacci(544316) == []
assert solution.splitIntoFibonacci(3) == []
assert solution.splitIntoFibonacci(31) == []
assert solution.splitIntoFibonacci(741) == []
assert solution.splitIntoFibonacci(8242219653) == []
assert solution.splitIntoFibonacci(242903093) == []
assert solution.splitIntoFibonacci(2571) == []
assert solution.splitIntoFibonacci(9808) == []
assert solution.splitIntoFibonacci(642609932) == []
assert solution.splitIntoFibonacci(6757786591) == []
assert solution.splitIntoFibonacci(428) == []
assert solution.splitIntoFibonacci(24305) == []
assert solution.splitIntoFibonacci(797139611) == []
assert solution.splitIntoFibonacci(639237) == []
assert solution.splitIntoFibonacci(29065731) == []
assert solution.splitIntoFibonacci(5833994302) == []
assert solution.splitIntoFibonacci(4082) == []
assert solution.splitIntoFibonacci(707439) == []
assert solution.splitIntoFibonacci(11) == []
assert solution.splitIntoFibonacci(7) == []
assert solution.splitIntoFibonacci(6453) == []
assert solution.splitIntoFibonacci(1769) == []
assert solution.splitIntoFibonacci(040830059) == []
assert solution.splitIntoFibonacci(1209553480) == []
assert solution.splitIntoFibonacci(8) == []
assert solution.splitIntoFibonacci(929986) == []
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        def dfs(i):
            if i == n:
                return len(ans) > 2
            x = 0
            for j in range(i, n):
                if j > i and num[i] == '0':
                    break
                x = x * 10 + int(num[j])
                if x > 2**31 - 1 or (len(ans) > 2 and x > ans[-2] + ans[-1]):
                    break
                if len(ans) < 2 or ans[-2] + ans[-1] == x:
                    ans.append(x)
                    if dfs(j + 1):
                        return True
                    ans.pop()
            return False

        n = len(num)
        ans = []
        dfs(0)
        return ans


def generate_test_case():
    solution = Solution()
    
    # Generate a random string of digits
    num = ''.join(random.choice('0123456789') for _ in range(random.randint(1, 10)))
    
    # Calculate the expected result using the provided Solution class
    expected_result = solution.splitIntoFibonacci(num)

    return num, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        num, expected_result = generate_test_case()
        solution = Solution()
        assert solution.splitIntoFibonacci(num) == expected_result
        print(f"assert solution.splitIntoFibonacci({num}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.splitIntoFibonacci({num}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
