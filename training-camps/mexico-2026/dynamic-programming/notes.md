# Dynamic programming from states to structure · Text companion

The [workshop plan](README.md) pairs each block with a practice task. Use the [slide deck](../../../TCMX_2026___DP___Div_C.pdf) for the diagrams.

For every problem, define the state and its boundaries, name the transitions, choose an order that puts dependencies first, and count states and work per transition.

## Sequence DP and large queries · Slides 4–12

With F(0) = 0 and F(1) = 1, F(n) = F(n−1) + F(n−2). The recursion tree contains repeated labels. Memoization collapses identical labels to one node, yielding O(n) time and space. Tabulation evaluates states in increasing n. If the only answer needed is F(n), keep two consecutive values and use O(1) auxiliary space.

For n up to 10¹⁸ modulo an integer, a linear scan is impractical. Multiplying the vector (F(k+1), F(k)) by the matrix with rows (1, 1) and (1, 0) advances the sequence one step. Raise that matrix to the n-th power by repeated squaring to transform (1, 0) to (F(n+1), F(n)). Each iteration halves the remaining exponent, so there are O(log n) constant-size matrix products. Take the modulus at each multiplication and choose arithmetic wide enough for the product.

## Tree DP · Slides 13–23

Root the tree. The drawing shows disjoint child branches once the parent edge is removed. Work in postorder so every child's state is complete before combining it at its parent.

- **Diameter.** A leaf's downward height is zero. At v, keep the largest two values of 1 + height[child], using zero for missing branches. The best path whose highest point is v has length equal to their sum. The answer is the maximum over vertices.
- **Connected sets containing the root.** For every child u, either take nothing or take a connected set containing u. Thus dp[v] is the product of (1 + dp[u]) over children, with empty product 1. Reduce modulo M. The answer is dp[root].
- **Maximum independent set.** If taking v, every child must be skipped. If skipping v, choose the better state for every child. For a leaf, take = 1 and skip = 0. Take the greater root state. Tree matching in the practice ladder is a related problem with states involving edges.

Each recurrence takes O(n) time in total. For a chain of up to 200,000 vertices, prefer an explicit stack and reverse parent-before-child order over deep recursion.

## Interval DP · Slides 24–32

An interval state stores the answer about the contiguous range [l, r]. Shorter intervals appear earlier in the dependency order.

- **Minimum insertions for a palindrome.** Empty and single-character intervals cost zero. Equal endpoints reduce to [l+1, r−1]; different endpoints cost one plus the smaller answer from dropping either endpoint. For `mbadm`, the two outer `m` characters match, and the contained `bad` needs two insertions.
- **Counting palindromic substrings.** An interval is palindromic if the endpoints agree and its length is at most two or its interior is palindromic. Count every true interval, including every single character. In `ababa` the count is 9: five single letters, three length-three intervals, and the whole string.
- **Interval splits.** For Cutting Sticks, treat existing cut positions as interval boundaries. A first interior cut k costs the full interval length and leaves two independent intervals. Each pair of boundaries is a state. Test a stick with zero cuts and one with a single cut.

The first two table algorithms take O(n²) time and space. The splitting recurrence for k cuts takes O(k³) time and O(k²) space.

## Practice ladder · Slides 33–34

Work through [Fibonacci Numbers](https://cses.fi/problemset/task/1722), [Tree Diameter](https://cses.fi/problemset/task/1131), [Tree Matching](https://cses.fi/problemset/task/1130), and [Removal Game](https://cses.fi/problemset/task/1097). [Slimes](https://atcoder.jp/contests/dp/tasks/dp_n) extends the ladder to interval splits and merge costs.
