# Self-study · Dynamic programming from states to structure

Allow about two hours. You should be comfortable with arrays, recursion, and time complexity. Use the [text companion](notes.md) when a state or recurrence is unfamiliar. You can do the traces on paper and run the tree example locally.

If you are coming from the SHP lessons, check your readiness with the [recursion and memoization bridge](../../../courses/science-honors-program/fall-2026/dp-bridge.md).

Use the [offline checker fixtures](../../../problem-sets/local/#dynamic-programming--four-workshop-blocks) to test your code for any of the four blocks without an account.

## Objectives

By the end, you should be able to:

- Compute F(10) with two live values and explain why the rolling state uses O(1) auxiliary space.
- Find a tree's diameter in edges by combining two downward paths from distinct children, and explain why reversing a parent-first traversal makes those child results available.
- Fill a palindrome table in increasing interval length and count occurrences by position.
- Compute the minimum cost of a small cutting instance and explain why its interval DP takes O(k³) time for k cuts.

## Starter · 0–10 minutes

Before reading ahead, write one state and one base case for each task:

1. Compute a Fibonacci number with F(0) = 0 and F(1) = 1.
2. Compute the downward height of a vertex in a rooted unweighted tree, measured in edges.
3. Decide whether the substring from position l through position r is a palindrome.

The [starter key](answers.md#starter) shows a state, base case, and evaluation order for each.

## Sequence DP · 10–30 minutes

### Worked example · Rolling Fibonacci

This workshop uses F(0) = 0 and F(1) = 1. In the SHP lesson, the separate Fibonacci example starts at 1, 1.

Start with `(a, b) = (0, 1)`. Advance the pair with `(a, b) = (b, a + b)` using the old values on the right-hand side. After t updates, the pair is `(F(t), F(t+1))`.

| Updates | Pair |
| ---: | --- |
| 0 | `(0, 1)` |
| 1 | `(1, 1)` |
| 2 | `(1, 2)` |
| 3 | `(2, 3)` |
| 4 | `(3, 5)` |
| 5 | `(5, 8)` |

### Try it

Implement or write pseudocode for the update loop. Check the returned value for n = 0, 1, and 10. Then compute F(10) modulo 7 by reducing the new sum at each step. [Sequence key](answers.md#sequence-dp)

## Tree DP · 30–55 minutes

### Worked example · Diameter below the root

This tree is rooted at vertex 1. The first line gives the vertex count, followed by the six undirected edges.

```text
7
1 2
2 3
3 4
2 5
5 6
2 7
```

A parent-first order is `1, 2, 3, 5, 7, 4, 6`. Process it in reverse. A leaf sends height 0 to its parent, so vertices 3 and 5 each have height 1. At vertex 2, the two longest downward legs each have length 2. Together they give the path `4–3–2–5–6`, of length 4. The best single downward leg from root 1 has length 3, so the diameter occurs below the root.

Compile the [iterative example](examples/tree_diameter.cpp) from this directory with `c++ -std=c++17 -O2 examples/tree_diameter.cpp -o tree_diameter`. Paste the worked input into the executable; it prints `4`. See the [run instructions](notes.md#run-the-iterative-tree-diameter-example) for the input contract and a second sample.

### Try it

Trace and run this tree. Write the two downward legs at the vertex that combines them to form the diameter, then test a tree with one vertex.

```text
6
1 2
2 3
2 4
4 5
5 6
```

[Tree key](answers.md#tree-dp)

## Interval DP · 55–80 minutes

### Worked example · Count palindromic occurrences

For `aba`, let `pal[l][r]` mean that the inclusive substring is a palindrome. Fill entries by increasing length.

| Length | True intervals, using zero-based indices |
| ---: | --- |
| 1 | `[0,0], [1,1], [2,2]` |
| 2 | None; adjacent characters differ |
| 3 | `[0,2]`; the outer characters match and `[1,1]` is true |

The answer is `4`. A length-two interval with equal endpoints is true directly. A longer interval with equal endpoints uses its already-computed interior.

### Try it

Compute the counts for `ababa`, `aaa`, and the empty string. List the true intervals by length for `ababa`. If you implement the table, test all three inputs. [Palindrome key](answers.md#palindrome-counting)

## Interval splits · 80–110 minutes

### Worked example · Cutting a stick

A stick of length 10 needs cuts at positions 4, 5, and 7, measured from its left end. Each cut costs the length of its current segment.

Add the real endpoints to make the boundary list `[0, 4, 5, 7, 10]`. Let `cost[i][j]` be the cheapest way to make all required cuts strictly between boundary indices i and j. Adjacent boundary indices have cost zero. For each interior index k, try:

```text
positions[j] - positions[i] + cost[i][k] + cost[k][j]
```

Compute shorter boundary spans first. For the entire stick, the candidate totals from first cuts at 4, 5, and 7 are 19, 20, and 20. The sequence `4, 7, 5` achieves 19 with segment costs `10 + 6 + 3`.

### Try it

For a stick of length 20 with cuts at positions 3, 8, and 10, compute each possible first-cut total and give one cheapest order. Also check a length-20 stick with zero cuts and with a single cut at 8. [Cutting key and pseudocode](answers.md#cutting-sticks)

Run the [standalone interval-split example](examples/cutting_sticks.cpp) from this workshop directory:

```sh
c++ -std=c++17 -O2 examples/cutting_sticks.cpp -o cutting_sticks
printf '10 3\n4 5 7\n' | ./cutting_sticks
```

It prints `19`. This local exercise takes one case: stick length (1 through 10⁹), cut count (0 through 300), then the strictly increasing interior cut positions. It prints the minimum cost as a 64-bit integer.

## Self-grade · 110–120 minutes

For one of your solutions, award one point for each item:

1. **State and base cases.** State what one entry stores and give the boundary inputs.
2. **Transition.** Account for all legal choices and explain why they cover the solution.
3. **Order and complexity.** Name an order where dependencies are ready and derive time and auxiliary space bounds.
4. **Validation.** Hand-trace one ordinary input and check one edge case against your code or pseudocode.

Aim for 4/4. If a trace disagrees with the key, identify the first incorrect state and recheck its dependencies. For judge follow-up, use the [dynamic programming practice index](../../../problem-sets/#dynamic-programming).
