# Dynamic programming workshop handout

Work in pairs. For each block, write what your state stores, how you compute it, and the order in which you fill it. Cover one ordinary input and one boundary input. Swap driver and reviewer after each block.

## 1. Sequence

Begin with F(0) = 0 and F(1) = 1. Fill the pair of consecutive values from F(0) through F(10). Compare the pair at two consecutive steps. What does the pair contain at step zero? Explain why the update must use both old values.

## 2. Tree

Root this tree at 1. Underline the two legs you combine for the best path. Give the length in edges. Repeat for a tree with one vertex.

```text
7
1 2
2 3
3 4
2 5
5 6
2 7
```

## 3. Interval

For `ababa`, fill a table of palindromic intervals, in increasing interval length. Count occurrences by position. Test a blank string and explain how your recurrence handles a two-letter interval.

## 4. Split

A stick of length 10 has cuts at 4, 5, and 7. Each cut costs the length of the current piece. Tabulate the best cost for each interval between required positions. Show one minimum-cost order. For a length-20 stick, compare zero cuts with just one cut at 8.

## Exit check

Choose one block. Turn in four short answers.

1. What does a state store?
2. What are the base case and transition?
3. What evaluation order is valid, and what does it cost?
4. What is one ordinary test and one edge test? What result do you expect from each?
