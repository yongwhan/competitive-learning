# Training Camp México 2026 · Contest 4

Use the original judge links to upsolve. If you cannot reach the judge, start with [local practice for the same techniques](local-practice.md). After making an attempt, read the relevant [PDF editorial](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf) page or open the text explanation.

[Editable slide deck](deck.md) · [Archived slide-source manifest](slides.json) · [Training Camp México 2026](../)

Start with A or B, then try C–F. Continue with G–J for greedy and constructive practice, then K–L for DP. The ratings are recorded in the [camp slide deck](deck.md#contest-map).

| Camp | Original judge problem | Camp rating | Topic | Explanation |
| --- | --- | ---: | --- | --- |
| A | [2060A · Fibonacciness](https://codeforces.com/problemset/problem/2060/A) | 800 | Candidate frequency | [Text](editorial.md#a-fibonacciness) · [PDF p. 3](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=3) |
| B | [2060C · Game of Mathletes](https://codeforces.com/problemset/problem/2060/C) | 900 | Complement pairing | [Text](editorial.md#b-game-of-mathletes) · [PDF p. 4](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=4) |
| C | [2123C · Prefix Min and Suffix Max](https://codeforces.com/problemset/problem/2123/C) | 1000 | Prefix and suffix extrema | [Text](editorial.md#c-prefix-min-and-suffix-max) · [PDF p. 5](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=5) |
| D | [2050B · Transfusion](https://codeforces.com/problemset/problem/2050/B) | 1100 | Parity sums | [Text](editorial.md#d-transfusion) · [PDF p. 6](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=6) |
| E | [2063B · Subsequence Update](https://codeforces.com/problemset/problem/2063/B) | 1100 | Reversal and sorting | [Text](editorial.md#e-subsequence-update) · [PDF p. 7](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=7) |
| F | [2051D · Counting Pairs](https://codeforces.com/problemset/problem/2051/D) | 1200 | Pair sums and binary search | [Text](editorial.md#f-counting-pairs) · [PDF p. 8](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=8) |
| G | [2117C · Cool Partition](https://codeforces.com/problemset/problem/2117/C) | 1200 | Greedy boundaries | [Text](editorial.md#g-cool-partition) · [PDF p. 9](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=9) |
| H | [2050D · Digital string maximization](https://codeforces.com/problemset/problem/2050/D) | 1300 | Lexicographic greedy | [Text](editorial.md#h-digital-string-maximization) · [PDF p. 10](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=10) |
| I | [1829F · Forever Winter](https://codeforces.com/problemset/problem/1829/F) | 1300 | Degree counting | [Text](editorial.md#i-forever-winter) · [PDF p. 11](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=11) |
| J | [2055C · The Trail](https://codeforces.com/problemset/problem/2055/C) | 1400 | Row and column sums | [Text](editorial.md#j-the-trail) · [PDF p. 12](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=12) |
| K | [2050E · Three Strings](https://codeforces.com/problemset/problem/2050/E) | 1500 | Interleaving dynamic programming | [Text](editorial.md#k-three-strings) · [PDF p. 13](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=13) |
| L | [2070D · Tree Jumps](https://codeforces.com/problemset/problem/2070/D) | 1600 | Dynamic programming by depth | [Text](editorial.md#l-tree-jumps) · [PDF p. 14](../../../Training_Camp_Mexico_2026___Contest_4___Div_C___Editorial.pdf#page=14) |

## Hints

Open a hint after making an attempt.

<details>
<summary>A</summary>

Which value would make each equality true on its own?

</details>

<details>
<summary>B</summary>

After choosing one value, what must its partner be?

</details>

<details>
<summary>C</summary>

Ask whether a smaller value on the left and a larger one on the right can ever both disappear first.

</details>

<details>
<summary>D</summary>

Which positions can exchange units, and which totals stay fixed?

</details>

<details>
<summary>E</summary>

Follow which selected indices meet during a reversal.

</details>

<details>
<summary>F</summary>

Translate the required remaining sum into a range for the two removed values.

</details>

<details>
<summary>G</summary>

At a boundary, track which values must reappear in the next segment.

</details>

<details>
<summary>H</summary>

A digit loses value every time it crosses an earlier position.

</details>

<details>
<summary>I</summary>

Start by counting the degree-one vertices.

</details>

<details>
<summary>J</summary>

Which row or column will the path never visit again after its next move?

</details>

<details>
<summary>K</summary>

Track how many letters have already been consumed from each source.

</details>

<details>
<summary>L</summary>

At each depth, count all possible predecessors and remove the one forbidden predecessor.

</details>
