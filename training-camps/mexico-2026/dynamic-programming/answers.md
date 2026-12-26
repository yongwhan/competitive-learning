# Answer key · Dynamic programming self-study

[Return to the workshop self-study guide](self-study.md).

## Starter

| Task | State | Base | Evaluation order |
| --- | --- | --- | --- |
| Fibonacci | F(i) is the value at index i | F(0) = 0, F(1) = 1 | Increasing i |
| Tree height | h(v) is the longest downward path starting at v, measured in edges | A leaf has height 0 | Children before their parent |
| Palindrome | pal[l][r] says whether the inclusive interval reads the same backward | Singletons are true; for length two, compare the two characters directly | Increasing interval length |

## Sequence DP

Return the first value in the pair after n updates:

```text
a = 0
b = 1
repeat n times:
    next = a + b
    a = b
    b = next
return a
```

The answers for n = 0, 1, and 10 are **0, 1, and 55**. After ten updates the pair is `(55, 89)`. Reducing each new sum modulo 7 yields **6** for F(10), and the pair then contains `(6, 5)`. The loop runs in O(n) time and keeps a constant number of values.

## Tree DP

For the six-vertex exercise, root the tree at 1. Heights at vertices 1 through 6 are `4, 3, 0, 2, 1, 0`. At vertex 2, the legs to vertices 3 and 6 have lengths 1 and 3. Together they give the path `3–2–4–5–6`, of length **4**. The path `1–2–4–5–6` also has length 4. The executable prints `4`.

The singleton has height and diameter **0**. Each adjacency-list entry is visited a constant number of times, so parent-first order and reverse evaluation take O(n) time. The parent, order, and height arrays take O(n) auxiliary space.

## Palindrome counting

For `ababa`, the true intervals are:

- Length 1: `[0,0], [1,1], [2,2], [3,3], [4,4]`.
- Length 3: `[0,2], [1,3], [2,4]`.
- Length 5: `[0,4]`.

There are **9** occurrences. For `aaa`, every interval is palindromic, giving **6**. The empty string gives **0**. Each interval is tested once using its endpoints and, for a longer interval with matching endpoints, the shorter interior. The table takes O(n²) time and O(n²) space.

## Cutting Sticks

For length 20 and cuts 3, 8, and 10, the candidate totals are:

| First cut | Immediate cost | Left cost | Right cost | Total |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 20 | 0 | 24 | 44 |
| 8 | 20 | 8 | 12 | 40 |
| 10 | 20 | 17 | 0 | 37 |

The minimum is **37**. Cut first at 10 (cost 20), then at 3 in [0,10] (cost 10), then at 8 in [3,10] (cost 7). With no cuts, the cost is **0**. With only a cut at 8, the cost is **20**.

```text
positions = [0] + sorted(cuts) + [length]
m = size of positions
initialize cost[0..m-1][0..m-1] to 0
for gap from 2 through m-1:
    for i from 0 through m-1-gap:
        j = i + gap
        cost[i][j] = infinity
        for k from i+1 through j-1:
            candidate = positions[j] - positions[i] + cost[i][k] + cost[k][j]
            cost[i][j] = min(cost[i][j], candidate)
return cost[0][m-1]
```

The first cut fixes the two independent subproblems. Trying every possible first cut covers every complete cut order. For k required cuts there are O((k+2)²) states and O(k+2) candidate splits per state, giving O(k³) time and O(k²) space as k grows.
