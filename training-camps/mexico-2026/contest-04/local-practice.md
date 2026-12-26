# Contest 4 practice without a judge account

Try these original exercises with a local C++17 compiler. Each program reads one case from standard input and prints one line. Redirect each sample to your program and compare the result. The [contest index](README.md) links the original judge tasks if you want to submit after practicing.

## Pairs on a shelf · before B and F

Read a target and a shelf of integers. Print the maximum number of disjoint pairs with that target sum. The first line gives the count and target. The second gives up to 200,000 integers between −10⁹ and 10⁹.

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

Read an array of at least two nonnegative integers. A move takes one unit from an entry and gives it to the entry two positions away. Print `YES` if all entries can become equal, otherwise `NO`. The first line gives the length and the second gives the entries. Use up to 200,000 entries of at most 10⁹ each.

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
