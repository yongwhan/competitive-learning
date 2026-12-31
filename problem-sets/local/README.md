# Check your own program locally

Compile your solution, then pass the exercise slug and the executable path to the checker from the repository root. For example:

```sh
c++ -std=c++17 solution.cpp -o my-solution
python3 scripts/check_practice.py increments ./my-solution
```

On Windows, pass the path to your compiled `.exe`. Each test starts the executable with a fresh stdin. Print plain UTF-8 text. The checker compares output tokens, so spaces and newlines may differ. A passing sample suite is a starting point for additional tests.

## Session 1 · Positive increments

Read a count followed by that many signed integers. Print the sum of the positive entries. The count can be zero or as large as 200,000. Each entry has absolute value at most 10⁹.

Try count `5` followed by `3 -2 0 4 -9`. The answer is `7`. The fixture suite also checks zero, negative entries, and a sum greater than 32-bit signed range. Use slug `increments`. [Input/output fixtures](increments.json)

## Session 2 · First reachable group

Read a positive vertex count and an edge count, followed by undirected edges between zero-based vertices. Print the number of vertices reachable from vertex 0, including vertex 0. The graph may have up to 200,000 vertices and edges.

With four vertices and edges `0 2` and `1 3`, the answer is `2`. The order of endpoints does not matter. With three vertices and lines `1 0` and `2 1`, the answer is `3`. If your program prints `1` on this case, trace which neighbors it stored for vertex 0. Use slug `reachable`. [Input/output fixtures](reachable.json)

## Session 3 · Two boxes

Read a count from 1 through 18, a target, and that many nonnegative weights. Print the number of index subsets whose weights add up to the target. An empty subset qualifies when the target is zero. Equal weights at different positions are distinct choices. The weights and target are at most 10⁹.

For weights `1 1 2` and target `2`, the answer is `2`. The full subset can weigh 18 × 10⁹, so use a signed 64-bit integer for the running sum. The checker includes a target of zero where the empty subset is the only match and the full subset weighs exactly 2³². Use slug `boxes`. [Input/output fixtures](boxes.json)

## Dynamic programming · Four workshop blocks

Use the following tasks for each block. Write a solution or trace it first. Use the companion notes to check the state and the [workshop answer key](../../training-camps/mexico-2026/dynamic-programming/answers.md) or the linked reference to check your approach.

| Block | Task and input | Checker slug | Reference |
| --- | --- | --- | --- |
| Sequence | Read one n, 0 ≤ n ≤ 10¹⁸. Print F(n) modulo 1,000,000,007, with F(0) = 0 and F(1) = 1. | [`dp-sequence`](dp-sequence.json) | [Matrix Fibonacci](../../training-camps/mexico-2026/dynamic-programming/examples/matrix_fibonacci.cpp) |
| Tree | Read n from 1 through 200,000, followed by n − 1 undirected edges of a tree on labels 1 through n. Print its diameter in edges. | [`dp-tree`](dp-tree.json) | [Tree diameter](../../training-camps/mexico-2026/dynamic-programming/examples/tree_diameter.cpp) |
| Interval | Read one line of at most 2,000 ASCII characters, including any spaces. Print how many positional substrings are palindromes. A blank line has zero. | [`dp-palindromes`](dp-palindromes.json) | [Palindrome counter](../../training-camps/mexico-2026/dynamic-programming/examples/palindromic_substrings.cpp) |
| Split | Read a stick length from 1 through 10⁹, a cut count from 0 through 300, then the strictly increasing interior cuts. Print the minimum total cost when each cut costs its current piece's length. | [`dp-stick`](dp-stick.json) | [Cutting sticks](../../training-camps/mexico-2026/dynamic-programming/examples/cutting_sticks.cpp) |

## Contest 4 · A–L

The [signed-out Contest 4 index](../../training-camps/mexico-2026/contest-04/local-practice.md) maps all twelve original judge tasks to local skill exercises. Pick a checker slug there and run it with the same command as the SHP exercises.
