# Competitive Programming · SHP Session 3

Science Honors Program · Complete search

Christian Yongwhan Lim · October 17, 2026

<!-- slide -->

# Overview

Complete search.

<!-- slide -->

# Complete search

Enumerate the candidate answers and test each one.

<!-- slide -->

# Brute-force search

Complete search is also called brute force. Before writing code, estimate how many candidates there are and the work required to check one.

<!-- slide -->

# Palindromic Squares

USACO exercise credited to Rob Kolstad.

Given a base B from 2 through 20, consider integers N from 1 through 300. Report N when the digits of N² in base B read the same backward and forward.

For digit values above 9, use A for 10, B for 11, and so on.

<!-- slide -->

# Palindromic Squares · Input and output

The input is B in base ten. For each matching number, print N and N², both in base B, on one line. Consider the candidates in increasing order.

<!-- slide -->

# Palindromic Squares · Sample

For this course example, use base `7`. The first matching lines are below.

```
1 1
2 4
4 22
11 121
```

Continue through N = 300.

<!-- slide -->

# Discussion · Palindromic Squares

How can you convert an integer to another base, and how will you check that the result is a palindrome?

<!-- slide -->

# Palindromic squares: base conversion

<!-- snippet {"example": "palindromic_squares.cpp", "start": "#include", "stop": "int main"} -->

<!-- slide -->

# Palindromic squares: search

<!-- snippet {"example": "palindromic_squares.cpp", "start": "int main"} -->

For each candidate, compare the square's digit string to its reverse.

<!-- slide -->

# Chessboard and Queens · Problem

Place eight queens on an eight-by-eight board. No two queens may share a row, column, or diagonal. A queen must occupy a free cell.

The input consists of eight rows with eight characters each. A period denotes a free cell and an asterisk denotes a reserved cell. Output the number of legal placements.

[CSES 1624: complete statement](https://cses.fi/problemset/task/1624)

<!-- slide -->

# Chessboard and Queens · Sample

This course example reserves four squares. Using one-based indices, reserve columns 2 and 6 in row 2, column 5 in row 4, and column 3 in row 8.

```
........
.*...*..
........
....*...
........
........
........
..*.....
```

Expected output: `47`.

[CSES 1624: judge sample](https://cses.fi/problemset/task/1624)

<!-- slide -->

# Discussion · Chessboard and Queens

How can you enumerate placements with one queen in each row and column? Which remaining checks are necessary?

<!-- slide -->

# Complete search for queens

Represent a board placement as a permutation of the columns. Each row takes a different column, and you only need to check reservations and diagonal conflicts for that permutation.

<!-- slide -->

# Queens: represent a candidate

Place exactly one queen per row. Use a permutation of 0 through 7 as the column numbers so no two queens share a column.

<!-- snippet {"example": "chessboard_and_queens.cpp", "start": "#include", "stop": "bool can_place"} -->

<!-- slide -->

# Queens: check a candidate

<!-- snippet {"example": "chessboard_and_queens.cpp", "start": "bool can_place", "stop": "int main"} -->

Equal absolute row and column differences identify a shared diagonal.

<!-- slide -->

# Queens: run the search

<!-- snippet {"example": "chessboard_and_queens.cpp", "start": "int main()"} -->

There are 8! permutations, each with at most 28 pairwise diagonal checks.

<!-- slide -->

# Queens: test the search

A board with no reserved squares has 92 arrangements. A board with a fully reserved row has none.

Run the program on the course board from slide 12. It has 47 arrangements. Adding a reservation can only remove arrangements.

[CSES 1624: judge statement and sample](https://cses.fi/problemset/task/1624)

<!-- slide -->

# Maximum Multiple Sum

Choose x between 2 and n. Score x by adding the positive multiples of x that are at most n.

For n = 6, x = 2 scores 2 + 4 + 6 = 12. The candidate x = 3 scores 3 + 6 = 9.

[Codeforces 1985B: original problem](https://codeforces.com/problemset/problem/1985/B)

<!-- slide -->

# Input and output

Read the number of cases t, then read one n between 2 and 100 for each case. Print one maximizing x per line.

```
Input            Output
3                2
2                3
3                2
6
```

<!-- slide -->

# Maximum Multiple Sum: enumerate

Try each x from 2 through n. Add x, 2x, 3x, and so on while the multiple is at most n. Keep the x with the greatest sum.

When n = 3, 2 scores 2 and 3 scores 3, so pick 3.

The work per case is O(n log n) because each x visits floor(n/x) multiples. This is small for n at most 100.

<!-- slide -->

# Maximum Multiple Sum: C++17

<!-- snippet {"example": "maximum_multiple_sum.cpp", "start": "int best_divisor", "stop": "int main"} -->

<!-- slide -->

# Break

Take a short break.

<!-- slide -->

# Group exercise

- You may discuss the problems with your neighbors.
- Submit your own solutions.
- Work for 75 minutes, then present your reasoning and implementation.

<!-- slide -->

# Thank you
