# Check your own program locally

Compile your solution, then pass the exercise slug and the executable path to the checker from the repository root. For example:

```sh
c++ -std=c++17 solution.cpp -o my-solution
python3 scripts/check_practice.py increments ./my-solution
```

On Windows, pass the path to your compiled `.exe`. Each test starts the executable with a fresh stdin. The checker compares output tokens, so spaces and newlines may differ. A passing sample suite is a starting point for additional tests.

## Session 1 · Positive increments

Read a count followed by that many signed integers. Print the sum of the positive entries. The count can be zero or as large as 200,000. Each entry has absolute value at most 10⁹.

Try count `5` followed by `3 -2 0 4 -9`. The answer is `7`. The fixture suite also checks zero, negative entries, and a sum greater than 32-bit signed range. Use slug `increments`. [Input/output fixtures](increments.json)

## Session 2 · First reachable group

Read a positive vertex count and an edge count, followed by undirected edges between zero-based vertices. Print the number of vertices reachable from vertex 0, including vertex 0. The graph may have up to 200,000 vertices and edges.

With four vertices and edges `0 2` and `1 3`, the answer is `2`. Use slug `reachable`. [Input/output fixtures](reachable.json)

## Session 3 · Two boxes

Read a count from 1 through 18, a target, and that many nonnegative weights. Print the number of index subsets whose weights add up to the target. An empty subset qualifies when the target is zero. Equal weights at different positions are distinct choices. The weights and target are at most 10⁹.

For weights `1 1 2` and target `2`, the answer is `2`. Use slug `boxes`. [Input/output fixtures](boxes.json)
