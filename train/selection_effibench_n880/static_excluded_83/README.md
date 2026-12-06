# EffiBench 被排除的 83 道题

这里只导出本次训练入口排除的 83 条，未检查其余 917 条。

每个题目文件包含原始题面、标准解、test_case、test_case_generator 和具体排除原因。原始 HF 数据未改动。

本目录完成字段核对和语法检查，**没有执行生成器或验证测试正确性，也没有完成逐题修复审计**。

原始数据：`/home/jiaweiq/hf_cache/datasets/DONG19___effi_bench/default/0.0.0/cdbb570f8e1940f3a60f55fc031bec8b91696571/effi_bench-train.arrow`

| 分类 | 数量 | 题号 |
|---|---:|---|
| 测试语法错误（60） | 60 | [82](problem_0082.md), [101](problem_0101.md), [103](problem_0103.md), [104](problem_0104.md), [107](problem_0107.md), [116](problem_0116.md), [124](problem_0124.md), [126](problem_0126.md), [226](problem_0226.md), [285](problem_0285.md), [314](problem_0314.md), [333](problem_0333.md), [388](problem_0388.md), [437](problem_0437.md), [515](problem_0515.md), [530](problem_0530.md), [543](problem_0543.md), [549](problem_0549.md), [572](problem_0572.md), [639](problem_0639.md), [662](problem_0662.md), [669](problem_0669.md), [671](problem_0671.md), [838](problem_0838.md), [842](problem_0842.md), [876](problem_0876.md), [917](problem_0917.md), [958](problem_0958.md), [965](problem_0965.md), [968](problem_0968.md), [971](problem_0971.md), [979](problem_0979.md), [987](problem_0987.md), [1022](problem_1022.md), [1038](problem_1038.md), [1120](problem_1120.md), [1123](problem_1123.md), [1256](problem_1256.md), [1257](problem_1257.md), [1315](problem_1315.md), [1325](problem_1325.md), [1332](problem_1332.md), [1430](problem_1430.md), [1457](problem_1457.md), [1469](problem_1469.md), [1530](problem_1530.md), [1541](problem_1541.md), [1612](problem_1612.md), [1644](problem_1644.md), [1676](problem_1676.md), [1721](problem_1721.md), [1849](problem_1849.md), [1871](problem_1871.md), [1888](problem_1888.md), [2096](problem_2096.md), [2108](problem_2108.md), [2331](problem_2331.md), [2397](problem_2397.md), [2606](problem_2606.md), [2936](problem_2936.md) |
| 测试为空（14） | 14 | [207](problem_0207.md), [219](problem_0219.md), [295](problem_0295.md), [399](problem_0399.md), [936](problem_0936.md), [1025](problem_1025.md), [1286](problem_1286.md), [1477](problem_1477.md), [1559](problem_1559.md), [1658](problem_1658.md), [2561](problem_2561.md), [2780](problem_2780.md), [2867](problem_2867.md), [2930](problem_2930.md) |
| 缺少输入与调用（3） | 3 | [31](problem_0031.md), [75](problem_0075.md), [189](problem_0189.md) |
| 自定义类入口未支持（5） | 5 | [362](problem_0362.md), [981](problem_0981.md), [1157](problem_1157.md), [1483](problem_1483.md), [2080](problem_2080.md) |
| 题目与测试错配（1） | 1 | [1650](problem_1650.md) |

## 逐题清单

| 题号 | 题目 | 分类 |
|---:|---|---|
| [31](problem_0031.md) | Next Permutation | 缺少输入与调用（3） |
| [75](problem_0075.md) | Sort Colors | 缺少输入与调用（3） |
| [82](problem_0082.md) | Remove Duplicates from Sorted List II | 测试语法错误（60） |
| [101](problem_0101.md) | Symmetric Tree | 测试语法错误（60） |
| [103](problem_0103.md) | Binary Tree Zigzag Level Order Traversal | 测试语法错误（60） |
| [104](problem_0104.md) | Maximum Depth of Binary Tree | 测试语法错误（60） |
| [107](problem_0107.md) | Binary Tree Level Order Traversal II | 测试语法错误（60） |
| [116](problem_0116.md) | Populating Next Right Pointers in Each Node | 测试语法错误（60） |
| [124](problem_0124.md) | Binary Tree Maximum Path Sum | 测试语法错误（60） |
| [126](problem_0126.md) | Word Ladder II | 测试语法错误（60） |
| [189](problem_0189.md) | Rotate Array | 缺少输入与调用（3） |
| [207](problem_0207.md) | Course Schedule | 测试为空（14） |
| [219](problem_0219.md) | Contains Duplicate II | 测试为空（14） |
| [226](problem_0226.md) | Invert Binary Tree | 测试语法错误（60） |
| [285](problem_0285.md) | Inorder Successor in BST | 测试语法错误（60） |
| [295](problem_0295.md) | Find Median from Data Stream | 测试为空（14） |
| [314](problem_0314.md) | Binary Tree Vertical Order Traversal | 测试语法错误（60） |
| [333](problem_0333.md) | Largest BST Subtree | 测试语法错误（60） |
| [362](problem_0362.md) | Design Hit Counter | 自定义类入口未支持（5） |
| [388](problem_0388.md) | Longest Absolute File Path | 测试语法错误（60） |
| [399](problem_0399.md) | Evaluate Division | 测试为空（14） |
| [437](problem_0437.md) | Path Sum III | 测试语法错误（60） |
| [515](problem_0515.md) | Find Largest Value in Each Tree Row | 测试语法错误（60） |
| [530](problem_0530.md) | Minimum Absolute Difference in BST | 测试语法错误（60） |
| [543](problem_0543.md) | Diameter of Binary Tree | 测试语法错误（60） |
| [549](problem_0549.md) | Binary Tree Longest Consecutive Sequence II | 测试语法错误（60） |
| [572](problem_0572.md) | Subtree of Another Tree | 测试语法错误（60） |
| [639](problem_0639.md) | Decode Ways II | 测试语法错误（60） |
| [662](problem_0662.md) | Maximum Width of Binary Tree | 测试语法错误（60） |
| [669](problem_0669.md) | Trim a Binary Search Tree | 测试语法错误（60） |
| [671](problem_0671.md) | Second Minimum Node In a Binary Tree | 测试语法错误（60） |
| [838](problem_0838.md) | Push Dominoes | 测试语法错误（60） |
| [842](problem_0842.md) | Split Array into Fibonacci Sequence | 测试语法错误（60） |
| [876](problem_0876.md) | Middle of the Linked List | 测试语法错误（60） |
| [917](problem_0917.md) | Reverse Only Letters | 测试语法错误（60） |
| [936](problem_0936.md) | Stamping The Sequence | 测试为空（14） |
| [958](problem_0958.md) | Check Completeness of a Binary Tree | 测试语法错误（60） |
| [965](problem_0965.md) | Univalued Binary Tree | 测试语法错误（60） |
| [968](problem_0968.md) | Binary Tree Cameras | 测试语法错误（60） |
| [971](problem_0971.md) | Flip Binary Tree To Match Preorder Traversal | 测试语法错误（60） |
| [979](problem_0979.md) | Distribute Coins in Binary Tree | 测试语法错误（60） |
| [981](problem_0981.md) | Time Based Key | 自定义类入口未支持（5） |
| [987](problem_0987.md) | Vertical Order Traversal of a Binary Tree | 测试语法错误（60） |
| [1022](problem_1022.md) | Sum of Root To Leaf Binary Numbers | 测试语法错误（60） |
| [1025](problem_1025.md) | Divisor Game | 测试为空（14） |
| [1038](problem_1038.md) | Binary Search Tree to Greater Sum Tree | 测试语法错误（60） |
| [1120](problem_1120.md) | Maximum Average Subtree | 测试语法错误（60） |
| [1123](problem_1123.md) | Lowest Common Ancestor of Deepest Leaves | 测试语法错误（60） |
| [1157](problem_1157.md) | Online Majority Element In Subarray | 自定义类入口未支持（5） |
| [1256](problem_1256.md) | Encode Number | 测试语法错误（60） |
| [1257](problem_1257.md) | Smallest Common Region | 测试语法错误（60） |
| [1286](problem_1286.md) | Iterator for Combination | 测试为空（14） |
| [1315](problem_1315.md) | Sum of Nodes with Even | 测试语法错误（60） |
| [1325](problem_1325.md) | Delete Leaves With a Given Value | 测试语法错误（60） |
| [1332](problem_1332.md) | Remove Palindromic Subsequences | 测试语法错误（60） |
| [1430](problem_1430.md) | Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree | 测试语法错误（60） |
| [1457](problem_1457.md) | Pseudo | 测试语法错误（60） |
| [1469](problem_1469.md) | Find All The Lonely Nodes | 测试语法错误（60） |
| [1477](problem_1477.md) | Find Two Non | 测试为空（14） |
| [1483](problem_1483.md) | Kth Ancestor of a Tree Node | 自定义类入口未支持（5） |
| [1530](problem_1530.md) | Number of Good Leaf Nodes Pairs | 测试语法错误（60） |
| [1541](problem_1541.md) | Minimum Insertions to Balance a Parentheses String | 测试语法错误（60） |
| [1559](problem_1559.md) | Detect Cycles in  | 测试为空（14） |
| [1612](problem_1612.md) | Check If Two Expression Trees are Equivalent | 测试语法错误（60） |
| [1644](problem_1644.md) | Lowest Common Ancestor of a Binary Tree II | 测试语法错误（60） |
| [1650](problem_1650.md) | Lowest Common Ancestor of a Binary Tree III | 题目与测试错配（1） |
| [1658](problem_1658.md) | Minimum Operations to Reduce X to Zero | 测试为空（14） |
| [1676](problem_1676.md) | Lowest Common Ancestor of a Binary Tree IV | 测试语法错误（60） |
| [1721](problem_1721.md) | Swapping Nodes in a Linked List | 测试语法错误（60） |
| [1849](problem_1849.md) | Splitting a String Into Descending Consecutive Values | 测试语法错误（60） |
| [1871](problem_1871.md) | Jump Game VII | 测试语法错误（60） |
| [1888](problem_1888.md) | Minimum Number of Flips to Make the Binary String Alternating | 测试语法错误（60） |
| [2080](problem_2080.md) | Range Frequency Queries | 自定义类入口未支持（5） |
| [2096](problem_2096.md) | Step | 测试语法错误（60） |
| [2108](problem_2108.md) | Find First Palindromic String in the Array | 测试语法错误（60） |
| [2331](problem_2331.md) | Evaluate Boolean Binary Tree | 测试语法错误（60） |
| [2397](problem_2397.md) | Maximum Rows Covered by Columns | 测试语法错误（60） |
| [2561](problem_2561.md) | Rearranging Fruits | 测试为空（14） |
| [2606](problem_2606.md) | Find the Substring With Maximum Cost | 测试语法错误（60） |
| [2780](problem_2780.md) | Minimum Index of a Valid Split | 测试为空（14） |
| [2867](problem_2867.md) | Count Valid Paths in a Tree | 测试为空（14） |
| [2930](problem_2930.md) | Number of Strings Which Can Be Rearranged to Contain Substring | 测试为空（14） |
| [2936](problem_2936.md) | Number of Equal Numbers Blocks | 测试语法错误（60） |
