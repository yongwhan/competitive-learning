# Session 3 · Complete search

Use this text companion with [the slides](../../../../Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%203.pdf). List the candidates, justify that the list covers every possible answer, and budget the cost of checking each one.

Studying independently? Use the [50-minute self-study guide](self-study.md) and [answer key](answers.md).

[Editable slide deck](deck.md) · [Archived slide-source manifest](slides.json) · [Fall 2026 sessions](../)

## Palindromic Squares · Slides 5–10

For each n from 1 to 300, convert n² to base B and compare its digits with their reverse. Generate a base-B representation by repeatedly dividing by B and collecting the remainders from least to most significant, then reverse the digits. Print both n and its square in base B for each match.

For B = 10, the first matches are `1 1`, `2 4`, `3 9`, and `11 121`. Base 20 requires digit symbols through `J`. The [standalone example](examples/palindromic_squares.cpp) takes the base on standard input. Original exercise credited to USACO and Rob Kolstad, as in the slides.

## Chessboard and Queens · Slides 11–18

Each legal arrangement uses every row and column once. Generate permutations of the eight columns, with the i-th column specifying the queen in row i. Reject a permutation if any queen is on a reserved square or if a pair of queens has the same absolute row and column difference.

There are 8! candidates and at most 28 pairwise checks per candidate. Test the [standalone example](examples/chessboard_and_queens.cpp) on eight rows of `........` for 92 arrangements and on a board with a fully reserved row for zero. The [course board on slide 12](../../../../Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%203.pdf#page=12) has 47 arrangements. The [CSES statement](https://cses.fi/problemset/task/1624) has a different sample.

## Maximum Multiple Sum · Slides 19–22

For each candidate x from 2 through n, add x, 2x, 3x, and so on through the greatest multiple at most n. Compare these sums. For n = 3, x = 2 yields 2 and x = 3 yields 3. For n = 6, x = 2 gives 12 and x = 3 gives 9, so choose 2. With n ≤ 100, direct enumeration is enough. The total work per case is O(n log n) from summing floor(n/x) over the candidates.

[Codeforces 1985B](https://codeforces.com/problemset/problem/1985/B) · [Standalone C++17 example](examples/maximum_multiple_sum.cpp)

[Practice for Session 3](../../../../problem-sets/#session-3-complete-search)
