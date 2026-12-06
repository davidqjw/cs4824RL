# 2606 — Find the Substring With Maximum Cost

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["maximumCostSubstring"]}`
- 检查结论：原始 test_case 在第 1 行、第 50 列无法通过 Python 语法解析：invalid syntax. Perhaps you forgot a comma?。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
assert solution.maximumCostSubstring('vwpgvlki', '['c', 'p', 'j', 'n', 'h', 'r', 'z', 's', 'e', 'i']', [-977, 152, 375, -75, -458, 289, -736, -856, 127, 948]) == 1197

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax. Perhaps you forgot a comma? (effibench_tests.py, line 1)"
}
```

## markdown_description（原始字段）

````markdown

You are given a string `s`, a string `chars` of **distinct** characters and an integer array `vals` of the same length as `chars`.


The **cost of the substring** is the sum of the values of each character in the substring. The cost of an empty string is considered `0`.


The **value of the character** is defined in the following way:


* If the character is not in the string `chars`, then its value is its corresponding position **(1-indexed)** in the alphabet.
	+ For example, the value of `'a'` is `1`, the value of `'b'` is `2`, and so on. The value of `'z'` is `26`.
* Otherwise, assuming `i` is the index where the character occurs in the string `chars`, then its value is `vals[i]`.


Return *the maximum cost among all substrings of the string* `s`.


 


**Example 1:**



```

**Input:** s = "adaa", chars = "d", vals = [-1000]
**Output:** 2
**Explanation:** The value of the characters "a" and "d" is 1 and -1000 respectively.
The substring with the maximum cost is "aa" and its cost is 1 + 1 = 2.
It can be proven that 2 is the maximum cost.

```

**Example 2:**



```

**Input:** s = "abc", chars = "abc", vals = [-1,-1,-1]
**Output:** 0
**Explanation:** The value of the characters "a", "b" and "c" is -1, -1, and -1 respectively.
The substring with the maximum cost is the empty substring "" and its cost is 0.
It can be proven that 0 is the maximum cost.

```

 


**Constraints:**


* `1 <= s.length <= 105`
* `s` consist of lowercase English letters.
* `1 <= chars.length <= 26`
* `chars` consist of **distinct** lowercase English letters.
* `vals.length == chars.length`
* `-1000 <= vals[i] <= 1000`



````

## description（原始字段）

```html


<p>You are given a string <code>s</code>, a string <code>chars</code> of <strong>distinct</strong> characters and an integer array <code>vals</code> of the same length as <code>chars</code>.</p>

<p>The <strong>cost of the substring </strong>is the sum of the values of each character in the substring. The cost of an empty string is considered <code>0</code>.</p>

<p>The <strong>value of the character </strong>is defined in the following way:</p>

<ul>
	<li>If the character is not in the string <code>chars</code>, then its value is its corresponding position <strong>(1-indexed)</strong> in the alphabet.
    <ul>
    	<li>For example, the value of <code>&#39;a&#39;</code> is <code>1</code>, the value of <code>&#39;b&#39;</code> is <code>2</code>, and so on. The value of <code>&#39;z&#39;</code> is <code>26</code>.</li>
    </ul>
    </li>
    <li>Otherwise, assuming <code>i</code> is the index where the character occurs in the string <code>chars</code>, then its value is <code>vals[i]</code>.</li>
</ul>

<p>Return <em>the maximum cost among all substrings of the string</em> <code>s</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;adaa&quot;, chars = &quot;d&quot;, vals = [-1000]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The value of the characters &quot;a&quot; and &quot;d&quot; is 1 and -1000 respectively.
The substring with the maximum cost is &quot;aa&quot; and its cost is 1 + 1 = 2.
It can be proven that 2 is the maximum cost.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;abc&quot;, chars = &quot;abc&quot;, vals = [-1,-1,-1]
<strong>Output:</strong> 0
<strong>Explanation:</strong> The value of the characters &quot;a&quot;, &quot;b&quot; and &quot;c&quot; is -1, -1, and -1 respectively.
The substring with the maximum cost is the empty substring &quot;&quot; and its cost is 0.
It can be proven that 0 is the maximum cost.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> consist of lowercase English letters.</li>
	<li><code>1 &lt;= chars.length &lt;= 26</code></li>
	<li><code>chars</code> consist of <strong>distinct</strong> lowercase English letters.</li>
	<li><code>vals.length == chars.length</code></li>
	<li><code>-1000 &lt;= vals[i] &lt;= 1000</code></li>
</ul>


```

## canonical_solution（原始字段）

```python
class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: List[int]) -> int:
        d = {c: v for c, v in zip(chars, vals)}
        ans = f = 0
        for c in s:
            v = d.get(c, ord(c) - ord('a') + 1)
            f = max(f, 0) + v
            ans = max(ans, f)
        return ans

```

## test_case（原始字段）

```python
assert solution.maximumCostSubstring('vwpgvlki', '['c', 'p', 'j', 'n', 'h', 'r', 'z', 's', 'e', 'i']', [-977, 152, 375, -75, -458, 289, -736, -856, 127, 948]) == 1197
assert solution.maximumCostSubstring('dhcjko', '['x', 'e', 'j', 'b', 'd', 't', 'w', 'r', 'n', 'a', 'l', 'c', 'g', 'k', 'v', 'i', 'y', 'q', 'p', 'z', 'h', 'f']', [664, 816, 715, 760, -215, -214, -635, 506, -223, -5, 6, -273, -180, -716, 687, -658, -340, -469, -597, -335, 118, 746]) == 715
assert solution.maximumCostSubstring('xybnhjteb', '['b', 'd', 'o', 'i', 'j', 'l', 'g', 'k', 'h', 'a']', [145, -422, -9, 276, -730, 794, -466, -545, -287, 120]) == 208
assert solution.maximumCostSubstring('hyhbrs', '['m', 'a', 'g', 'r', 'y', 's', 'x', 'o', 'd', 'e', 'k', 'w', 'c', 'p', 'b', 'z', 'i', 'u', 'l', 't', 'n', 'v', 'j', 'f', 'h']', [-69, 259, 578, -839, -74, 350, -262, 426, -67, -853, -283, 137, -751, -800, 620, 240, -630, -601, -594, 862, 770, -104, 23, -224, -432]) == 620
assert solution.maximumCostSubstring('uyt', '['j', 'v', 'o', 'i', 'b', 'n', 'y']', [182, 631, -403, -376, -472, -464, -425]) == 21
assert solution.maximumCostSubstring('q', '['f', 'c', 'n', 'p', 'u', 'd', 'k', 'v', 'h', 'o', 't', 'w', 'i', 'g', 'q', 'l']', [923, -460, -460, -168, 544, -332, 719, -170, 122, 957, -69, 685, -851, 553, -215, -841]) == 0
assert solution.maximumCostSubstring('yecgzedlq', '['u', 'n', 'm']', [45, -636, -376]) == 104
assert solution.maximumCostSubstring('d', '['n', 'j', 'm', 'q', 'v', 'b', 'l', 'u', 'f', 'x', 'y', 'z', 'd']', [-79, 4, 211, -593, 713, 140, -637, -751, 766, 374, 448, -635, -329]) == 0
assert solution.maximumCostSubstring('rukz', '['o', 'p', 'x', 'c', 't', 'k', 'y', 'l', 'e', 'j', 'f', 'z', 'b', 'w', 'd', 's', 'q', 'i', 'u', 'm', 'n', 'v']', [-464, -307, -732, 700, -352, -508, 153, -8, -850, -456, -14, 287, 560, 77, 722, 3, 374, -541, 375, -654, 477, -791]) == 393
assert solution.maximumCostSubstring('talfhnui', '['l', 't', 'd', 'm', 'i', 'n', 'h', 'c', 'u', 'f', 'v', 's', 'b', 'a', 'w', 'o', 'e', 'j', 'g', 'p', 'q', 'r', 'x', 'k']', [156, -621, -83, 528, 841, 579, -989, 426, -716, -850, 155, -167, -781, 136, -403, -380, 997, -690, -391, -69, -746, -808, -164, -362]) == 841
assert solution.maximumCostSubstring('z', '['o', 'j', 'v', 'y', 'w', 'l', 'p']', [-572, 946, 482, 749, -653, -730, -117]) == 26
assert solution.maximumCostSubstring('ffnpe', '['t', 'z', 'p', 'd', 'o', 'n', 'x', 'i', 'h', 'w', 'q', 'l', 'u', 'f', 'r', 'j', 'c', 'v', 'b']', [754, 448, -912, -334, 852, 768, 479, -27, 262, -146, -278, -860, -190, 375, 880, -317, 648, 641, 306]) == 1518
assert solution.maximumCostSubstring('z', '['v', 'n', 'y', 'u', 'f', 'k', 'i', 'e', 'h', 's', 'm', 'r', 'g', 'd']', [668, -979, -993, 491, -93, 448, -964, -149, -460, 857, 388, 209, -535, 56]) == 26
assert solution.maximumCostSubstring('cpjdgswp', '['j', 'o', 'f', 'v', 'p', 'm', 'y', 't', 'r', 'c', 'i', 'a', 'z', 'k', 'e']', [-519, 16, -281, 247, 703, 236, -791, 61, -429, 590, -780, 106, -730, 414, 42]) == 1530
assert solution.maximumCostSubstring('hnh', '['h', 'u']', [-742, -630]) == 14
assert solution.maximumCostSubstring('k', '['r', 'w', 'u']', [559, -7, 269]) == 11
assert solution.maximumCostSubstring('tqiknyvhi', '['l', 'y', 'b', 'z', 'h', 'x', 'f', 'o', 'k', 'd']', [-30, -264, -625, 387, -301, -210, -354, 194, -904, 973]) == 46
assert solution.maximumCostSubstring('egzi', '['s', 'r', 'q', 'k', 'o', 't', 'n', 'g', 'e', 'x', 'b', 'w', 'd', 'a', 'y', 'v', 'u', 'z', 'i', 'j', 'c', 'p', 'h']', [-480, 588, 949, -996, -107, -387, 388, -999, -262, -522, -468, -277, -237, 569, 225, 958, -911, -480, -191, 926, -142, 14, -340]) == 0
assert solution.maximumCostSubstring('zv', '['p', 'm', 'x']', [715, -880, 929]) == 48
assert solution.maximumCostSubstring('wbx', '['n']', [521]) == 49
assert solution.maximumCostSubstring('dhuetfx', '['o', 'm', 'a', 'e', 'j', 'q', 'z', 's', 'b', 'g', 'w', 'x', 'f', 'i', 't', 'k', 'd', 'l', 'p', 'r', 'c', 'u', 'h', 'n', 'v']', [-857, 150, -62, 493, -428, 199, 445, -438, -122, -382, 63, 186, -526, -287, 494, 930, 547, 481, -478, -699, -549, -434, 108, 761, -676]) == 1208
assert solution.maximumCostSubstring('jadt', '['p', 's', 'z', 'j', 'a', 'y', 'q', 'n', 'x', 'c', 'm', 'v', 't', 'd', 'h', 'i', 'u', 'o', 'r', 'f', 'b', 'w', 'e']', [-98, -708, 806, -871, 955, 428, 475, 172, -656, 679, 469, -20, 915, -198, -161, 551, -552, -76, 280, 970, -543, 273, -970]) == 1672
assert solution.maximumCostSubstring('h', '['m', 'b', 'e', 'h', 'w', 's', 'q', 'd']', [-784, -337, -941, -315, 413, 624, -405, 427]) == 0
assert solution.maximumCostSubstring('iltfvdet', '['q', 'g', 'p', 'e', 'l', 'j', 'n', 'f', 'r', 's', 'o', 'b', 'h']', [342, -886, 717, 296, -349, -228, 385, 837, -700, -696, -661, 97, -960]) == 1199
assert solution.maximumCostSubstring('xedtyn', '['f', 'v', 'a', 'c', 'r', 'h', 'p', 's', 'e', 'l', 'q', 'z', 'i', 'k', 'o', 'd', 'y', 'n', 'w', 'b', 't', 'g']', [-19, 318, 146, -335, -213, -268, 509, 858, 658, 172, -540, -197, 0, 462, 686, -999, 423, 250, 131, -358, 442, 570]) == 1115
assert solution.maximumCostSubstring('lgnfmo', '['g', 'r', 'e', 'a', 'k', 'z', 'w', 'y', 'p', 'q', 't', 'j', 'n', 'd']', [694, -300, 804, -10, -472, 640, 312, 16, -290, -730, 881, 665, 245, -212]) == 985
assert solution.maximumCostSubstring('wa', '['v', 'r', 'f', 'e', 'h', 's', 'i', 'w', 'd', 'q', 'z', 'n', 'u', 'b']', [431, -687, -627, 419, -611, -613, 839, 50, -217, 996, 610, 581, -72, -127]) == 51
assert solution.maximumCostSubstring('tfyldywyul', '['d', 'g', 'u', 'j', 'k', 's', 'b', 'n', 'm', 'l', 'v', 'r', 'a', 'y', 'f', 'w', 'c', 'h', 't', 'o', 'e', 'p', 'i']', [270, 392, 82, 676, 232, 369, -289, -110, -841, -49, -557, -898, -669, -32, 507, -651, -506, 520, -899, -917, 992, 624, -116]) == 696
assert solution.maximumCostSubstring('cjgclavxba', '['r', 'g', 'p', 'i', 'c', 'j', 'd', 'z', 'e', 'q']', [-957, 759, -518, 920, -547, -391, -636, -985, -634, -273]) == 759
assert solution.maximumCostSubstring('kpkbidr', '['b', 'h', 'u', 'z', 'f', 'n', 'r', 'i', 'a', 'k']', [-14, 993, 971, 56, 480, 797, 770, -51, -141, 659]) == 2043
assert solution.maximumCostSubstring('z', '['j', 'm', 'x', 't', 'r', 'd', 'e', 'o', 'k', 'n']', [594, 132, 53, -955, 515, 393, 930, -853, -248, -371]) == 26
assert solution.maximumCostSubstring('vvgdyg', '['o', 'r']', [-224, -432]) == 87
assert solution.maximumCostSubstring('tfdwypr', '['p', 'b', 'u', 'y', 'n', 'j', 'x', 'r', 'w', 'm', 'i', 'd', 'c', 'l', 'g', 'e', 'q', 'v', 's', 'o', 't', 'a', 'z', 'h', 'k', 'f']', [717, 345, -967, -165, -217, -317, 678, 342, -394, -987, 873, 46, -944, -677, -589, 801, -94, 499, 615, 182, 587, 11, 46, -143, -839, -559]) == 1059
assert solution.maximumCostSubstring('wnyjbxbo', '['g', 'y', 'f', 'o', 'x', 'q', 'l', 'v', 'm', 'z', 'c', 'u', 'n', 'd']', [702, 925, -690, 683, -615, -251, 72, -91, -74, 611, 983, -42, 971, -337]) == 2001
assert solution.maximumCostSubstring('xdh', '['l', 'r', 'z', 'y', 'w', 'u', 'i', 'n', 'e', 't', 'f', 'k', 'b', 'q', 'c', 'x', 'o', 'a', 'g', 'd', 'm', 'j', 'h', 's', 'v']', [-970, -260, 988, 792, 820, 265, 628, 636, 93, 629, 469, 64, 573, -916, 658, -777, -336, -719, 543, -425, 238, -532, -345, -95, 229]) == 0
assert solution.maximumCostSubstring('zpqvwseoxk', '['y', 'e', 'g', 'r', 'x', 'o', 'd', 'm', 'b', 'v', 'c', 'l', 'p', 'z', 'h', 'a', 'i', 'n', 's', 'j', 'q', 'k', 'w', 't']', [896, 492, 923, 219, -135, 421, 917, 542, -357, -800, 217, -860, 666, -508, 495, -168, -963, -319, 602, -875, -232, 179, -621, -721]) == 1559
assert solution.maximumCostSubstring('exph', '['k', 'c', 'u', 'l', 'h', 'b', 'y']', [248, -382, 247, 724, -818, 787, 417]) == 45
assert solution.maximumCostSubstring('uqths', '['p', 'z']', [507, -612]) == 85
assert solution.maximumCostSubstring('qvtsvrelix', '['e', 'j', 'o', 'y', 'b', 'i']', [-459, 675, -595, -392, -246, -952]) == 118
assert solution.maximumCostSubstring('shabj', '['e', 'g', 'a', 'n']', [-814, -288, 183, 618]) == 222
assert solution.maximumCostSubstring('jzzrhr', '['g', 't', 'o', 'q', 'd', 'l', 'n', 'z', 'a', 'm', 'b', 'r', 'i', 'y', 'u']', [907, -158, -481, -773, 757, -356, 111, -49, 228, 639, -844, -748, 303, 765, -724]) == 10
assert solution.maximumCostSubstring('xzjgqit', '['i', 'v', 'd', 't', 'n', 'u', 'g']', [-755, 283, -972, 140, -919, -848, -777]) == 140
assert solution.maximumCostSubstring('wgx', '['z', 'f']', [516, 907]) == 54
assert solution.maximumCostSubstring('jbnxewj', '['o', 'e', 'c', 't', 'f']', [347, -587, -468, -181, 781]) == 50
assert solution.maximumCostSubstring('ljefvop', '['b', 'x', 'k', 'j', 'e', 'r', 'z', 'q', 'a', 'g', 'm', 'i', 'u', 'o', 'p', 'f', 'd', 'l']', [163, 63, 994, -306, 81, -555, -368, -447, -959, -465, 81, 957, 193, -510, 869, -727, -28, 808]) == 869
assert solution.maximumCostSubstring('v', '['u', 'x', 'p', 'e', 'b', 'o', 'l', 'h', 'v', 'q', 'f', 'z']', [871, 300, -290, 512, -283, -423, -369, 540, 722, -633, 656, -816]) == 722
assert solution.maximumCostSubstring('iq', '['e', 'q', 'r', 'y', 'j', 'u', 's', 'g', 'h', 'z', 'w', 'l']', [-930, 915, -965, 733, -990, -326, -980, 145, -865, 588, -456, 138]) == 924
assert solution.maximumCostSubstring('mqiysoja', '['t', 'a', 'n', 'f', 'm', 'x', 'h', 's', 'b', 'u', 'y', 'p', 'r', 'c', 'i', 'e', 'z', 'q', 'g', 'd', 'v', 'j']', [7, -416, -363, 415, -446, 71, 914, 502, -291, 468, 142, -528, 67, -539, 621, 963, -209, -131, -878, 456, 285, -565]) == 1280
assert solution.maximumCostSubstring('l', '['b']', [-588]) == 12
assert solution.maximumCostSubstring('hybifyiy', '['p', 'z', 'o', 's', 'v', 'x', 'u', 'k', 'l']', [-496, -96, -760, -377, -558, 946, 305, -604, 182]) == 109
assert solution.maximumCostSubstring('swey', '['z', 'r']', [669, -846]) == 72
assert solution.maximumCostSubstring('itvcoutq', '['r', 'a', 's', 'c', 'f', 'w', 'm', 'h', 'b', 'g', 'l', 'i', 'y', 'k', 'o', 'u', 'p', 'v', 'q']', [734, -603, 318, -141, 383, 369, 189, 688, -939, 579, 552, 582, -806, -246, -580, 879, 530, -396, 737]) == 1636
assert solution.maximumCostSubstring('gim', '['n', 'j', 'r', 'u', 'd', 'z', 'y', 'l', 'f', 'o', 'e', 'x']', [-612, 884, 294, 415, 223, 466, 137, -572, 660, 843, 234, -141]) == 29
assert solution.maximumCostSubstring('iisact', '['z']', [106]) == 61
assert solution.maximumCostSubstring('vhzu', '['d', 'm', 'o', 'z', 'g', 'w', 'i', 'a']', [-759, -320, 115, -498, -824, 125, 984, 373]) == 30
assert solution.maximumCostSubstring('mweuct', '['z', 'g', 'i', 'b', 's', 'f', 'j', 'n', 'a', 'm', 'c', 'x', 'p', 'r', 'h', 'v', 'l']', [418, 718, 16, 388, 895, -283, -712, -556, 278, -980, -952, 930, 909, 45, -175, -749, 593]) == 49
assert solution.maximumCostSubstring('ljrbfwuvd', '['g', 'm', 't', 'r', 'l', 'd', 'j', 'q', 'v', 'i', 'w']', [696, 563, 123, -254, 126, 440, -416, -435, -652, -930, 22]) == 440
assert solution.maximumCostSubstring('srysjsy', '['b']', [-276]) == 135
assert solution.maximumCostSubstring('ufybdhbkw', '['h', 'i', 'p', 'e', 'y', 't', 'w', 'a']', [915, 314, -159, -391, 363, -833, 617, 487]) == 1941
assert solution.maximumCostSubstring('ckzla', '['a', 'k', 'c', 'x', 'y', 'd', 'p', 't', 'b', 'o', 'h', 'u', 'q', 'l', 'f', 'e', 'z', 'g', 'i', 's', 'r']', [893, 643, -334, 956, 182, -81, -217, -623, 74, 483, 797, 277, -734, -613, -781, -158, -273, -934, 0, -377, 765]) == 893
assert solution.maximumCostSubstring('a', '['l', 'i', 'h', 'd', 't', 'm', 'x', 'e', 'g', 'y', 'f', 'o', 'q', 'j', 'r', 'c', 'p', 'z', 'v']', [-747, -875, -481, 347, 961, -8, 46, -626, -372, -906, -835, 713, -173, 678, 311, -33, -593, -309, 462]) == 1
assert solution.maximumCostSubstring('pscqkf', '['h', 's', 'w', 'v', 'q', 'r', 'n']', [-602, -357, -849, -374, 640, 991, 484]) == 660
assert solution.maximumCostSubstring('zfu', '['p', 'f', 'i', 'z', 'b', 'y', 'r', 'l', 'a', 't', 'u', 'j', 'x', 's', 'k', 'w', 'h', 'v', 'e', 'q', 'g', 'o', 'm']', [586, 270, 530, 587, -962, -58, -510, -730, -420, -898, -30, 872, 476, 179, 38, 986, 469, 43, 358, -355, -171, 41, 995]) == 857
assert solution.maximumCostSubstring('wbem', '['p']', [-179]) == 43
assert solution.maximumCostSubstring('fvm', '['d', 'u', 'f', 't', 'k', 'l', 'q', 'z', 'r']', [88, 124, -131, 895, 449, 773, 93, 727, 602]) == 35
assert solution.maximumCostSubstring('lmi', '['z', 'm', 'h', 'j', 'n', 'p', 'w', 's', 'o', 'e', 'i', 'r', 'u', 'b', 'q', 'l', 'v', 'a', 'f', 'd', 'x']', [125, -431, 950, 336, -914, -346, -839, -65, -680, -769, -342, 669, 404, 672, -63, 320, 825, 731, -535, -946, -846]) == 320
assert solution.maximumCostSubstring('nnnmfmj', '['z', 'c', 'x', 'y', 'w', 'f', 'b', 'a', 'r', 'e', 'k', 'j', 'u', 'q']', [-144, -583, 800, 795, -13, -119, 117, -443, 326, -313, -985, 965, 722, 410]) == 978
assert solution.maximumCostSubstring('i', '['n', 'h', 'x']', [-200, 326, 322]) == 9
assert solution.maximumCostSubstring('kgqnmpqahn', '['u', 'n', 'o', 't', 'c', 'f', 's', 'p', 'g']', [761, 550, 465, 950, -790, -751, 38, -281, 205]) == 1091
assert solution.maximumCostSubstring('rd', '['f', 'r', 'z', 'e', 'u', 'p', 'd', 'h', 's', 'k', 'j', 'y', 'o', 'q', 'x', 'b', 'i', 't', 'c', 'l', 'n', 'v', 'w']', [860, 88, 387, 717, -315, 748, -404, 493, -720, -544, 925, 525, -56, 288, -891, 31, 932, -123, -382, 493, 883, -970, 510]) == 88
assert solution.maximumCostSubstring('nhnsydqp', '['x', 'q', 'l', 'p', 'v', 'y', 'f', 'h']', [-922, 972, 719, 932, -931, 875, 481, 597]) == 3427
assert solution.maximumCostSubstring('c', '['g', 'c', 'n', 'x', 'k', 'z', 'w', 'q', 'e', 'b', 't', 'l', 'a', 'f', 's', 'd', 'j', 'i', 'h', 'r', 'y', 'v']', [212, 656, 665, -987, 735, -81, 568, -135, -744, -930, 733, 323, 813, -629, -789, -705, 425, 883, -358, 736, 100, -164]) == 656
assert solution.maximumCostSubstring('magwszb', '['x', 'i', 'e', 'd', 'j', 'z', 'u', 'y', 't', 'k', 'g', 'h', 'a', 'l', 'p', 'v', 'r', 'f', 's', 'b', 'o']', [-979, 64, -438, 296, 601, 617, -802, 582, -659, -848, -701, 418, -457, 793, -925, -568, -717, 516, -469, -308, -993]) == 617
assert solution.maximumCostSubstring('ry', '['n', 'y', 'd', 'q', 'k', 'h', 'f']', [350, 423, -494, 904, -877, -34, -70]) == 441
assert solution.maximumCostSubstring('runymv', '['o', 'u', 'r', 'j', 'w', 'k', 'p', 'm', 'y', 's', 'q', 'l', 'i', 'f', 'v', 't', 'e', 'g', 'x', 'z', 'h', 'c', 'a', 'b']', [-574, -348, -774, 792, -732, 213, -185, 56, -851, -204, -179, 976, 369, -537, -456, -614, -356, -646, -268, 781, 638, 105, -602, -176]) == 56
assert solution.maximumCostSubstring('arhkbyzf', '['e', 'm', 'a', 's', 'h', 't']', [310, -856, 474, 918, 649, 686]) == 1211
assert solution.maximumCostSubstring('tdzpajmjk', '['e', 'm', 'o', 'l', 'd', 'p', 'c', 's', 'q', 'k', 'r']', [218, 850, -3, 661, 221, 604, 959, 938, -26, 301, 700]) == 2043
assert solution.maximumCostSubstring('wbdtfqx', '['r', 'o', 'g', 'z', 'e', 'a', 'u', 't', 'd', 'w', 's', 'p', 'x', 'v', 'y', 'i', 'k', 'c', 'q', 'j', 'l']', [-378, -162, 417, -905, 910, -409, -680, 919, -632, -464, 948, -918, 246, 282, 336, -270, -323, -824, -769, 426, 982]) == 925
assert solution.maximumCostSubstring('iafkya', '['v', 'm', 'f', 'q', 'z', 'l', 'r', 'b', 'o', 'x', 'y', 'w']', [-150, 870, -551, 759, -344, 50, -768, 907, 779, -342, 650, 560]) == 662
assert solution.maximumCostSubstring('bsmebgp', '['r', 'k', 'g', 'm', 'a', 'f', 't', 'y', 'v', 'h', 'z', 'o', 's', 'i', 'j', 'n', 'q']', [335, -814, 385, 332, -528, 610, -82, 313, 904, -766, -204, -249, -296, -977, 754, -629, 421]) == 740
assert solution.maximumCostSubstring('yzk', '['s', 'w', 'i', 'q', 'n', 'j', 'a', 'k', 'z', 'b', 'y', 'u', 'e']', [-324, -974, 770, 148, -148, 671, -897, -435, 709, -75, -640, -37, 247]) == 709
assert solution.maximumCostSubstring('usrdaxujsq', '['b', 't', 'f', 'p', 'a', 'l', 'q']', [-795, 137, -633, -332, -409, -723, 355]) == 429
assert solution.maximumCostSubstring('cmxd', '['s', 'k', 'i', 'h', 'g', 'a', 'u', 'v', 'p', 'j', 't', 'z', 'c', 'e', 'd', 'm', 'o', 'r', 'x', 'l', 'w', 'f']', [306, 700, -444, -272, -273, 368, -966, 750, 120, -721, 771, 5, 4, -357, -298, 38, -64, 620, 638, -727, 467, -621]) == 680
assert solution.maximumCostSubstring('fkmjlicdy', '['v', 'e', 'l', 'f', 'd', 't', 'a', 'b', 'q', 's', 'w', 'i', 'c', 'n', 'h', 'u', 'j', 'x', 'g', 'm', 'o', 'y', 'k', 'z']', [514, -526, -925, 221, -952, 67, 879, -850, -905, 431, 181, -777, 504, 556, -617, 753, 848, -881, -773, 227, -831, -16, -710, -938]) == 1075
assert solution.maximumCostSubstring('yteoc', '['s', 'm', 'd', 'n']', [-201, -811, -80, 157]) == 68
assert solution.maximumCostSubstring('m', '['z', 'y', 'v', 'c', 't', 'u', 'e', 'r', 'g', 's', 'x', 'f', 'b', 'w', 'l', 'i', 'h', 'o', 'j', 'd', 'p', 'q', 'k']', [564, -421, 507, 55, 833, -454, -359, 588, -906, 110, 937, -480, 424, 14, 365, -224, 691, 876, -413, 317, -892, -645, 668]) == 13
assert solution.maximumCostSubstring('rjjfmqlyf', '['r', 'n', 'z', 'v', 'y', 'c']', [813, -785, 391, 448, 848, -173]) == 1735
assert solution.maximumCostSubstring('hygbtpb', '['n', 'x', 'u', 'c', 'l', 't', 'v', 'a', 'm', 'e', 'o', 'b', 'f', 'z', 'h', 'q', 'w', 'j']', [400, -698, 706, 649, -958, -490, -873, 95, -299, 440, 16, 936, -959, 504, -379, -212, -278, 876]) == 1430
assert solution.maximumCostSubstring('xyarhz', '['k', 'v', 'c', 'b', 'z', 'y', 'p', 'l']', [-926, -110, -535, -931, -543, -239, 716, 441]) == 27
assert solution.maximumCostSubstring('gwwsrubey', '['u', 'f', 'd', 'w', 'q', 't', 'n', 'h', 'k', 'b', 'g', 'e', 'a', 'j', 'c', 's', 'o', 'm', 'p', 'x']', [-766, 878, -297, -137, -510, -588, 921, -429, -884, -374, 629, -893, 923, 551, -218, -857, 237, -997, 934, 353]) == 629
assert solution.maximumCostSubstring('jkywnch', '['x', 's', 'k']', [-535, -616, 602]) == 685
assert solution.maximumCostSubstring('cfebrigvtj', '['n', 's', 'j', 'z', 'f']', [530, 515, 230, -104, 352]) == 668
assert solution.maximumCostSubstring('ue', '['e', 'k', 'b', 'u', 'w', 'q', 't', 'g', 's', 'n', 'v', 'p', 'l', 'y', 'm', 'r', 'h', 'i', 'x', 'c', 'o', 'z', 'f', 'j', 'd', 'a']', [557, -419, -716, -562, -645, 592, 461, 763, -666, -385, 585, -562, 191, 573, 344, -570, -556, 652, 833, 943, 497, -837, 570, -220, -608, 84]) == 557
assert solution.maximumCostSubstring('e', '['r', 'e', 'p', 'f']', [-367, 209, -749, 527]) == 209
assert solution.maximumCostSubstring('pthskl', '['c', 'r', 't', 'i', 'd', 'x']', [706, 485, 329, -582, -993, 451]) == 395
assert solution.maximumCostSubstring('kb', '['l']', [-683]) == 13
assert solution.maximumCostSubstring('ooqxdhqqe', '['l', 'w']', [658, -378]) == 122
assert solution.maximumCostSubstring('kthdwdig', '['e', 'o']', [-821, -642]) == 86
assert solution.maximumCostSubstring('oswmkk', '['n', 'u', 's', 'b']', [568, -31, -934, 180]) == 58
assert solution.maximumCostSubstring('usvqwttm', '['c', 's', 'm', 'h', 'o', 'g', 'r', 'p', 'u', 'y', 'l', 'd']', [634, -429, 866, 896, -661, -127, 340, 410, -62, 984, 54, 438]) == 968
```

## test_case_generator（原始字段）

```python

import random

class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: List[int]) -> int:
        d = {c: v for c, v in zip(chars, vals)}
        ans = f = 0
        for c in s:
            v = d.get(c, ord(c) - ord('a') + 1)
            f = max(f, 0) + v
            ans = max(ans, f)
        return ans
      
def generate_test_case():
    solution = Solution()
    
    # Generate random string
    s = "".join(random.choices(string.ascii_lowercase, k=random.randint(1, 10)))
    
    # Generate random chars
    chars = random.sample(string.ascii_lowercase, random.randint(1, 26))
    
    # Generate vals using chars
    vals = [random.randint(-1000, 1000) for _ in range(len(chars))]

    # Calculate the expected result using the provided Solution class
    expected_result = solution.maximumCostSubstring(s, chars, vals)

    return s, chars, vals, expected_result

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        s, chars, vals, expected_result = generate_test_case()
        solution = Solution()
        assert solution.maximumCostSubstring(s, chars, vals) == expected_result
        print(f"assert solution.maximumCostSubstring('{s}', '{chars}', {vals}) == {expected_result}")
        test_case_generator_results.append(f"assert solution.maximumCostSubstring('{s}', '{chars}', {vals}) == {expected_result}") # You can find that we construct the test case in the same format as the example
    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
