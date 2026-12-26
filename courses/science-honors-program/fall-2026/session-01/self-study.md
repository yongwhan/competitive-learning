# Self-study · Complexity, sorting, and C++ setup

Allow about 45 minutes after installing a compiler. Keep the [session notes](README.md) and [answer key](answers.md) handy. Try each checkpoint before opening its answer.

## Objectives

By the end of the session, you should be able to:

- Build a C++17 program and reproduce its expected output on a normal input and a boundary input.
- Trace the first two passes of bubble sort, showing which values are already in their final positions.
- Give a tight time bound for bubble sort on sorted and reverse-sorted inputs, and distinguish the vector's storage from the sort's auxiliary space.
- Trace the rolling Fibonacci recurrence through a specified index and explain how many values must stay live.

## Starter · 10 minutes

1. Follow the [compiler setup and Hello World instructions](README.md#build-a-portable-c17-program--slides-3550). From this session directory, build the [sorting example](examples/bubble_sort.cpp):

   ```sh
   c++ -std=c++17 -Wall -Wextra examples/bubble_sort.cpp -o bubble_sort
   ```

   In a Visual Studio Developer Command Prompt, use `cl /std:c++17 /EHsc /W4 examples\bubble_sort.cpp` and run `bubble_sort.exe`.

2. Before running it, predict what the program prints for each input. The first number is the count, followed by that many integers.

   ```text
   3
   2 1 2
   ```

   Then run a separate case with count `0`. [Starter answers](answers.md#starter)

## Worked example · Trace bubble sort

Sort `4 -1 4 2`. Compare neighbors left to right, swapping exactly when the left value is greater. The two equal fours leave their relative order unchanged.

| Pass | State after the pass | Final suffix |
| --- | --- | --- |
| 1 | `-1 4 2 4` | `4` |
| 2 | `-1 2 4 4` | `4 4` |
| 3 | `-1 2 4 4` | No swaps, so stop |

The pass lengths are three, two, and one comparisons. In a reverse-sorted array of distinct values, swapping continues through all passes and the sum is n(n−1)/2, giving Θ(n²) time. For a sorted array of at least two values, the first pass uses n−1 comparisons and stops, giving Θ(n) time. The sort uses Θ(1) extra space. The vector holding the input takes Θ(n) space.

To see the difference between total work and live state in another example, start with F(0) = F(1) = 1. The live pair advances through `(1, 1)`, `(1, 2)`, `(2, 3)`, and `(3, 5)`. Each update keeps only the last two values.

## Independent tasks · 20 minutes

1. Trace `5 3 3 0 -2` through bubble sort. Record the state and number of swaps after each pass. Run the example with count `5` and compare its final line with yours.
2. Predict the number of comparisons on an already sorted five-element input and on a reverse-sorted five-element input with all distinct values. Explain the extra memory used in both cases.
3. Starting with F(0) = F(1) = 1, extend the rolling pair through F(7). Build the [Fibonacci example](examples/fibonacci.cpp), enter `7`, and explain why the two printed values agree.

## Check your work

You have met the objectives if your executable handles the empty case, your pass trace matches the [key](answers.md#independent-tasks), your bounds account for early exit, and your final Fibonacci pair gives the same result as both implementations. For a follow-up judge problem, use the [Session 1 practice sequence](../../../../problem-sets/#session-1-complexity-and-basic-io).
