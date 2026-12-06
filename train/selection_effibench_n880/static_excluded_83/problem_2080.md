# 2080 — Range Frequency Queries

- 分类：自定义类入口未支持（5）
- 标准解类/方法：`{"RangeFreqQuery": ["__init__", "query"]}`
- 检查结论：当前 Solution/solution/self 接口不适配该题的自定义类；构造参数、状态初始化和测试内容仍需核对，不能据此认定只改类名即可修复。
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

Design a data structure to find the **frequency** of a given value in a given subarray.


The **frequency** of a value in a subarray is the number of occurrences of that value in the subarray.


Implement the `RangeFreqQuery` class:


* `RangeFreqQuery(int[] arr)` Constructs an instance of the class with the given **0-indexed** integer array `arr`.
* `int query(int left, int right, int value)` Returns the **frequency** of `value` in the subarray `arr[left...right]`.


A **subarray** is a contiguous sequence of elements within an array. `arr[left...right]` denotes the subarray that contains the elements of `nums` between indices `left` and `right` (**inclusive**).


 


**Example 1:**



```

**Input**
["RangeFreqQuery", "query", "query"]
[[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]]
**Output**
[null, 1, 2]

**Explanation**
RangeFreqQuery rangeFreqQuery = new RangeFreqQuery([12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]);
rangeFreqQuery.query(1, 2, 4); // return 1. The value 4 occurs 1 time in the subarray [33, 4]
rangeFreqQuery.query(0, 11, 33); // return 2. The value 33 occurs 2 times in the whole array.

```

 


**Constraints:**


* `1 <= arr.length <= 105`
* `1 <= arr[i], value <= 104`
* `0 <= left <= right < arr.length`
* At most `105` calls will be made to `query`



````

## description（原始字段）

```html


<p>Design a data structure to find the <strong>frequency</strong> of a given value in a given subarray.</p>

<p>The <strong>frequency</strong> of a value in a subarray is the number of occurrences of that value in the subarray.</p>

<p>Implement the <code>RangeFreqQuery</code> class:</p>

<ul>
	<li><code>RangeFreqQuery(int[] arr)</code> Constructs an instance of the class with the given <strong>0-indexed</strong> integer array <code>arr</code>.</li>
	<li><code>int query(int left, int right, int value)</code> Returns the <strong>frequency</strong> of <code>value</code> in the subarray <code>arr[left...right]</code>.</li>
</ul>

<p>A <strong>subarray</strong> is a contiguous sequence of elements within an array. <code>arr[left...right]</code> denotes the subarray that contains the elements of <code>nums</code> between indices <code>left</code> and <code>right</code> (<strong>inclusive</strong>).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input</strong>
[&quot;RangeFreqQuery&quot;, &quot;query&quot;, &quot;query&quot;]
[[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]]
<strong>Output</strong>
[null, 1, 2]

<strong>Explanation</strong>
RangeFreqQuery rangeFreqQuery = new RangeFreqQuery([12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]);
rangeFreqQuery.query(1, 2, 4); // return 1. The value 4 occurs 1 time in the subarray [33, 4]
rangeFreqQuery.query(0, 11, 33); // return 2. The value 33 occurs 2 times in the whole array.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= arr.length &lt;= 10<sup>5</sup></code></li>
	<li><code>1 &lt;= arr[i], value &lt;= 10<sup>4</sup></code></li>
	<li><code>0 &lt;= left &lt;= right &lt; arr.length</code></li>
	<li>At most <code>10<sup>5</sup></code> calls will be made to <code>query</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
class RangeFreqQuery:
    def __init__(self, arr: List[int]):
        self.mp = defaultdict(list)
        for i, x in enumerate(arr):
            self.mp[x].append(i)

    def query(self, left: int, right: int, value: int) -> int:
        if value not in self.mp:
            return 0
        arr = self.mp[value]
        l, r = bisect_right(arr, left - 1), bisect_right(arr, right)
        return r - l


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)

```

## test_case（原始字段）

```python
assert freq_query.query(1, 5, 7455) == 0
assert freq_query.query(6, 8, 3554) == 0
assert freq_query.query(9, 10, 5950) == 0
assert freq_query.query(1, 9, 9842) == 0
assert freq_query.query(8, 8, 4281) == 0
assert freq_query.query(8, 9, 592) == 0
assert freq_query.query(0, 9, 4218) == 0
assert freq_query.query(2, 9, 1132) == 0
assert freq_query.query(9, 10, 7410) == 0
assert freq_query.query(8, 9, 8343) == 0
assert freq_query.query(9, 10, 5239) == 0
assert freq_query.query(5, 5, 8433) == 0
assert freq_query.query(7, 8, 1085) == 0
assert freq_query.query(6, 9, 3356) == 0
assert freq_query.query(7, 8, 8508) == 0
assert freq_query.query(5, 6, 6994) == 0
assert freq_query.query(7, 8, 5363) == 0
assert freq_query.query(8, 8, 5724) == 0
assert freq_query.query(10, 10, 9754) == 0
assert freq_query.query(7, 8, 8541) == 0
assert freq_query.query(4, 9, 5415) == 0
assert freq_query.query(0, 8, 2181) == 0
assert freq_query.query(6, 7, 1712) == 0
assert freq_query.query(3, 5, 753) == 0
assert freq_query.query(10, 10, 2393) == 0
assert freq_query.query(7, 8, 3427) == 0
assert freq_query.query(8, 11, 3063) == 0
assert freq_query.query(2, 5, 9438) == 0
assert freq_query.query(8, 11, 1802) == 0
assert freq_query.query(4, 4, 5971) == 0
assert freq_query.query(10, 10, 2045) == 0
assert freq_query.query(6, 8, 3035) == 0
assert freq_query.query(2, 5, 9970) == 0
assert freq_query.query(1, 5, 8589) == 0
assert freq_query.query(3, 3, 723) == 0
assert freq_query.query(1, 4, 7067) == 0
assert freq_query.query(2, 6, 738) == 0
assert freq_query.query(9, 10, 8766) == 0
assert freq_query.query(0, 2, 4105) == 0
assert freq_query.query(1, 11, 8674) == 0
assert freq_query.query(7, 7, 95) == 0
assert freq_query.query(9, 9, 1948) == 0
assert freq_query.query(1, 9, 8204) == 0
assert freq_query.query(0, 4, 1307) == 0
assert freq_query.query(3, 6, 4068) == 0
assert freq_query.query(3, 9, 1699) == 0
assert freq_query.query(0, 2, 3289) == 0
assert freq_query.query(6, 6, 9846) == 0
assert freq_query.query(4, 11, 8792) == 0
assert freq_query.query(11, 11, 2764) == 0
assert freq_query.query(8, 10, 6438) == 0
assert freq_query.query(0, 8, 6533) == 0
assert freq_query.query(4, 6, 8761) == 0
assert freq_query.query(4, 4, 6748) == 0
assert freq_query.query(7, 7, 6264) == 0
assert freq_query.query(4, 10, 523) == 0
assert freq_query.query(1, 1, 2779) == 0
assert freq_query.query(5, 8, 6951) == 0
assert freq_query.query(9, 11, 761) == 0
assert freq_query.query(1, 5, 924) == 0
assert freq_query.query(0, 8, 8716) == 0
assert freq_query.query(11, 11, 1033) == 0
assert freq_query.query(3, 11, 7633) == 0
assert freq_query.query(0, 10, 9253) == 0
assert freq_query.query(10, 10, 8910) == 0
assert freq_query.query(5, 7, 4887) == 0
assert freq_query.query(10, 11, 24) == 0
assert freq_query.query(2, 3, 232) == 0
assert freq_query.query(10, 11, 5820) == 0
assert freq_query.query(11, 11, 1937) == 0
assert freq_query.query(3, 6, 2693) == 0
assert freq_query.query(0, 10, 7446) == 0
assert freq_query.query(7, 10, 4622) == 0
assert freq_query.query(6, 9, 819) == 0
assert freq_query.query(4, 6, 8760) == 0
assert freq_query.query(5, 6, 2788) == 0
assert freq_query.query(11, 11, 7227) == 0
assert freq_query.query(11, 11, 2236) == 0
assert freq_query.query(8, 11, 4330) == 0
assert freq_query.query(3, 3, 9823) == 0
assert freq_query.query(1, 7, 3901) == 0
assert freq_query.query(5, 7, 6555) == 0
assert freq_query.query(3, 3, 5378) == 0
assert freq_query.query(3, 9, 9262) == 0
assert freq_query.query(1, 10, 4201) == 0
assert freq_query.query(4, 6, 4169) == 0
assert freq_query.query(11, 11, 348) == 0
assert freq_query.query(6, 9, 5663) == 0
assert freq_query.query(4, 4, 3024) == 0
assert freq_query.query(0, 7, 5436) == 0
assert freq_query.query(7, 8, 9925) == 0
assert freq_query.query(9, 9, 3308) == 0
assert freq_query.query(7, 9, 16) == 0
assert freq_query.query(8, 8, 7269) == 0
assert freq_query.query(11, 11, 2185) == 0
assert freq_query.query(9, 11, 8483) == 0
assert freq_query.query(2, 5, 4151) == 0
assert freq_query.query(2, 9, 2128) == 0
assert freq_query.query(0, 9, 4581) == 0
assert freq_query.query(0, 6, 3111) == 0
```

## test_case_generator（原始字段）

```python

import random

class RangeFreqQueryTest:
    def __init__(self, arr):
        self.arr = arr
    
    def generate_test_case(self):
        # Generate random indices
        left = random.randint(0, len(self.arr)-1)
        right = random.randint(left, len(self.arr)-1)
        
        # Generate a random value
        value = random.randint(1, 10001)
        
        # Calculate the expected result using the provided RangeFreqQuery class
        freq_query = RangeFreqQuery(self.arr)
        expected_result = freq_query.query(left, right, value)
        
        return left, right, value, expected_result
    
    def test_generated_test_cases(self, num_tests):
        test_case_generator_results = []
        for i in range(num_tests):
            left, right, value, expected_result = self.generate_test_case()
            freq_query = RangeFreqQuery(self.arr)
            assert freq_query.query(left, right, value) == expected_result
            print(f"assert freq_query.query({left}, {right}, {value}) == {expected_result}")
            test_case_generator_results.append(f"assert freq_query.query({left}, {right}, {value}) == {expected_result}")
        return test_case_generator_results

if __name__ == "__main__":
    arr = [12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]  # You can change this to generate test cases for different arrays
    num_tests = 100  # You can change this to generate more test cases
    range_freq_query_test = RangeFreqQueryTest(arr)
    test_case_generator_results = range_freq_query_test.test_generated_test_cases(num_tests)

```
