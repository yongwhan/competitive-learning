# Problem sets

Try the judge task before revealing its hint or consulting the reference. For each problem, write a small test and justify the running time. For longer sequences, use [ICPC University’s practice index](https://u.icpc.global/problems/) and [mapped starter set](https://u.icpc.global/problems/starter-set/).

For offline feedback on your own executable, try the [local practice checker](local/) for SHP and the DP workshop, or the [signed-out Contest 4 exercises](../training-camps/mexico-2026/contest-04/local-practice.md).

## Session 1: Complexity and basic I/O

If Codeforces shows a browser challenge or asks you to sign in, use [signed-out Session 1 practice](#signed-out-session-1-practice).

| Order | Task | Focus | Reference |
| --- | --- | --- | --- |
| Warm-up | [CSES 1068 · Weird Algorithm](https://cses.fi/problemset/task/1068) | Trace a loop and use a type large enough for intermediate values | [Session 1 notes](../courses/science-honors-program/fall-2026/session-01/) |
| Core | [Codeforces 158A · Next Round](https://codeforces.com/problemset/problem/158/A) | Count in one pass. Check a tie at the cutoff and scores of zero. | [Archived solution](https://github.com/yongwhan/competitive-programming-solutions/blob/main/codeforces/158A.cpp) |
| Stretch | [Codeforces 1A · Theatre Square](https://codeforces.com/problemset/problem/1/A) | Compute an integer result in constant time and check overflow. | [Archived solution](https://github.com/yongwhan/competitive-programming-solutions/blob/main/codeforces/1A.cpp) |

<details>
<summary>Hints for Session 1</summary>

- Weird Algorithm: Print each value before changing it. Test the input 1.
- Next Round: The score at position k sets one threshold. A qualifying score also has to be positive.
- Theatre Square: Round up the tile count along each side separately, then multiply.

</details>

For another boundary exercise, try [Codeforces 71A · Way Too Long Words](https://codeforces.com/problemset/problem/71/A) and compare with the [archived solution](https://github.com/yongwhan/competitive-programming-solutions/blob/main/codeforces/71A.cpp).

### Signed-out Session 1 practice

The CSES statements below are public while signed out. You can work through the examples and test your programs locally. Sign in to CSES to submit to its judge.

| Order | Task | Focus |
| --- | --- | --- |
| Warm-up | [CSES 1068 · Weird Algorithm](https://cses.fi/problemset/task/1068) | Trace a loop and allow for large intermediate values. |
| Core | [CSES 1083 · Missing Number](https://cses.fi/problemset/task/1083) | Read the numbers in one pass and justify the integer type used for the sum. |
| Stretch | [CSES 1618 · Trailing Zeros](https://cses.fi/problemset/task/1618) | Count factors of five without computing the factorial. Test a multiple of 25. |

## Session 2: Containers and traversal

| Order | Task | Focus |
| --- | --- | --- |
| Warm-up | [CSES 1621 · Distinct Numbers](https://cses.fi/problemset/task/1621) | Count unique values with a set or a sorted vector. |
| Core | [CSES 1666 · Building Roads](https://cses.fi/problemset/task/1666) | Find connected components by repeating a traversal. |
| Stretch | [CSES 1667 · Message Route](https://cses.fi/problemset/task/1667) | Reconstruct a shortest path in an unweighted graph. |

<details>
<summary>Hints for Session 2</summary>

- Distinct Numbers: Each unique key appears once in a set.
- Building Roads: Keep one representative from each connected component. Connect the representatives in a chain.
- Message Route: When you first enqueue a vertex, record the vertex it came from.

</details>

## Session 3: Complete search

| Order | Task | Focus |
| --- | --- | --- |
| Warm-up | [Codeforces 1985B · Maximum Multiple Sum](https://codeforces.com/problemset/problem/1985/B) | Enumerate a small range of candidate divisors. |
| Core | [CSES 1622 · Creating Strings](https://cses.fi/problemset/task/1622) | Enumerate distinct permutations in lexicographic order. |
| Stretch | [CSES 1624 · Chessboard and Queens](https://cses.fi/problemset/task/1624) | Generate candidates that already satisfy the row and column rules. |

<details>
<summary>Hints for Session 3</summary>

- Maximum Multiple Sum: For a candidate x, enumerate x, 2x, 3x, and so on through n.
- Creating Strings: Start from the sorted string and repeatedly generate the next permutation.
- Chessboard and Queens: A permutation of columns decides one cell for each row. Compare row and column differences to detect shared diagonals.

</details>

### Signed-out Session 3 warm-up

Start with [Two Boxes](local/#session-3--two-boxes), an original exercise with local fixtures. On the first sample, list the subsets before writing the enumeration loop. If you want a public judge statement next, open [CSES Creating Strings](https://cses.fi/problemset/task/1622). Read the statement and run samples locally. Sign in to submit.

## Dynamic programming

| Problem | Focus | Reference |
| --- | --- | --- |
| [CSES 1722 · Fibonacci Numbers](https://cses.fi/problemset/task/1722) | Apply binary exponentiation to a two-value recurrence. | [Workshop notes](../training-camps/mexico-2026/dynamic-programming/notes.md#sequence-dp-and-large-queries--slides-412) |
| [CSES 1131 · Tree Diameter](https://cses.fi/problemset/task/1131) | Combine the two best child heights at a node. | [Workshop notes](../training-camps/mexico-2026/dynamic-programming/notes.md#tree-dp--slides-1323) |
| [UVa 10003 · Cutting Sticks](https://onlinejudge.org/external/100/10003.pdf) | Choose the first cut and split the interval into two subproblems. | [Archived solution](https://github.com/yongwhan/competitive-programming-solutions/blob/main/uva/10003.cpp) |
| [UVa 10405 · Longest Common Subsequence](https://onlinejudge.org/external/104/10405.pdf) | Compare the final characters of two prefixes. | [C++17 reference implementation](https://github.com/yongwhan/competitive-programming-library/blob/master/include/dynamic-programming/longest_common_subsequence.hpp) |

For more tasks, filter the [solutions catalog](https://github.com/yongwhan/competitive-programming-solutions/blob/main/index/problems.csv) by judge, rating, or tag.
