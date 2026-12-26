# Dynamic programming from states to structure

This two-hour workshop uses the [Training Camp México slides](../../../TCMX_2026___DP___Div_C.pdf) and a [text companion](notes.md). Students should be comfortable with recursion, arrays, and asymptotic analysis. By the end, they should be able to define a state, derive dependencies, and justify an evaluation order and time bound.

Studying independently? Use the [two-hour self-study guide](self-study.md) and [answer key](answers.md).

[Facilitator notes and offline plan](facilitator.md) · [Learner handout](handout.md) · [Editable slide deck](deck.md) · [Archived slide-source manifest](slides.json) · [Training Camp México 2026](../)

| Time | Slides and activity | Core task | Stretch task |
| --- | --- | --- | --- |
| 0–20 min | [Slides 2–12](../../../TCMX_2026___DP___Div_C.pdf#page=2). Trace the recurrence for F(5), then compare memoization and bottom-up evaluation. | Compute F(10) in a loop with two live values. | [CSES 1722 · Fibonacci Numbers](https://cses.fi/problemset/task/1722) |
| 20–50 min | [Slides 13–23](../../../TCMX_2026___DP___Div_C.pdf#page=13). Trace two child heights, then run the [iterative diameter example](notes.md#run-the-iterative-tree-diameter-example). | [CSES 1131 · Tree Diameter](https://cses.fi/problemset/task/1131) | [CSES 1130 · Tree Matching](https://cses.fi/problemset/task/1130) |
| 50–80 min | [Slides 24–32](../../../TCMX_2026___DP___Div_C.pdf#page=24). Draw dependencies for intervals of lengths 1 through 4. | Count the palindromic substrings of `ababa` by hand, then [run the example](notes.md#run-the-palindrome-examples). | [CSES 1097 · Removal Game](https://cses.fi/problemset/task/1097) |
| 80–105 min | [Slides 32–33](../../../TCMX_2026___DP___Div_C.pdf#page=32). Write and test an interval-split recurrence. | [UVa 10003 · Cutting Sticks](https://onlinejudge.org/external/100/10003.pdf) | [AtCoder DP N · Slimes](https://atcoder.jp/contests/dp/tasks/dp_n) |
| 105–120 min | [Slide 34](../../../TCMX_2026___DP___Div_C.pdf#page=34). Explain your approach to a partner and review the recurrence. | Use the rubric below on one solution and test an edge case. | Compare the state and split cost in Cutting Sticks and Slimes. |

### Review rubric

| Check | Full credit |
| --- | --- |
| State | Names what is stored and explains how it is sufficient for the next transition |
| Recurrence | Includes legal cases and a base case |
| Evaluation | Orders dependencies correctly and derives time and space bounds |
| Validation | Checks a small hand-worked case and an edge case against the implementation |

For follow-up, use the [dynamic programming problem set](../../../problem-sets/#dynamic-programming) and the [ICPC University curriculum](https://u.icpc.global/curriculum/).
