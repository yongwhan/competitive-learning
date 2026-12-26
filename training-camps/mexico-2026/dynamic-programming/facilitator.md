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
