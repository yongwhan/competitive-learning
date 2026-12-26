# Answer key · SHP Session 1

[Return to the self-study guide](self-study.md).

## Starter

The three-element input prints:

```text
1 2 2
```

Count `0` prints a single blank output line. The sort makes zero comparisons because there are no adjacent pairs.

## Independent tasks

### Pass trace

| Pass | State | Swaps in that pass |
| --- | --- | ---: |
| 1 | `3 3 0 -2 5` | 4 |
| 2 | `3 0 -2 3 5` | 2 |
| 3 | `0 -2 3 3 5` | 2 |
| 4 | `-2 0 3 3 5` | 1 |

The program prints `-2 0 3 3 5`. If your swap count is higher, check that equal values leave the sequence as it is and that each pass skips the final suffix.

### Comparisons and memory

A sorted five-element input takes 4 comparisons, then stops. A reverse-sorted five-element input with distinct values takes 4 + 3 + 2 + 1 = 10. In both cases the sort uses a constant number of indices and flags, so auxiliary space is Θ(1).

### Rolling Fibonacci

The sequence from F(0) through F(7) is `1, 1, 2, 3, 5, 8, 13, 21`. The final live pair is `(13, 21)` and the program prints `21 21`. The recursive and iterative methods start from the same two bases and apply the same addition recurrence. The recursive version recomputes subproblems; the rolling version evaluates each index once.
