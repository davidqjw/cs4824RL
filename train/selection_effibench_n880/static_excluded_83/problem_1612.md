# 1612 — Check If Two Expression Trees are Equivalent

- 分类：测试语法错误（60）
- 标准解类/方法：`{"Solution": ["checkEquivalence"]}`
- 检查结论：原始 test_case 在第 2 行、第 11 列无法通过 Python 语法解析：invalid syntax。这是解析错误，尚未执行候选程序。
- 生成器检查：生成器通过 Python 语法解析；未运行，未验证正确性、覆盖率或生成结果可执行性。
- 检查范围：只读核对与语法检查；没有执行标准解或生成器，没有修复或重建测试。

## 第一处测试语法错误

```text
root1 = [-,r,c], root2 = [k]

```

## 训练入口原始排除原因

```json
{
  "stage": "sandbox",
  "reason": "invalid syntax (effibench_tests.py, line 2)"
}
```

## markdown_description（原始字段）

````markdown

A **[binary expression tree](https://en.wikipedia.org/wiki/Binary_expression_tree)** is a kind of binary tree used to represent arithmetic expressions. Each node of a binary expression tree has either zero or two children. Leaf nodes (nodes with 0 children) correspond to operands (variables), and internal nodes (nodes with two children) correspond to the operators. In this problem, we only consider the `'+'` operator (i.e. addition).


You are given the roots of two binary expression trees, `root1` and `root2`. Return `true` *if the two binary expression trees are equivalent*. Otherwise, return `false`.


Two binary expression trees are equivalent if they **evaluate to the same value** regardless of what the variables are set to.


 


**Example 1:**



```

**Input:** root1 = [x], root2 = [x]
**Output:** true

```

**Example 2:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1612.Check%20If%20Two%20Expression%20Trees%20are%20Equivalent/images/tree1.png)**



```

**Input:** root1 = [+,a,+,null,null,b,c], root2 = [+,+,a,b,c]
**Output:** true
**Explanation****:** a + (b + c) == (b + c) + a
```

**Example 3:**


**![](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1612.Check%20If%20Two%20Expression%20Trees%20are%20Equivalent/images/tree2.png)**



```

**Input:** root1 = [+,a,+,null,null,b,c], root2 = [+,+,a,b,d]
**Output:** false
**Explanation****:** a + (b + c) != (b + d) + a

```

 


**Constraints:**


* The number of nodes in both trees are equal, odd and, in the range `[1, 4999]`.
* `Node.val` is `'+'` or a lower-case English letter.
* It's **guaranteed** that the tree given is a valid binary expression tree.


 


**Follow up:** What will you change in your solution if the tree also supports the `'-'` operator (i.e. subtraction)?



````

## description（原始字段）

```html


<p>A <strong><a href="https://en.wikipedia.org/wiki/Binary_expression_tree" target="_blank">binary expression tree</a></strong> is a kind of binary tree used to represent arithmetic expressions. Each node of a binary expression tree has either zero or two children. Leaf nodes (nodes with 0 children) correspond to operands (variables), and internal nodes (nodes with two children) correspond to the operators. In this problem, we only consider the <code>&#39;+&#39;</code> operator (i.e. addition).</p>

<p>You are given the roots of two binary expression trees, <code>root1</code> and <code>root2</code>. Return <code>true</code><em> if the two binary expression trees are equivalent</em>. Otherwise, return <code>false</code>.</p>

<p>Two binary expression trees are equivalent if they <strong>evaluate to the same value</strong> regardless of what the variables are set to.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> root1 = [x], root2 = [x]
<strong>Output:</strong> true
</pre>

<p><strong class="example">Example 2:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1612.Check%20If%20Two%20Expression%20Trees%20are%20Equivalent/images/tree1.png" style="width: 211px; height: 131px;" /></strong></p>

<pre>
<strong>Input:</strong> root1 = [+,a,+,null,null,b,c], root2 = [+,+,a,b,c]
<strong>Output:</strong> true
<strong>Explanation</strong><strong>:</strong> <code>a + (b + c) == (b + c) + a</code></pre>

<p><strong class="example">Example 3:</strong></p>

<p><strong><img alt="" src="https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1600-1699/1612.Check%20If%20Two%20Expression%20Trees%20are%20Equivalent/images/tree2.png" style="width: 211px; height: 131px;" /></strong></p>

<pre>
<strong>Input:</strong> root1 = [+,a,+,null,null,b,c], root2 = [+,+,a,b,d]
<strong>Output:</strong> false
<strong>Explanation</strong><strong>:</strong> <code>a + (b + c) != (b + d) + a</code>
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in both trees are equal, odd and, in the range <code>[1, 4999]</code>.</li>
	<li><code>Node.val</code> is <code>&#39;+&#39;</code> or a lower-case English letter.</li>
	<li>It&#39;s <strong>guaranteed</strong> that the tree given is a valid binary expression tree.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong> What will you change in your solution if the tree also supports the <code>&#39;-&#39;</code> operator (i.e. subtraction)?</p>


```

## canonical_solution（原始字段）

```python
# Definition for a binary tree node.
# class Node(object):
#     def __init__(self, val=" ", left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def checkEquivalence(self, root1: 'Node', root2: 'Node') -> bool:
        def dfs(root):
            cnt = [0] * 26
            if root is None:
                return cnt
            if root.val in '+-':
                l, r = dfs(root.left), dfs(root.right)
                k = 1 if root.val == '+' else -1
                for i in range(26):
                    cnt[i] += l[i] + r[i] * k
            else:
                cnt[ord(root.val) - ord('a')] += 1
            return cnt

        return dfs(root1) == dfs(root2)

```

## test_case（原始字段）

```python
root1 = [u], root2 = [e]
root1 = [-,r,c], root2 = [k]
root1 = [n], root2 = [n]
root1 = [x], root2 = [y]
root1 = [-,i,a], root2 = [+,-,+,k,+,h,+,null,null,-,c,null,null,+,w,v,l,null,null,g,x]
root1 = [c], root2 = [g]
root1 = [w], root2 = [+,u,v]
root1 = [j], root2 = [-,+,a,v,b]
root1 = [-,x,a], root2 = [c]
root1 = [k], root2 = [v]
root1 = [e], root2 = [k]
root1 = [c], root2 = [f]
root1 = [-,c,k], root2 = [q]
root1 = [n], root2 = [a]
root1 = [a], root2 = [c]
root1 = [v], root2 = [q]
root1 = [j], root2 = [i]
root1 = [s], root2 = [e]
root1 = [q], root2 = [m]
root1 = [-,y,l], root2 = [s]
root1 = [p], root2 = [+,f,c]
root1 = [-,q,y], root2 = [i]
root1 = [q], root2 = [s]
root1 = [+,j,g], root2 = [k]
root1 = [c], root2 = [+,v,w]
root1 = [b], root2 = [o]
root1 = [u], root2 = [-,i,x]
root1 = [p], root2 = [j]
root1 = [q], root2 = [b]
root1 = [z], root2 = [v]
root1 = [-,u,-,null,null,e,w], root2 = [s]
root1 = [j], root2 = [v]
root1 = [-,t,g], root2 = [z]
root1 = [i], root2 = [x]
root1 = [j], root2 = [h]
root1 = [+,f,-,null,null,o,w], root2 = [g]
root1 = [u], root2 = [+,n,g]
root1 = [x], root2 = [-,c,-,null,null,-,k,g,r]
root1 = [-,u,o], root2 = [d]
root1 = [y], root2 = [i]
root1 = [-,b,-,null,null,-,-,s,m,t,q], root2 = [+,s,z]
root1 = [p], root2 = [u]
root1 = [c], root2 = [s]
root1 = [v], root2 = [n]
root1 = [w], root2 = [q]
root1 = [e], root2 = [m]
root1 = [y], root2 = [v]
root1 = [g], root2 = [p]
root1 = [w], root2 = [b]
root1 = [m], root2 = [o]
root1 = [f], root2 = [+,p,j]
root1 = [z], root2 = [h]
root1 = [+,x,y], root2 = [l]
root1 = [n], root2 = [g]
root1 = [k], root2 = [+,f,-,null,null,v,o]
root1 = [r], root2 = [o]
root1 = [z], root2 = [+,a,b]
root1 = [o], root2 = [+,t,x]
root1 = [o], root2 = [e]
root1 = [r], root2 = [s]
root1 = [t], root2 = [f]
root1 = [a], root2 = [a]
root1 = [d], root2 = [i]
root1 = [t], root2 = [u]
root1 = [c], root2 = [o]
root1 = [c], root2 = [q]
root1 = [c], root2 = [-,p,-,null,null,v,o]
root1 = [h], root2 = [o]
root1 = [+,a,+,null,null,a,y], root2 = [h]
root1 = [w], root2 = [c]
root1 = [v], root2 = [s]
root1 = [s], root2 = [+,w,+,null,null,-,+,o,l,n,s]
root1 = [j], root2 = [v]
root1 = [h], root2 = [+,k,p]
root1 = [z], root2 = [y]
root1 = [z], root2 = [w]
root1 = [-,+,s,g,j], root2 = [n]
root1 = [i], root2 = [+,m,+,null,null,n,f]
root1 = [r], root2 = [-,m,n]
root1 = [t], root2 = [g]
root1 = [+,i,e], root2 = [+,+,o,t,s]
root1 = [q], root2 = [i]
root1 = [r], root2 = [k]
root1 = [+,v,z], root2 = [v]
root1 = [w], root2 = [e]
root1 = [e], root2 = [+,a,i]
root1 = [z], root2 = [z]
root1 = [a], root2 = [u]
root1 = [k], root2 = [k]
root1 = [i], root2 = [v]
root1 = [z], root2 = [h]
root1 = [t], root2 = [r]
root1 = [l], root2 = [o]
root1 = [u], root2 = [j]
root1 = [j], root2 = [i]
root1 = [t], root2 = [-,f,r]
root1 = [s], root2 = [+,-,c,-,q,null,null,-,-,null,null,-,i,k,c,l,z]
root1 = [v], root2 = [d]
root1 = [b], root2 = [p]
root1 = [m], root2 = [-,-,t,p,-,null,null,null,null,q,u]
```

## test_case_generator（原始字段）

```python

def generate_test_case():
    solution = Solution()
    
    root1 = generate_random_binary_expression_tree()
    root2 = generate_random_binary_expression_tree()

    expected_result = solution.checkEquivalence(root1, root2)

    return root1, root2, expected_result

def generate_random_binary_expression_tree():
    # Define the node class
    class Node(object):
        def __init__(self, val=" ", left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    # Generate a random binary expression tree
    def generate_tree(probability=0.2):
        if random.random() < probability:
            val = random.choice(['+', '-'])
            left = generate_tree(probability)
            right = generate_tree(probability)
            return Node(val, left, right)
        else:
            val = random.choice(list('abcdefghijklmnopqrstuvwxyz'))
            return Node(val)

    return generate_tree()

def test_generated_test_cases(num_tests):
    test_case_generator_results = []
    for i in range(num_tests):
        root1, root2, expected_result = generate_test_case()
        solution = Solution()
        assert solution.checkEquivalence(root1, root2) == expected_result
        print(f"root1 = {serialize_tree(root1)}, root2 = {serialize_tree(root2)}")
        test_case_generator_results.append(f"root1 = {serialize_tree(root1)}, root2 = {serialize_tree(root2)}")

    return test_case_generator_results

def serialize_tree(root):
    if root is None:
        return "[]"

    queue = [root]
    res = []
    while queue:
        node = queue.pop(0)
        if node is None:
            res.append('null')
            continue
        res.append(str(node.val))
        queue.append(node.left)
        queue.append(node.right)

    while res and res[-1] == 'null':
        res.pop()

    return '[' + ','.join(res) + ']'

if __name__ == "__main__":
    num_tests = 100  # You can change this to generate more test cases
    test_case_generator_results = test_generated_test_cases(num_tests)

```
