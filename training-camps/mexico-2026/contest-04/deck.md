# Division C · Contest 4 Editorial

Problems A–L

Christian Yongwhan Lim · Training Camp México 2026

ITESO, Guadalajara, Jalisco · August 7, 2026

<!-- slide -->

# Contest map

<!-- row headers -->

| Problem | CF rating | Key idea |
| --- | ---: | --- |
| A | 800 | Mode of three candidates |
| B | 900 | Sorting and two pointers |
| C | 1000 | Prefix minimum or suffix maximum |
| D | 1100 | Parity-sum invariant |
| E | 1100 | Import minima from one side |
| F | 1200 | Pair-sum interval |
| G | 1200 | Earliest legal cut |
| H | 1300 | Digit minus travel cost |
| I | 1300 | Degree layers |
| J | 1400 | Zero-sum construction |
| K | 1500 | Interleaving DP |
| L | 1600 | DP by tree depth |

<!-- slide -->

# A. Fibonacciness

Only a3 is missing. The three Fibonacci equalities require, respectively:

- a3 = a1 + a2
- a3 = a4 − a2
- a3 = a5 − a4

Choose the most frequent candidate. Each equality forces exactly one candidate, so the maximum frequency is also the best score.

Example: [1, 1, ?, 3, 5] gives 2 for all three candidates and score 3. Time and memory: O(1).

<!-- slide -->

# B. Game of Mathletes

The minimax score equals the maximum number of disjoint pairs with sum k. For [1, 2, 2, 3] and k = 4, pair 1 with 3 and 2 with 2.

If Alice picks x and k − x remains, Bob takes that complement. Otherwise, Bob can take another unpaired value: the count of unpaired values before Alice's pick was even.

Sort and use two pointers. Take both endpoints when they sum to k, advance the left endpoint when the sum is too small, and retreat the right endpoint when it is too large.

Time O(n log n), with O(1) memory beyond the sort's memory.

<!-- slide -->

# C. Prefix Min and Suffix Max

Mark a[i] if it is a prefix minimum or a suffix maximum. For [1, 3, 5, 4, 7, 2], the answer is 100011.

If neither test passes, a smaller value remains to its left and a larger value to its right while a[i] survives. A prefix operation reaching it then takes a smaller value, and a suffix operation reaching it takes a larger value.

If a[i] is a prefix minimum, collapse the prefix through i to a[i]. If anything remains to its right, collapse it by taking the suffix maximum. With two values left, take the whole-array min or max that keeps a[i]. The suffix-maximum case is symmetric.

Two linear scans suffice. Time O(n) and O(n) space for the answer.

[Original problem: Codeforces 2123C](https://codeforces.com/problemset/problem/2123/C)

<!-- slide -->

# D. Transfusion

A transfer between i − 1 and i + 1 preserves each parity class's sum. Compute the two parity sums and counts. Each mean must be an integer, and the two means must agree.

For [3, 2, 1] with one-based indexing, the odd mean is (3 + 1)/2 = 2 and the even mean is 2/1 = 2, so equalization is possible.

Same-parity positions form paths under the allowed transfers. Each path can redistribute its total to its common nonnegative mean. Time O(n) and auxiliary memory O(1).

<!-- slide -->

# E. Subsequence Update

Pair the first selected index with the last, the second with the penultimate, and so on. While both outside groups have indices left, reversal swaps outside with outside.

After one outside group runs out, every swap that crosses the target boundary uses the remaining outside side. Inside-inside swaps preserve the sum.

On either side, pick equally many inside positions and outside values. Reversing those selected indices exchanges the two groups.

Let m be the target length. Take the smaller sum of the m smallest values in a[1..r] and in a[l..n]. Time O(n log n).

[Original problem: Codeforces 2063B](https://codeforces.com/problemset/problem/2063/B)

<!-- slide -->

# F. Counting Pairs

Let S be the sum of all values. Removing a[i] and a[j] leaves a sum in [x, y] precisely when a[i] + a[j] lies in [S − y, S − x].

Sort the array. For each i, count j > i with a[j] in [S − y − a[i], S − x − a[i]] using lower_bound and upper_bound. The restriction j > i counts each pair once.

With S = 19 and target [9, 11], the two copies each of the pairs 3 + 6 and 4 + 6 qualify. Use 64-bit sums and counts. Time O(n log n).

<!-- slide -->

# G. Cool Partition

A legal segment must contain every value seen so far in the prefix at its end. Track distinct counts for the prefix and the segment and cut at the first equality.

For an optimal cut that comes later, move the skipped elements into its next segment. That segment already contains every value of the original segment, so its set stays unchanged. The earlier cut still contains every previously required value.

If the final suffix never reaches equality, merge it into the last counted segment. The number of counted segments stays optimal.

Time O(n log n) with ordered sets, or O(n) with value-indexed marks and counts.

[Original problem: Codeforces 2117C](https://codeforces.com/problemset/problem/2117/C)

<!-- slide -->

# H. Digital string maximization

At each index i, choose the largest reachable digit: score(j) = s[j] - (j - i), for i &lt;= j &lt;= min(i + 9, n - 1). Move it left, decrementing it on each swap.

For a tie j &lt; k with digits a and b, b = a + (k - j). Take j first, then move k to j + 1. The resulting suffix matches taking k first except for a + 1 in place of a at j + 1.

Any subsequent legal suffix swaps from the latter arrangement also work with that extra unit. Thus an earlier tied choice can do at least as well. Time O(n).

[Original problem: Codeforces 2050D](https://codeforces.com/problemset/problem/2050/D)

<!-- slide -->

# I. Forever Winter

A snowflake has a center, x intermediate vertices, and xy leaves. The center and intermediates have degree greater than one.

If q vertices have degree greater than one and L are leaves, use x = q − 1 and y = L/x. This still works when the center and intermediate degrees coincide.

For q = 4 and L = 6, the parameters are x = 3 and y = 2. Counting degrees takes O(n + m) time and O(n) memory.

<!-- slide -->

# J. The Trail

Choose zero as the common row and column sum. Keep running row and column sums. Before moving down, set the current path cell to the negative of its row sum. Before moving right, use the negative of its column sum. Update both sums after filling a cell.

At the last cell, the remaining row and column sums agree. Negate either to finish.

```
Grid before: [0 0 0; 0 1 0], path RRD
Grid after:  [0 -1 1; 0 1 -1]
```

Time O(nm) to read and output the grid. Auxiliary memory O(n + m).

<!-- slide -->

# K. Three Strings

dp[i][j] is the minimum mismatch count after consuming i characters from a and j from b. Initialize all cells to infinity, except dp[0][0] = 0.

```pseudocode
for i = 0..len(a), for j = 0..len(b):
    if dp[i][j] is infinity: continue
    if i < len(a): relax dp[i+1][j] by dp[i][j] + (a[i] != c[i+j])
    if j < len(b): relax dp[i][j+1] by dp[i][j] + (b[j] != c[i+j])
```

Advance one source index at a time. Add one mismatch only if the chosen character differs from the target. The answer uses all characters from both sources.

Time O(len(a) * len(b)). Use rolling rows for O(len(b)) space.

[Original problem: Codeforces 2050E](https://codeforces.com/problemset/problem/2050/E)

<!-- slide -->

# L. Tree Jumps: subtract the parent

Let dp[v] count sequences ending at v, and T[d] sum these counts at depth d. Set dp[root] = 1 and dp[v] = 1 for every depth-one vertex.

For depth d &gt;= 2, all vertices at depth d-1 can precede v except parent[v]. Compute dp[v] = T[d-1] - dp[parent[v]] modulo 998244353.

Process one depth at a time. Normalize after subtraction and sum dp[v] over all vertices modulo 998244353.

Time and auxiliary space are both O(n).

[Original problem: Codeforces 2070D](https://codeforces.com/problemset/problem/2070/D)

<!-- slide -->

# Contest 4 · Review

- Pair counts and extrema: B and C.
- Invariants and transformations: D uses parity sums; F turns removed-sum bounds into pair sums; I uses degree layers; J closes one row or column at a time.
- Greedy boundaries and scores: G uses early legal cuts; H accounts for travel cost.
- Small DP states: K interleaves two strings; L works one tree depth at a time.

Find the invariant, justify the transition, and implement the smallest sufficient state.

<!-- slide -->

# Gracias

![Training Camp México participants and instructors gather for a group photograph in the lecture hall.](figures/camp-group.jpg)

Find the invariant. Prove it. Implement it cleanly.
