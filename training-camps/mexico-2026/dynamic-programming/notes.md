# Dynamic programming from states to structure · Text companion

The [workshop plan](README.md) pairs each block with a practice task. Use the [slide deck](../../../TCMX_2026___DP___Div_C.pdf) for the diagrams.

For every problem, define the state and its boundaries, name the transitions, choose an order that puts dependencies first, and count states and work per transition.

## Sequence DP and large queries · Slides 4–12

With F(0) = 0 and F(1) = 1, F(n) = F(n−1) + F(n−2). The recursion tree contains repeated labels. Memoization collapses identical labels to one node, yielding O(n) time and space. Tabulation evaluates states in increasing n. If the only answer needed is F(n), keep two consecutive values and use O(1) auxiliary space.

For n up to 10¹⁸ modulo 1,000,000,007, a linear scan is impractical. Multiplying the vector (F(k+1), F(k)) by the matrix with rows (1, 1) and (1, 0) advances the sequence one step. Raise that matrix to the n-th power by repeated squaring to transform (1, 0) to (F(n+1), F(n)). For n = 0 the identity matrix gives F(0) = 0. For positive n the iteration count is the number of bits in n. Reduce every product entry modulo 1,000,000,007. The sum of two products of reduced entries fits in signed 64-bit arithmetic.

The [C++17 example](examples/matrix_fibonacci.cpp) reads one n and prints F(n) modulo 1,000,000,007. Its matrix and loop are the code shown in the slide.

## Tree DP · Slides 13–23

Root the tree. The drawing shows disjoint child branches once the parent edge is removed. Work in postorder so every child's state is complete before combining it at its parent.

- **Diameter.** A leaf's downward height is zero. At v, keep the largest two values of 1 + height[child], using zero for missing branches. The best path whose highest point is v has length equal to their sum. The answer is the maximum over vertices.
- **Connected sets containing the root.** For every child u, either take nothing or take a connected set containing u. Thus dp[v] is the product of (1 + dp[u]) over children, with empty product 1. Reduce modulo a positive M. Initialize a leaf to 1 mod M, which is 0 when M is 1. The answer is dp[root]. Products of reduced terms fit in signed 64-bit arithmetic when M ≤ 1,000,000,007.
- **Maximum independent set.** If taking v, every child must be skipped. If skipping v, choose the better state for every child. For a leaf, take = 1 and skip = 0. Take the greater root state. Tree matching in the practice ladder is a related problem with states involving edges.

Each recurrence takes O(n) time. A parent-first traversal records each node before its children. Reading that order backward guarantees that each child state is ready before its parent needs it, even on a 200,000-vertex chain.

### Run the iterative tree diameter example

The [standalone C++17 program](examples/tree_diameter.cpp) uses the [CSES Tree Diameter input format](https://cses.fi/problemset/task/1131). Read n and n−1 undirected edges, with vertices numbered from 1 to n. The output is the diameter measured in edges.

From this activity directory:

```sh
c++ -std=c++17 -O2 -Wall -Wextra examples/tree_diameter.cpp -o tree_diameter
printf '8\n1 2\n2 3\n3 4\n4 5\n2 6\n6 7\n6 8\n' | ./tree_diameter
```

The example prints `5`. A longest path is `5–4–3–2–6–7`. It never visits vertex `1`, so the height from the chosen root is insufficient. A single vertex prints `0`. The example check also generates the chain `1–2–…–200000` and requires `199999`. The program uses O(n) time and O(n) auxiliary space for the parent, order, and height arrays. When combining children, compare the new leg with the best earlier leg before updating the best, so both legs come from different branches.

## Interval DP · Slides 24–32

An interval state stores the answer about the contiguous range [l, r]. Shorter intervals appear earlier in the dependency order.

- **Minimum insertions for a palindrome.** Empty and single-character intervals cost zero. Equal endpoints reduce to [l+1, r−1]; different endpoints cost one plus the smaller answer from dropping either endpoint. For `mbadm`, the two outer `m` characters match, and the contained `bad` needs two insertions.
- **Counting palindromic substrings.** An interval is palindromic if the endpoints agree and its length is at most two or its interior is palindromic. Count every true interval, including every single character. In `ababa` the count is 9: five single letters, three length-three intervals, and the whole string.
- **Interval splits.** For Cutting Sticks, treat existing cut positions as interval boundaries. A first interior cut k costs the full interval length and leaves two independent intervals. Each pair of boundaries is a state. Test a stick with zero cuts and one with a single cut.

The first two table algorithms take O(n²) time and space. The splitting recurrence for k cuts takes O(k³) time and O(k²) space.

### Run the palindrome examples

Build the standalone [minimum insertions](examples/minimum_palindrome_insertions.cpp) and [substring count](examples/palindromic_substrings.cpp) programs from this activity directory:

```sh
c++ -std=c++17 -O2 -Wall -Wextra examples/minimum_palindrome_insertions.cpp -o minimum_palindrome_insertions
c++ -std=c++17 -O2 -Wall -Wextra examples/palindromic_substrings.cpp -o palindromic_substrings
printf 'mbadm\n' | ./minimum_palindrome_insertions
printf 'ababa\n' | ./palindromic_substrings
```

The programs print `2` and `9`, respectively. Each reads one line, including any spaces, and a blank line prints `0`. The examples use quadratic tables, so start with short strings.

## Practice ladder · Slides 33–34

Work through [Fibonacci Numbers](https://cses.fi/problemset/task/1722), [Tree Diameter](https://cses.fi/problemset/task/1131), [Tree Matching](https://cses.fi/problemset/task/1130), and [Removal Game](https://cses.fi/problemset/task/1097). [Slimes](https://atcoder.jp/contests/dp/tasks/dp_n) extends the ladder to interval splits and merge costs.
