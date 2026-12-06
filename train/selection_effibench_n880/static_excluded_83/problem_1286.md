# 1286 — Iterator for Combination

- 分类：测试为空（14）
- 标准解类/方法：`{"CombinationIterator": ["__init__", "next", "hasNext"]}`
- 检查结论：原始 test_case 没有可用测试内容。生成器是否可用需要另外验证。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "EffiBench test_case is empty"
}
```

## markdown_description（原始字段）

````markdown

Design the `CombinationIterator` class:


* `CombinationIterator(string characters, int combinationLength)` Initializes the object with a string `characters` of **sorted distinct** lowercase English letters and a number `combinationLength` as arguments.
* `next()` Returns the next combination of length `combinationLength` in **lexicographical order**.
* `hasNext()` Returns `true` if and only if there exists a next combination.


 


**Example 1:**



```

**Input**
["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"]
[["abc", 2], [], [], [], [], [], []]
**Output**
[null, "ab", true, "ac", true, "bc", false]

**Explanation**
CombinationIterator itr = new CombinationIterator("abc", 2);
itr.next();    // return "ab"
itr.hasNext(); // return True
itr.next();    // return "ac"
itr.hasNext(); // return True
itr.next();    // return "bc"
itr.hasNext(); // return False

```

 


**Constraints:**


* `1 <= combinationLength <= characters.length <= 15`
* All the characters of `characters` are **unique**.
* At most `104` calls will be made to `next` and `hasNext`.
* It is guaranteed that all calls of the function `next` are valid.



````

## description（原始字段）

```html


<p>Design the <code>CombinationIterator</code> class:</p>

<ul>
	<li><code>CombinationIterator(string characters, int combinationLength)</code> Initializes the object with a string <code>characters</code> of <strong>sorted distinct</strong> lowercase English letters and a number <code>combinationLength</code> as arguments.</li>
	<li><code>next()</code> Returns the next combination of length <code>combinationLength</code> in <strong>lexicographical order</strong>.</li>
	<li><code>hasNext()</code> Returns <code>true</code> if and only if there exists a next combination.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input</strong>
[&quot;CombinationIterator&quot;, &quot;next&quot;, &quot;hasNext&quot;, &quot;next&quot;, &quot;hasNext&quot;, &quot;next&quot;, &quot;hasNext&quot;]
[[&quot;abc&quot;, 2], [], [], [], [], [], []]
<strong>Output</strong>
[null, &quot;ab&quot;, true, &quot;ac&quot;, true, &quot;bc&quot;, false]

<strong>Explanation</strong>
CombinationIterator itr = new CombinationIterator(&quot;abc&quot;, 2);
itr.next();    // return &quot;ab&quot;
itr.hasNext(); // return True
itr.next();    // return &quot;ac&quot;
itr.hasNext(); // return True
itr.next();    // return &quot;bc&quot;
itr.hasNext(); // return False
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= combinationLength &lt;= characters.length &lt;= 15</code></li>
	<li>All the characters of <code>characters</code> are <strong>unique</strong>.</li>
	<li>At most <code>10<sup>4</sup></code> calls will be made to <code>next</code> and <code>hasNext</code>.</li>
	<li>It is guaranteed that all calls of the function <code>next</code> are valid.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class CombinationIterator:
    def __init__(self, characters: str, combinationLength: int):
        self.curr = (1 << len(characters)) - 1
        self.size = combinationLength
        self.cs = characters[::-1]

    def next(self) -> str:
        while self.curr >= 0 and self.curr.bit_count() != self.size:
            self.curr -= 1
        ans = []
        for i in range(len(self.cs)):
            if (self.curr >> i) & 1:
                ans.append(self.cs[i])
        self.curr -= 1
        return ''.join(ans[::-1])

    def hasNext(self) -> bool:
        while self.curr >= 0 and self.curr.bit_count() != self.size:
            self.curr -= 1
        return self.curr >= 0


# Your CombinationIterator object will be instantiated and called as such:
# obj = CombinationIterator(characters, combinationLength)
# param_1 = obj.next()
# param_2 = obj.hasNext()

```

## test_case（原始字段）

```python

```

## test_case_generator（原始字段）

```python

import random

class CombinationIteratorTestCaseGenerator:
    def __init__(self):
        self.test_case_number = 0

    def generate_test_case(self):
        obj = CombinationIterator("", 0)
        inputs = []
        expected_output = None

        # Randomly choose a length for the string of characters
        combination_length = random.randint(1, 5)
        # Randomly choose distinct characters of the string, and save the sorted string
        characters = sorted(random.sample("abcdefghijklmnopqrstuvwxyz", combination_length))

        # Initialize the CombinationIterator object
        obj.__init__("".join(characters), combination_length)
        inputs.append("".join(characters))
        inputs.append(combination_length)

        # Randomly choose whether to call next() or hasNext(), and calculate the expected output
        if random.choice(["next", "hasNext"]) == "next":
            expected_output = obj.next()
        else:
            expected_output = obj.hasNext()

        return inputs, expected_output

    def generate_test_cases(self, num_test_cases):
        test_cases = []
        for _ in range(num_test_cases):
            inputs, expected_output = self.generate_test_case()
            self.test_case_number += 1
            test_cases.append((inputs, expected_output))
        return test_cases


if __name__ == "__main__":
    generator = CombinationIteratorTestCaseGenerator()
    test_cases = generator.generate_test_cases(100)
    for inputs, expected_output in test_cases:
        print(f"Test case #{generator.test_case_number}:")
        parameters = ", ".join([repr(param) for param in inputs])
        print(f"obj = CombinationIterator({parameters})")
        print(f"Expected output: {expected_output}\n")

```
