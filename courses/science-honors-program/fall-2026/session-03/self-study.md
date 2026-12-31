# Self-study · Complete search

Allow about 50 minutes. Use the [session notes](README.md) for base conversion, column permutations, and the three runnable examples.

## Objectives

By the end of the session, you should be able to:

- Define a complete candidate range and a test for each candidate.
- Convert n and n² to a chosen base and check a palindrome using the resulting digit string.
- Explain why eight-queen candidates can be represented by column permutations and test diagonal and reserved-square constraints.
- Compare multiple sums for every eligible x on a small input and justify the cost of enumeration.

## Starter · 8 minutes

1. Convert the decimal values 2, 3, 4, and 9 to base two. Decide whether the square of 2 and the square of 3 are palindromes in that base.
2. A partial list of queen columns is `0, 2, 1`, indexed by row starting at 0. Name any attacking pair and show the row and column differences.

[Starter answers](answers.md#starter)

## Worked example · Maximum Multiple Sum

For n = 8, candidates are the integers x from 2 to 8. For each candidate, add its positive multiples up to and including 8.

| x | Included multiples | Sum |
| ---: | --- | ---: |
| 2 | 2, 4, 6, 8 | 20 |
| 3 | 3, 6 | 9 |
| 4 | 4, 8 | 12 |
| 5 through 8 | x alone | x |

The winner is `2`. Every allowed x occurs in the table. Candidate x visits ⌊n/x⌋ multiples, so the direct nested loops take O(n log n) time with O(1) auxiliary space. From this session directory, compile and run the [example](examples/maximum_multiple_sum.cpp) to compare predictions:

```sh
c++ -std=c++17 -Wall -Wextra examples/maximum_multiple_sum.cpp -o maximum_multiple_sum
```

Enter count `1` followed by n = `8`. The program prints the maximizing divisor, `2`.

## Independent tasks · 25 minutes

1. For base two and n from 1 through 8, list the qualifying pairs in binary. Compare with the first results of the [Palindromic Squares example](examples/palindromic_squares.cpp). It accepts the base alone and searches all the way through 300.
2. Describe why column permutations cover all legal queen placements, and give the maximum number of pairwise diagonal checks for a candidate. Start with the [queens example](examples/chessboard_and_queens.cpp) on an empty board, then reserve only the upper-left square. The latter input is:

   ```text
   *.......
   ........
   ........
   ........
   ........
   ........
   ........
   ........
   ```

   Predict whether the count will rise or fall. Run the program and explain the difference.
3. Work out the scores for n = 3 and verify your prediction for the smallest allowed n, 2. To run both cases together, enter count `2` and then the lines `3` and `2`.

## Check your work

Use the [answer key](answers.md#independent-tasks). Give yourself full credit if you can justify candidate coverage, show the exact check for a palindrome or diagonal conflict, and get the exact outputs for the base-two prefix, both board cases, and both small multiple-sum cases.

For follow-up practice, solve [Two boxes](../../../../problem-sets/local/#session-3--two-boxes) using one bit per input position. Before you run the checker, explain why each subset has exactly one mask, why mask zero matters when the target is zero, and which integer type can hold the largest subset sum. Use the [signed-out complete-search warm-up](../../../../problem-sets/#signed-out-session-3-warm-up), then try the [Session 3 judge ladder](../../../../problem-sets/#session-3-complete-search).

Continue with the [recursion and memoization bridge](../dp-bridge.md) before the camp DP workshop.
