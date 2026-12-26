# Contest 4 practice without a judge account

Each exercise reads one case from standard input. To check your solution, compile it and run `python3 scripts/check_practice.py SLUG ./my-solution` from the archive root. Use the [local checker instructions](../../../problem-sets/local/) for compiler commands. The [contest index](README.md) still links the original judge tasks.

| Contest skill | Offline exercise | Checker slug |
| --- | --- | --- |
| A · candidate frequency | [Dial votes](#dial-votes--before-a) | `dial-votes` |
| B · complement pairing | [Pairs on a shelf](#pairs-on-a-shelf--before-b-and-f) | `shelf-pairs` |
| C · prefix and suffix extrema | [New records](#new-records--before-c) | `new-records` |
| D · parity invariants | [Balance two lanes](#balance-two-lanes--before-d) | `balance-lanes` |
| E · interval and one-sided rearrangement | [Pack the center tray](#pack-the-center-tray--before-e) | `center-tray` |
| F · pair-sum interval | [Pair budget](#pair-budget--before-f) | `pair-budget` |
| G · earliest greedy boundaries | [Stamp rounds](#stamp-rounds--before-g) | `stamp-rounds` |
| H · position cost and tie-breaking | [Select the next beacon](#select-the-next-beacon--before-h) | `next-beacon` |
| I · degree counting | [Leaf count](#leaf-count--before-i) | `leaf-count` |
| J · row and column sums | [Audit a ledger](#audit-a-ledger--before-j) | `audit-ledger` |
| K · interleaving DP | [Merge without substitutions](#merge-without-substitutions--before-k) | `merge-words` |
| L · level-wise DP | [Relay levels](#relay-levels--before-l) | `relay-levels` |

## Pairs on a shelf · before B and F

[Checker fixtures](../../../problem-sets/local/shelf-pairs.json).

Read a target and a shelf of integers. Print the maximum number of disjoint pairs with that target sum. The first line gives the count (1 through 200,000) and the target (−2×10⁹ through 2×10⁹). The second gives that many integers between −10⁹ and 10⁹.

| Input, two lines separated by `/` | Expected output |
| --- | ---: |
| `7 10 / 1 9 5 5 5 3 7` | 3 |
| `4 0 / -2 -2 2 2` | 2 |
| `1 6 / 3` | 0 |

<details>
<summary>Hint</summary>

Sort the shelf. If the smallest and largest sum to the target, match them and move inward. If their sum is low, the smallest cannot match any remaining value. If it is high, the largest cannot match any remaining value.

</details>

## Balance two lanes · before D

[Checker fixtures](../../../problem-sets/local/balance-lanes.json).

Read an array of at least two nonnegative integers. A move takes one unit from an entry and gives it to the entry two positions away. Print `YES` if all entries can become equal, otherwise `NO`. The first line gives the length (2 through 200,000). The second gives that many entries of at most 10⁹ each.

| Input, two lines separated by `/` | Expected output |
| --- | --- |
| `5 / 2 5 4 1 3` | YES |
| `4 / 0 1 0 1` | NO |
| `3 / 0 1 1` | NO |

<details>
<summary>Hint</summary>

Moves preserve both parity sums. Within each parity lane you can carry units between any two positions through consecutive allowed moves.

</details>

## Merge without substitutions · before K

[Checker fixtures](../../../problem-sets/local/merge-words.json).

Read three nonempty lowercase words on separate lines. Print `YES` if the third word can be built by taking the next letter from either of the first two words until both are used. Otherwise print `NO`. Each source has at most 500 letters. The target has the combined length.

| Input, three lines separated by `/` | Expected output |
| --- | --- |
| `aba / ba / abbaa` | YES |
| `ab / cd / badc` | NO |
| `a / a / aa` | YES |

<details>
<summary>Hint</summary>

Keep a Boolean answer for each pair of consumed source prefixes. A state can advance only when the next source letter matches the next target letter.

</details>

## Dial votes · before A

Read an integer count n from 1 through 200,000, then n signed dial settings in [−10⁹, 10⁹]. Print the maximum number of dials that agree on one setting.

Sample input

```text
6
4 -1 4 9 -1 4
```

Expected output

```text
3
```

[Checker fixtures](../../../problem-sets/local/dial-votes.json).

<details>
<summary>Hint</summary>

Count each setting and keep the largest count. All dials may agree, and a tie between settings only needs one count.

</details>

## New records · before C

Read n from 1 through 200,000, then n signed heights in [−10⁹, 10⁹]. Print a string of n bits. At position i print 1 if its height is strictly below every earlier height or strictly above every later height, and print 0 otherwise. The first and last positions qualify on the side with no neighbors.

Sample input

```text
6
4 2 2 5 3 1
```

Expected output

```text
110111
```

[Checker fixtures](../../../problem-sets/local/new-records.json).

<details>
<summary>Hint</summary>

Scan once in each direction with a running extremum. Apply the comparison before updating the extremum so ties count only if the opposite side qualifies.

</details>

## Pack the center tray · before E

Read n, l, r and then n item weights in [−10⁹, 10⁹], where 1 ≤ l ≤ r ≤ n ≤ 200,000 and positions are one-based. Choose either the items strictly left of the tray [l, r] or the items strictly right of it. From the chosen side and the tray together, select exactly r − l + 1 items to put in the tray. Print the minimum possible sum.

Sample input

```text
5 2 3
9 7 6 1 4
```

Expected output

```text
5
```

[Checker fixtures](../../../problem-sets/local/center-tray.json).

<details>
<summary>Hint</summary>

Evaluate each side independently by ordering its eligible weights together with the current tray weights. Use a wide integer for the sum.

</details>

## Pair budget · before F

Read n, low, high and then n signed prices in [−10⁹, 10⁹], where 1 ≤ n ≤ 200,000 and −2×10⁹ ≤ low ≤ high ≤ 2×10⁹. Count unordered pairs of distinct positions whose total price is in [low, high]. Equal prices at different positions are distinct choices.

Sample input

```text
5 4 6
1 2 3 4 5
```

Expected output

```text
5
```

[Checker fixtures](../../../problem-sets/local/pair-budget.json).

<details>
<summary>Hint</summary>

Sort the prices. For each position, locate both ends of the acceptable range among later positions. Use a wide integer for the total number of pairs.

</details>

## Stamp rounds · before G

Read n, k, then n stamp numbers in [1, k], with 1 ≤ n ≤ 200,000 and 1 ≤ k ≤ 200,000. Count the maximum number of disjoint contiguous rounds in which every stamp number appears at least once. Unused stamps are allowed.

Sample input

```text
8 3
1 1 2 3 2 1 3 1
```

Expected output

```text
2
```

[Checker fixtures](../../../problem-sets/local/stamp-rounds.json).

<details>
<summary>Hint</summary>

End the current round at the first point where all k marks have appeared. Ending later consumes extra stamps without helping any previous round.

</details>

## Select the next beacon · before H

Read n, then n beacon strengths in [0, 9], with 1 ≤ n ≤ 200,000. For each zero-based position i, choose a beacon at j ≥ i with maximum score strength[j] − (j − i). Print the zero-based indices chosen for every i on one line. Break ties in favor of smaller j. Choices are independent and the input stays fixed.

Sample input

```text
5
1 4 1 6 3
```

Expected output

```text
1 1 3 3 4
```

[Checker fixtures](../../../problem-sets/local/next-beacon.json).

<details>
<summary>Hint</summary>

The beacon at i always has a nonnegative score. Positions more than nine steps away cannot win. Update the candidate only on a strict improvement.

</details>

## Leaf count · before I

Read n, then n − 1 undirected edges of a tree on labels 1 through n, with 1 ≤ n ≤ 200,000. Print how many vertices have degree exactly one. The sole vertex of a one-vertex tree has degree zero.

Sample input

```text
5
1 2
1 3
1 4
4 5
```

Expected output

```text
3
```

[Checker fixtures](../../../problem-sets/local/leaf-count.json).

<details>
<summary>Hint</summary>

Each edge contributes one to the degree at both of its endpoints. No root is needed.

</details>

## Audit a ledger · before J

Read positive row and column counts r, c and then an r by c grid of signed integers in [−10⁹, 10⁹], with rc ≤ 200,000. Print the number of rows with sum zero and then the number of columns with sum zero.

Sample input

```text
2 3
1 -1 0
-1 2 -1
```

Expected output

```text
2 1
```

[Checker fixtures](../../../problem-sets/local/audit-ledger.json).

<details>
<summary>Hint</summary>

Accumulate one running row sum and one total per column. A zero grand total tells you nothing about whether the individual rows or columns balance.

</details>

## Relay levels · before L

Read n ≥ 1, then the parent labels of vertices 2 through n in increasing vertex order. Vertex 1 is the root, each parent label is smaller than its child label, and n ≤ 200,000. A route starts at vertex 1 and may move to any vertex exactly one level farther from the root. From level 1 onward it may only move to a vertex that is not its child. Print the number of routes ending at a deepest-level vertex, modulo 1,000,000,007. With only the root, the route of length zero counts.

Sample input

```text
1
```

Expected output

```text
1
```

[Checker fixtures](../../../problem-sets/local/relay-levels.json).

<details>
<summary>Hint</summary>

Sum the route counts at the previous depth. For a vertex of depth at least two subtract routes arriving at its parent and normalize the remainder.

</details>
