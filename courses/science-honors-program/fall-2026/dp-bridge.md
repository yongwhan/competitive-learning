# From complete search to dynamic programming

Allow 25–35 minutes. Start after [SHP Session 3](session-03/self-study.md). You need arrays, a function that calls itself, and the ability to explain how many candidates a loop considers.

## 1. Trace the complete search

A robot starts at tile 0. It may advance one or two tiles, and must land exactly on its target. Order matters, so the sequences `1, 2` and `2, 1` differ. List every way to reach tile 4.

For a recursive program, let `ways(k)` count routes using exactly k more tiles. Return 1 for k = 0 and 0 for k < 0. Otherwise, return `ways(k - 1) + ways(k - 2)`. Draw the calls for `ways(4)` and circle repeated calls with the same k.

## 2. Store repeated results

Memoize each nonnegative k after computing it. A separate `computed` array lets you distinguish a stored zero from an unseen state. Then implement the same recurrence by filling an array from index 0 upward. Compare both implementations on k = 0, 1, 2, and 4.

| k | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| ways(k) | 1 | 1 | 2 | 3 | 5 |

The uncached search revisits states. Memoization and a table each compute O(k) states with O(1) work per state. The bottom-up version can keep only the most recent two values. For an exact count, limit this exercise to k ≤ 30.

## Readiness check

1. List the five routes to tile 4. Explain why tile 0 has one route.
2. Explain why a memoization key of k alone is enough here.
3. Suppose tile 2 is forbidden. Redefine the state as `ways_to[i]`, set `ways_to[2] = 0`, and compute the count at tile 4.

<details>
<summary>Check your answers</summary>

- The routes are `1111`, `112`, `121`, `211`, and `22`. At tile 0, doing nothing is one valid route.
- Only the remaining distance constrains the next move. How the robot got there adds no relevant information.
- The counts at tiles 0 through 4 are 1, 1, 0, 1, 1. The sole route to tile 4 is `121`.

</details>

Continue with the [dynamic programming self-study workshop](../../../training-camps/mexico-2026/dynamic-programming/self-study.md).
