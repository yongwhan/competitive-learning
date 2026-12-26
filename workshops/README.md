# Workshops

## Dynamic programming from states to structure

Use the [Training Camp México slides](../TCMX_2026___DP___Div_C.pdf) for a two-hour session. For course readings and additional practice, use the dynamic programming topic in the [ICPC University curriculum](https://u.icpc.global/curriculum/) and its [mapped starter set](https://u.icpc.global/problems/starter-set/).

**Before class.** Students should be comfortable with recursion, arrays, and asymptotic analysis. By the end, they should be able to define a state, derive dependencies, and justify an evaluation order and time bound.

| Time | Activity |
| --- | --- |
| 0–20 min | Write recursive and bottom-up versions of a sequence recurrence. Compare the state counts. |
| 20–50 min | For each subtree, describe what information crosses the edge to its parent. Test the base case on a leaf. |
| 50–80 min | Define an interval state and draw the dependency order for intervals of length 1 through 4. |
| 80–105 min | Solve one task from the [dynamic programming practice set](../problem-sets/#dynamic-programming). |
| 105–120 min | Explain the recurrence, base cases, evaluation order, and complexity to a partner. Review the solution after the explanation. |

### Review rubric

| Check | Full credit |
| --- | --- |
| State | Names what is stored and explains how it is sufficient for the next transition |
| Recurrence | Includes legal cases and a base case |
| Evaluation | Orders dependencies correctly and derives time and space bounds |
| Validation | Checks a small hand-worked case and an edge case against the implementation |
