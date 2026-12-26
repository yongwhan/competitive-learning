# Dynamic Programming: From States to Structure

A two-hour workshop on Fibonacci, tree DP, and interval DP.

Christian Yongwhan Lim · Division C, Training Camp México · August 7, 2026

<!-- slide -->

# One idea, three state shapes

- Sequence: dp[i] describes a prefix or position.
- Tree: dp[v][b] describes a rooted subtree and a choice at v.
- Interval: dp[l][r] describes a contiguous range.

Ask what the subproblem needs to remember before writing the recurrence.

<!-- slide -->

# The DP contract

1. **State.** What does one entry mean?
2. **Transition.** Which smaller states determine it?
3. **Base cases.** Which entries have a direct answer?
4. **Order.** When are the dependencies ready?

<!-- slide -->

# Challenge · One enormous Fibonacci query

Given 0 ≤ n ≤ 10¹⁸, compute F(n) modulo 1,000,000,007.

F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2) for n ≥ 2.

A linear scan takes too long. Can you repeatedly double the number of steps covered by the transition?

<!-- slide -->

# Exponentiate the Fibonacci transition

Let M be the 2 by 2 matrix with rows (1, 1) and (1, 0). Applying M to the column (F(k+1), F(k)) advances the pair by one.

Apply M^n to (1, 0) to get (F(n+1), F(n)). When n = 0, M^0 is the identity and the second entry is 0.

For n = 13 = 1101 in binary, multiply M^8, M^4, and M. Square the base and read one bit per iteration.

Modulo 1,000,000,007, this takes O(log n) time for n &gt;= 2 and O(1) matrices.

<!-- slide -->

# Fibonacci: the essential C++

```cpp
constexpr long long MOD = 1'000'000'007;
struct Mat { long long a, b, c, d; };
Mat mul(Mat x, Mat y) {
    return {(x.a*y.a + x.b*y.c) % MOD,
            (x.a*y.b + x.b*y.d) % MOD,
            (x.c*y.a + x.d*y.c) % MOD,
            (x.c*y.b + x.d*y.d) % MOD};
}
long long fib(long long n) {
    Mat r{1, 0, 0, 1}, x{1, 1, 1, 0};
    for (; n > 0; n >>= 1) {
        if (n & 1) r = mul(r, x);
        x = mul(x, x);
    }
    return r.b;
}
```

<!-- slide -->

# A Fibonacci recurrence tree

![F(5) branches to F(4) and F(3). The F(4) branch needs F(3) and F(2); the other F(3) needs F(2) and F(1). F(3) and F(2) each appear more than once.](figures/fibonacci-recursion.svg)

Repeated labels identify repeated subproblems.

<!-- slide -->

# Memoization turns a tree into a DAG

![The memoized graph has one node per index. Directed edges go from F(5) to F(4) and F(3), F(4) to F(3) and F(2), F(3) to F(2) and F(1), and F(2) to F(1) and F(0).](figures/fibonacci-dag.svg)

Top-down: compute a state on its first visit and reuse the cached answer.

<!-- slide -->

# Tabulation makes the order explicit

```
Index i:  0  1  2  3  4  5  6
F(i):     0  1  1  2  3  5  8
```

After setting the base entries 0 and 1, scan from left to right. When i ≥ 2, both F(i − 1) and F(i − 2) are ready.

<!-- slide -->

# Store only the live frontier

![In the strip F(0) through F(6), F(3) and F(4) are highlighted as the current pair. Arrows from that pair point toward F(5), the next entry.](figures/fibonacci-frontier.svg)

Advance the pair (a, b) to (b, (a + b) mod M). Keep two values for O(1) auxiliary space and O(n) time.

<!-- slide -->

# Why matrix exponentiation is logarithmic

For positive n, the binary representation has floor(log2(n)) + 1 bits. Each loop iteration consumes one bit, so there are that many iterations.

When n = 0, the loop runs zero times and the accumulator stays the identity.

Linear Fibonacci advances the index by one. Binary exponentiation squares the transition matrix to get powers 1, 2, 4, 8, and so on.

<!-- slide -->

# Choose a Fibonacci method

- **All values through n:** tabulation.
- **One moderate index n:** keep a rolling pair.
- **One huge index n:** matrix exponentiation or fast doubling.

<!-- slide -->

# The tree gives the subproblem boundary

![Root r has children a and b. Node a has children c and d; b has children e and f. The subtree containing a, c, and d is highlighted.](figures/tree-boundary.svg)

After fixing the parent edge, each child subtree can be evaluated independently.

<!-- slide -->

# Build a parent-first order

Record parents from vertex 0. Process the resulting order backward for tree DP.

<!-- snippet {"example": "tree_diameter.cpp", "start": "std::vector<int> parent_first_order", "stop": "int tree_diameter"} -->

<!-- slide -->

# Challenge · Tree diameter

For an unweighted tree with at most 200,000 vertices, find the greatest number of edges on a simple path.

![A tree with root r, children a and b, leaves c and e below a and b, and a two-edge branch d to f below r. Highlighted path c–a–r–d–f is four edges long; the opposite leaf e also lies four edges from f.](figures/tree-diameter.svg)

What summary must each child return to its parent?

<!-- slide -->

# Tree diameter: combine two legs

height[v] is the largest distance from v down to a leaf in its rooted subtree. A leaf starts at zero.

Each child u offers a leg of length 1 + height[u]. Scan the children and pair the new leg with the longest one seen so far, or with zero when there is no prior leg.

Every path has a unique highest vertex. The two sides of a path through that vertex come from distinct child branches, or one endpoint is the vertex itself.

Take the maximum sum across all vertices. Time O(n). Extra space O(n) for parents, order, and heights.

<!-- slide -->

# Tree diameter: iterative C++17

<!-- snippet {"example": "tree_diameter.cpp", "start": "int tree_diameter", "stop": "int main"} -->

<!-- slide -->

# Challenge · Connected sets containing the root

Count nonempty connected vertex sets containing a fixed root r, modulo M.

![Example rooted tree: r has children a and b, a has leaves c and d, and b has a leaf e. The connected set containing r, a, and c is highlighted.](figures/rooted-connected-set.svg)

A selected child branch must contain the child and be connected to it.

<!-- slide -->

# Multiply the independent branch choices

For each child u, choose either to skip its entire branch, contributing one option, or to take a connected set containing u, contributing dp[u] options.

dp[v] is the product of (1 + dp[u]) over the children, reduced modulo M.

A leaf starts with the empty product, which is 1 before reduction. Each edge participates in one multiplication, so the time is O(n).

<!-- slide -->

# Rooted subtrees: evaluate in reverse order

A leaf contributes one connected set containing itself. At each internal node, choose independently for each child: omit its branch, or include a connected set containing that child.

```pseudocode
for v in reverse(parent_first_order):
    ways[v] = 1 % M
    for u in children(v):
        ways[v] = ways[v] * ((1 + ways[u]) % M) % M
answer = ways[root]
```

M must be positive. With M &lt;= 1,000,000,007, signed 64-bit arithmetic fits the reduced product. Use a wider or overflow-safe multiply for larger moduli.

<!-- slide -->

# Challenge · Maximum independent set

Choose the largest set of vertices in a tree with no edge joining two chosen vertices.

![Example: r has children a and b, a has leaves c and d, and b has a leaf e. The chosen vertices are r, c, d, and e; neither child a nor child b is chosen.](figures/tree-independent-set.svg)

Choosing the parent changes which child choices are legal, so use two states.

<!-- slide -->

# Independent set · Take or skip

![The left panel takes v and skips both children. The right panel skips v and illustrates one child taken and one skipped; each child can choose independently.](figures/independent-set-states.svg)

- Take v: add one plus the sum of the children's skip states.
- Skip v: sum each child's better state.
- At the root, return the better of the two states.

<!-- slide -->

# Independent set: evaluate in reverse order

If v is taken, skip every child. If v is skipped, choose each child's larger state. A leaf has skip = 0 and take = 1.

```pseudocode
for v in reverse(parent_first_order):
    skip[v] = 0
    take[v] = 1
    for u in children(v):
        skip[v] += max(skip[u], take[u])
        take[v] += skip[u]
answer = max(skip[root], take[root])
```

Each edge is processed once in the combine step. Time and auxiliary space are both O(n).

<!-- slide -->

# Intervals · Solve by increasing length

![A triangular table contains all intervals [l, r] with l not exceeding r. The diagonal contains the length-one intervals; moving one diagonal right increases the interval length by one.](figures/interval-order.svg)

The state dp[l][r] describes the inclusive substring. Evaluate shorter intervals before longer ones.

<!-- slide -->

# Challenge · Insertions for a palindrome

Insert the fewest characters anywhere in a string of length at most 2,000 so it becomes a palindrome.

For `mbadm`, the outer `m` characters already match. One result using two insertions is `mbdadbm`.

<!-- slide -->

# Minimum insertions: include the empty base case

dp[l][r] is the minimum insertions for the inclusive substring from l to r. An empty or single-character substring needs zero insertions.

If s[l] == s[r], match the endpoints and use dp[l+1][r-1]. A matching pair of length two uses the empty base case.

Otherwise, insert a copy of one endpoint at the opposite end. Use 1 + min(dp[l+1][r], dp[l][r-1]).

Fill by increasing length. Time and memory are both O(n^2).

<!-- slide -->

# Minimum insertions · Tabulation

<!-- snippet {"example": "minimum_palindrome_insertions.cpp", "start": "std::size_t minimum_palindrome_insertions", "stop": "int main"} -->

Keep single characters at cost zero. For matching endpoints, look inside them. Otherwise, add one to the smaller cost of dropping either endpoint.

<!-- slide -->

# Challenge · Count palindromic substrings

Count palindromes by occurrence. In `ababa`, the text `aba` occurs at positions 0–2 and 2–4, and the two occurrences both count.

![In the string a b a b a, an upper bracket marks indices 0 through 2 and a lower bracket marks indices 2 through 4. Each bracket marks a different occurrence of aba.](figures/palindromic-occurrences.svg)

<!-- slide -->

# Palindrome table for ababa

pal[l][r] is true when the endpoints match and the length is at most two or the inside interval is palindromic.

A dash marks an unused cell where the end index precedes the start.

<!-- row headers -->

| Start index | End 0 (a) | End 1 (b) | End 2 (a) | End 3 (b) | End 4 (a) |
| --- | --- | --- | --- | --- | --- |
| Start 0 (a) | Yes | No | Yes | No | Yes |
| Start 1 (b) | — | Yes | No | Yes | No |
| Start 2 (a) | — | — | Yes | No | Yes |
| Start 3 (b) | — | — | — | Yes | No |
| Start 4 (a) | — | — | — | — | Yes |

Fill by increasing interval length. The table has nine true entries: five of length 1, three of length 3, and one of length 5.

<!-- slide -->

# Count each true interval

An interval is palindromic if its endpoints match and its length is at most two or its interior is also palindromic.

Add one for every true interval. Equal text at different positions still counts separately. Time and memory are each O(n²).

<!-- slide -->

# Palindromic substrings · C++

Count matching pairs and single letters directly. For longer intervals, also check the stored result for the interior.

<!-- snippet {"example": "palindromic_substrings.cpp", "start": "long long count_palindromic_substrings", "stop": "int main"} -->

<!-- slide -->

# Interval DP checklist

1. Define the state [l, r] and its empty or one-element base cases.
2. Remove endpoints or choose a split as the recurrence requires.
3. Fill by increasing length.
4. There are O(n²) intervals. Scanning every possible split in each interval costs O(n³).

<!-- slide -->

# Practice ladder

1. Fibonacci Numbers · CSES 1722
2. Tree Diameter · CSES 1131
3. Tree Matching · CSES 1130
4. Removal Game · CSES 1097
5. Merge cost with interval splits

Write the four parts of the DP contract before coding each problem.

<!-- slide -->

# Five habits to keep

1. Draw a state node.
2. Draw its dependencies.
3. Prove a valid order.
4. Count states and transitions.
5. Test small cases and invariants.

Dynamic programming is graph evaluation with a carefully chosen state.
