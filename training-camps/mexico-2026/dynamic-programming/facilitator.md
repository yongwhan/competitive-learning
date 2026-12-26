# Facilitate the dynamic programming workshop

Keep the [two-hour agenda](README.md), [self-study examples](self-study.md), and [answer key](answers.md) available. In pairs, ask one person to name the state and transition and the other to check the order and edge cases. Switch roles at every block.

## Teaching notes by block

| Block | What to hear or see | Common wrong turn | Prompt |
| --- | --- | --- | --- |
| Sequence | F(0) = 0, F(1) = 1, F(10) = 55. The pair contains two consecutive values. | Updating the first value before computing the second with it. | Write both assignments in terms of the old pair. |
| Tree | Two child legs meet at a vertex. The seven-node worked tree has diameter 4 below the root. | Counting vertices or reusing the same child for both legs. | Mark the two distinct first edges leaving the joining vertex. |
| Intervals | `ababa` has 9 palindromic occurrences. A one-character interval is true. | Counting distinct strings or filling an outer interval before its interior. | Write the valid intervals by position and length. |
| Splits | Cutting the length-10 stick at 4, 7, 5 costs 19. The zero-cut interval costs 0. | Charging the original stick length for every cut. | Label the actual segment immediately before each cut. |

## Adjust to the room

- **Behind by 15 minutes?** Skip the matrix exponentiation stretch problem, then use the prepared tree input and ask for only the two longest legs. Keep the palindrome base cases and one split worked example.
- **Ahead?** Ask why Tree Matching needs an edge-related state, or compare Cutting Sticks and Slimes. Have learners identify each problem's split cost.
- **No compiler available?** Use the trace tables and have a partner check one ordinary input and one boundary input. Use the executable examples during review.

## Exit check

Give learners a choice of any worked task. In five minutes, ask them to write the state, transition, evaluation order, and one expected test result. Grade each item using the [workshop rubric](README.md#review-rubric). Use a missing or incorrect item to choose the first topic for the next practice meeting.

## Run the workshop offline

Before class, download and extract the archive. Send or print the [learner handout](handout.md). Keep the [answer key](answers.md) for the debrief. Open the [cached workshop PDF](../../../TCMX_2026___DP___Div_C.pdf) before disconnecting. If a PDF viewer opens at page 1 when you follow a page link, use its page number field.

Run the existing [two-hour schedule](README.md) with the following offline substitutions. The handout asks the same questions in both modes.

| Time | Start at slide | Compiler route | Paper route |
| --- | ---: | --- | --- |
| 0–20 min | 2 | Trace the rolling pair through F(10), then use `dp-sequence` to compare a submitted matrix solution. | Give pairs 10 minutes to trace F(10) and the zero case, then compare with the sequence key. |
| 20–50 min | 13 | Trace the seven-node input, then run `dp-tree` on it and the one-node case. | Have pairs draw the branches and mark the two child legs. Ask them to explain why the path uses distinct branches. |
| 50–80 min | 24 | Build a palindrome counter or trace the reference, then run `dp-palindromes`. | Draw the interval table and compare `ababa` with the blank case. |
| 80–105 min | 32 | Compute the first-cut alternatives and run `dp-stick`. | Mark the piece charged before each cut. Include zero and one cut in the debrief. |
| 105–120 min | 34 | Trade one ordinary test and one edge case with another pair; use the rubric below. | Exchange written state definitions and hand traces; use the same rubric. |

### Preflight the reference programs

With a C++17 compiler and Python 3 installed, these macOS or Linux commands should run from the archive root. Build the same source files with the [Windows compiler commands](../../../courses/science-honors-program/fall-2026/start-here.md#build-and-run-a-known-example) if using a Visual Studio prompt.

```sh
mkdir -p workshop-bin
dp=training-camps/mexico-2026/dynamic-programming/examples
c++ -std=c++17 "$dp/matrix_fibonacci.cpp" -o workshop-bin/dp-sequence
c++ -std=c++17 "$dp/tree_diameter.cpp" -o workshop-bin/dp-tree
c++ -std=c++17 "$dp/palindromic_substrings.cpp" -o workshop-bin/dp-palindromes
c++ -std=c++17 "$dp/cutting_sticks.cpp" -o workshop-bin/dp-stick
for slug in dp-sequence dp-tree dp-palindromes dp-stick; do
    python3 scripts/check_practice.py "$slug" "./workshop-bin/$slug" || exit
done
```

### Score the handout in either mode

Give one point for each of the four [rubric criteria](README.md#review-rubric). In the paper route, use a logically complete hand trace as the implementation for the validation criterion. For example, a full-credit palindrome response defines the Boolean state for inclusive positions i and j, gives the single-character and empty bases and the matching-endpoints transition, fills by increasing length with O(n²) time and table space, and traces nine occurrences for `ababa` and zero for the blank case. If the response gives no edge test, award three points and ask the learner to add one before moving on.
