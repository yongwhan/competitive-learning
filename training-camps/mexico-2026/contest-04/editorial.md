# Contest 4 · Text editorial

The [problem index](README.md) links the original statements and corresponding PDF pages. Try the problem before opening its explanation.

## A. Fibonacciness

The only unknown is a3. The three equalities require a3 to equal a1 + a2, a4 − a2, or a5 − a4, respectively. The maximum score is the largest frequency among the three candidates. Time and space are O(1).

## B. Game of Mathletes

Form the maximum number of disjoint pairs that sum to k. This bounds the number of points in any play. Bob can attain it by responding with a complement whenever one remains. Otherwise, Bob removes another unpaired value. The unpaired count is even before Alice picks, so such a value is available. Sort and count valid pairs with two pointers in O(n log n) time.

## C. Prefix Min and Suffix Max

Mark each value that is a prefix minimum or a suffix maximum. If a value is neither, a smaller value exists to the left and a larger one to the right. While the value survives, operations confined to either side preserve such a witness, and an operation spanning it discards it. If the value is a prefix minimum, collapse the prefix through that position. If there are any entries left on the right, collapse them with a suffix maximum. Of the two resulting values, take the whole-array minimum or maximum that preserves the target. The suffix-maximum case is symmetric. Two scans suffice in O(n) time.

## D. Transfusion

Only positions of the same parity exchange units. Their sums are invariant, so each parity class must have an integer mean and the two means must agree. Each parity class forms a path of legal transfers, so it can redistribute its total to its common nonnegative mean. Use wide integers for sums and scan in O(n) time.

## E. Subsequence Update

Let the target interval be [l, r] and its length be m. In a selected subsequence, the indices occur in left-outside, inside, then right-outside order. Reversal swaps the first selected index with the last, the second with the penultimate, and so on. As long as both outside groups are present, these pairs swap outside with outside. Once one side runs out, all pairs crossing the interval boundary use the remaining outside side. Swaps inside the interval preserve its sum.

For either outside side, any equal-size choice of values to bring in and positions to replace can be realized by reversing the subsequence formed by those two groups. Therefore the best interval contents with that side available are the m smallest values in the union of that side and the interval. Sort a[1..r] and a[l..n] separately and take the smaller of the two sums. If all m smallest values already lie inside, reversing a single position retains them. Time O(n log n), extra space O(n) for copies.

## F. Counting Pairs

Let S be the total array sum. Deleting positions i and j leaves a value in [x, y] exactly when a[i] + a[j] belongs to [S − y, S − x]. Sort and, for each i, use lower and upper bounds in the suffix j > i. This counts every qualifying pair once. Use 64-bit integers for S, the bounds, and the answer. Time O(n log n).

## G. Cool Partition

[C++17 reference](examples/cool_partition.cpp) using the original judge input format.

Track the distinct values in the prefix and in the current segment. When the two sets become equal, close the segment and clear the segment's set. To justify the earliest legal cut, take an optimal partition whose first cut is later. Move the skipped tail into its following segment. That segment already contains every value from the original first segment, so its set stays unchanged. The shortened first segment contains all previously required values, and any value it contains still appears in the following segment. If the last suffix cannot close, merge it into the preceding segment. Time O(n log n) with ordered sets or O(n) using value-indexed marks and counts.

## H. Digital string maximization

[C++17 reference](examples/digital_string_maximization.cpp) using the original judge input format.

Fix the result from left to right. A digit d at j can reach i with score d − (j − i) by moving left directly, paying one per adjacent swap. Any path that gets it there pays at least that much. Only j ≤ i + 9 can matter. Choose the highest nonnegative score, then apply the actual swaps and decrements.

If positions j < k tie with original digits a and b, then b = a + (k − j). Moving j to i and then moving k to j + 1 produces the same suffix as moving k straight to i, except the digit at j + 1 is a + 1 in place of a. Any legal suffix moves from the latter arrangement can be replayed from the former: the extra unit travels with its digit and keeps each decrement legal. Thus the earlier tied choice can do at least as well. Time O(n), scanning and shifting at most nine places per output digit.

## I. Forever Winter

Under the snowflake constraints, the center and its x neighbors have degree greater than one. The xy remaining vertices are leaves. If q vertices have degree greater than one and L are leaves, recover x = q − 1 and y = L/x. This works even when the center and intermediate degrees coincide. Time O(n + m) and space O(n).

## J. The Trail

Set the common row and column sum to zero. Track row and column sums over the current grid. When a path move leaves a row, fill the current cell with the negative of that row sum and update both sums. Do the equivalent with the column sum when leaving a column. At the final cell, the remaining row and column sums agree because they are each the sum of the entire grid. Use 64-bit arithmetic. Time O(nm), with O(n + m) space in addition to the grid.

## K. Three Strings

[C++17 reference](examples/three_strings.cpp) using the original judge input format.

For strings a and b of lengths m and n, define dp[i][j] as the minimum mismatches against the first i + j characters of c after consuming i from a and j from b. Fill the table with infinity (m + n + 1 suffices), then set dp[0][0] = 0.

Visit i = 0..m and j = 0..n in increasing order. From a reachable state, compare the next source character with c[i+j] using zero-based indexing.

- If i < m, relax dp[i+1][j] with dp[i][j] + (a[i] != c[i+j]).
- If j < n, relax dp[i][j+1] with dp[i][j] + (b[j] != c[i+j]).

When both strings are exhausted, neither transition runs. Every interleaving ends with a character from exactly one of the two sources, so the transitions cover every possibility. The answer is dp[m][n]. Time O(mn) for nonempty inputs, space O(mn), or O(n) with rolling rows.

## L. Tree Jumps

[C++17 reference](examples/tree_jumps.cpp) using the original judge input format.

Let dp[v] count legal jump sequences ending at v, and let T[d] sum dp over vertices at depth d. The root and each child have count 1. At depth d ≥ 2, the only forbidden predecessor at depth d − 1 is v's parent, so dp[v] = T[d−1] − dp[parent[v]] modulo 998244353. Process depths in order, normalize the subtraction, and sum dp over all vertices. Time and space are O(n).
