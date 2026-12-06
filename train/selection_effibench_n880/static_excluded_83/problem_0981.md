# 981 — Time Based Key

- 分类：自定义类入口未支持（5）
- 标准解类/方法：`{"TimeMap": ["__init__", "set", "get"]}`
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

Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.


Implement the `TimeMap` class:


* `TimeMap()` Initializes the object of the data structure.
* `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
* `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the largest `timestamp_prev`. If there are no values, it returns `""`.


 


**Example 1:**



```

**Input**
["TimeMap", "set", "get", "get", "set", "get", "get"]
[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
**Output**
[null, null, "bar", "bar", null, "bar2", "bar2"]

**Explanation**
TimeMap timeMap = new TimeMap();
timeMap.set("foo", "bar", 1);  // store the key "foo" and value "bar" along with timestamp = 1.
timeMap.get("foo", 1);         // return "bar"
timeMap.get("foo", 3);         // return "bar", since there is no value corresponding to foo at timestamp 3 and timestamp 2, then the only value is at timestamp 1 is "bar".
timeMap.set("foo", "bar2", 4); // store the key "foo" and value "bar2" along with timestamp = 4.
timeMap.get("foo", 4);         // return "bar2"
timeMap.get("foo", 5);         // return "bar2"

```

 


**Constraints:**


* `1 <= key.length, value.length <= 100`
* `key` and `value` consist of lowercase English letters and digits.
* `1 <= timestamp <= 107`
* All the timestamps `timestamp` of `set` are strictly increasing.
* At most `2 * 105` calls will be made to `set` and `get`.



````

## description（原始字段）

```html


<p>Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key&#39;s value at a certain timestamp.</p>

<p>Implement the <code>TimeMap</code> class:</p>

<ul>
	<li><code>TimeMap()</code> Initializes the object of the data structure.</li>
	<li><code>void set(String key, String value, int timestamp)</code> Stores the key <code>key</code> with the value <code>value</code> at the given time <code>timestamp</code>.</li>
	<li><code>String get(String key, int timestamp)</code> Returns a value such that <code>set</code> was called previously, with <code>timestamp_prev &lt;= timestamp</code>. If there are multiple such values, it returns the value associated with the largest <code>timestamp_prev</code>. If there are no values, it returns <code>&quot;&quot;</code>.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input</strong>
[&quot;TimeMap&quot;, &quot;set&quot;, &quot;get&quot;, &quot;get&quot;, &quot;set&quot;, &quot;get&quot;, &quot;get&quot;]
[[], [&quot;foo&quot;, &quot;bar&quot;, 1], [&quot;foo&quot;, 1], [&quot;foo&quot;, 3], [&quot;foo&quot;, &quot;bar2&quot;, 4], [&quot;foo&quot;, 4], [&quot;foo&quot;, 5]]
<strong>Output</strong>
[null, null, &quot;bar&quot;, &quot;bar&quot;, null, &quot;bar2&quot;, &quot;bar2&quot;]

<strong>Explanation</strong>
TimeMap timeMap = new TimeMap();
timeMap.set(&quot;foo&quot;, &quot;bar&quot;, 1);  // store the key &quot;foo&quot; and value &quot;bar&quot; along with timestamp = 1.
timeMap.get(&quot;foo&quot;, 1);         // return &quot;bar&quot;
timeMap.get(&quot;foo&quot;, 3);         // return &quot;bar&quot;, since there is no value corresponding to foo at timestamp 3 and timestamp 2, then the only value is at timestamp 1 is &quot;bar&quot;.
timeMap.set(&quot;foo&quot;, &quot;bar2&quot;, 4); // store the key &quot;foo&quot; and value &quot;bar2&quot; along with timestamp = 4.
timeMap.get(&quot;foo&quot;, 4);         // return &quot;bar2&quot;
timeMap.get(&quot;foo&quot;, 5);         // return &quot;bar2&quot;
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= key.length, value.length &lt;= 100</code></li>
	<li><code>key</code> and <code>value</code> consist of lowercase English letters and digits.</li>
	<li><code>1 &lt;= timestamp &lt;= 10<sup>7</sup></code></li>
	<li>All the timestamps <code>timestamp</code> of <code>set</code> are strictly increasing.</li>
	<li>At most <code>2 * 10<sup>5</sup></code> calls will be made to <code>set</code> and <code>get</code>.</li>
</ul>


```

## canonical_solution（原始字段）

```python
class TimeMap:
    def __init__(self):
        self.ktv = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.ktv[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.ktv:
            return ''
        tv = self.ktv[key]
        i = bisect_right(tv, (timestamp, chr(127)))
        return tv[i - 1][1] if i else ''


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)

```

## test_case（原始字段）

```python
assert time_map.get(dxlbagw, 6381805) == 'ohuj'
assert time_map.get(ojqaht, 5579651) == 'ekgcfih'
assert time_map.get(hlwfsvxd, 5041874) == 'poomfxngp'
assert time_map.get(kmebv, 4795978) == 'qgj'
assert time_map.get(cl, 8188282) == 'ccveevwkb'
assert time_map.get(szex, 2858438) == 'buaajmrtzu'
assert time_map.get(xitnxwnzfn, 5658543) == 'lbwep'
assert time_map.get(lxliklb, 257596) == 'g'
assert time_map.get(vrszxnbij, 6566620) == 'ooctpfe'
assert time_map.get(qsfetrddpx, 1290872) == 'tnrkimjjsj'
assert time_map.get(hjvuss, 9766239) == 'jmgyseskc'
assert time_map.get(oiytk, 3632168) == 'fmitmtxool'
assert time_map.get(zzxyog, 130940) == 'ni'
assert time_map.get(mydnskbrz, 5348506) == 'kgrofjbgzn'
assert time_map.get(qehncm, 7921321) == 'iipkklf'
assert time_map.get(mmnxfw, 8131935) == 't'
assert time_map.get(ttisnu, 1524872) == 'psmcfm'
assert time_map.get(fwvql, 2831056) == 'ruxbgh'
assert time_map.get(bc, 6138025) == 'y'
assert time_map.get(ujmpyjbg, 3143738) == 'gj'
assert time_map.get(oepxcnn, 2903736) == 'uofx'
assert time_map.get(c, 9193562) == 'pov'
assert time_map.get(v, 6690242) == 'y'
assert time_map.get(caunnpmy, 7948709) == 'lhl'
assert time_map.get(rzttqsekb, 4467593) == 'gmafolcq'
assert time_map.get(zruebkqll, 9829639) == 'kuqtzedmh'
assert time_map.get(peiy, 5750204) == 'fodvxv'
assert time_map.get(gtxdvqra, 5167633) == 'kcfghjutn'
assert time_map.get(wb, 1108125) == 'rxlmitc'
assert time_map.get(sijspgedxc, 6583457) == 'fk'
assert time_map.get(pfxfh, 214465) == 'ecazqcam'
assert time_map.get(vjtidgqnwd, 6760948) == 'xltfzor'
assert time_map.get(vpvuo, 8611261) == 'n'
assert time_map.get(dnu, 3838138) == 'zwq'
assert time_map.get(mbfbku, 9676418) == 'ymdqg'
assert time_map.get(fcudgvog, 7649790) == 'jqqpbj'
assert time_map.get(e, 4914185) == 'yebn'
assert time_map.get(hrifl, 510746) == 'fzqzvgvz'
assert time_map.get(obwab, 3153364) == 'ejkn'
assert time_map.get(obntjzii, 5270320) == 'kbrwmyvybw'
assert time_map.get(coxfh, 1517090) == 'bpkq'
assert time_map.get(u, 9190591) == 'xlb'
assert time_map.get(jv, 1769881) == 'il'
assert time_map.get(usvdszwem, 3474049) == 'fwcavpztry'
assert time_map.get(zcggwloku, 8178370) == 'nsprwooee'
assert time_map.get(ykhnuo, 757479) == 'nu'
assert time_map.get(wmre, 8700706) == 'baxzq'
assert time_map.get(ydljd, 7554087) == 'q'
assert time_map.get(ft, 2910678) == 'pochmaakj'
assert time_map.get(euyupguh, 1946479) == 'qynbi'
assert time_map.get(gjge, 830699) == 'wluat'
assert time_map.get(qldblfw, 6844283) == 'em'
assert time_map.get(jihwpnk, 5290541) == 'bdmmgyalz'
assert time_map.get(wssrucwwh, 7677732) == 'niz'
assert time_map.get(qzd, 4808479) == 'q'
assert time_map.get(icfk, 6132749) == 'yjj'
assert time_map.get(tbwxwugrg, 9330472) == 'v'
assert time_map.get(vmigs, 1276941) == 'fgpoiic'
assert time_map.get(jzmwpt, 3253346) == 'f'
assert time_map.get(f, 9943869) == 'izvnzndxn'
assert time_map.get(zllyr, 1117621) == 'hhpps'
assert time_map.get(oenuad, 3935641) == 'qk'
assert time_map.get(ixq, 2177927) == 'sw'
assert time_map.get(lxu, 7214586) == 'qxeip'
assert time_map.get(nukthaeyvl, 2624863) == 'axiwdrz'
assert time_map.get(hfuajj, 8916918) == 'ltcltydyp'
assert time_map.get(xaj, 9622019) == 'crl'
assert time_map.get(mbantkana, 1938106) == 'kclb'
assert time_map.get(z, 5152929) == 'riytzrpmh'
assert time_map.get(ji, 76735) == 'zbyoz'
assert time_map.get(iagvf, 7070349) == 'ced'
assert time_map.get(xmnqfg, 392596) == 'tpvku'
assert time_map.get(rzg, 3185443) == 'qymbtcyrxq'
assert time_map.get(hplsmav, 1289007) == 'pzsavd'
assert time_map.get(j, 3277811) == 'epnkyb'
assert time_map.get(aiuocxoz, 7374631) == 'pcsun'
assert time_map.get(yknbnktakx, 8311390) == 'qwgedv'
assert time_map.get(d, 3622619) == 'k'
assert time_map.get(fwsb, 8504008) == 'dobtk'
assert time_map.get(piikfvwuq, 5044025) == 'qjattga'
assert time_map.get(svx, 3181477) == 'pblfhv'
assert time_map.get(wzs, 9942164) == 'kw'
assert time_map.get(gruzbyvq, 6954211) == 'tc'
assert time_map.get(i, 570192) == 'qxmbfwliy'
assert time_map.get(ijgtkbng, 7049723) == 'dlrqmkqwct'
assert time_map.get(xznnxe, 7876441) == 'fpqdlw'
assert time_map.get(vjwezsia, 1353139) == 'wsontw'
assert time_map.get(ft, 7174263) == 'ouyvgoqyk'
assert time_map.get(ok, 8909053) == 'opisq'
assert time_map.get(bqoznh, 7417045) == 'zcvxfap'
assert time_map.get(ehepmubz, 6119734) == 'gsu'
assert time_map.get(djqdzx, 6633790) == 'khszmlmupa'
assert time_map.get(tukfny, 4663320) == 'avvxepnbsz'
assert time_map.get(ym, 5500337) == 'itxbkjgnk'
assert time_map.get(spq, 9755825) == 'h'
assert time_map.get(qmrxmdik, 1690407) == 'lnuqmou'
assert time_map.get(heugzfn, 883732) == 'dtbzcjiy'
assert time_map.get(bnfk, 1972534) == 'timrmtbu'
assert time_map.get(spc, 8425617) == 'sdozcpx'
assert time_map.get(zrf, 3814885) == 'x'
```

## test_case_generator（原始字段）

```python

from collections import defaultdict
from bisect import bisect_right
import random

def generate_test_case():
    time_map = TimeMap()

    # Generate a random key
    letters = 'abcdefghijklmnopqrstuvwxyz'
    key = ''.join(random.choice(letters) for _ in range(random.randint(1, 10)))

    # Generate a random value
    value = ''.join(random.choice(letters) for _ in range(random.randint(1, 10)))

    # Generate a random timestamp
    timestamp = random.randint(1, int(1e7))

    time_map.set(key, value, timestamp)

    return time_map, key, timestamp, value

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        time_map, key, timestamp, value = generate_test_case()

        expected_result = time_map.get(key, timestamp)

        if expected_result != '':
            assert expected_result == value
            print(f"assert time_map.get({key}, {timestamp}) == {expected_result}")
            test_case_generator_results.append(f"assert time_map.get({key}, {timestamp}) == '{expected_result}'")

    return test_case_generator_results

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
