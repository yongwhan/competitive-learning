# Answer key · SHP Session 3

[Return to the self-study guide](self-study.md).

## Starter

| Decimal | Binary |
| ---: | --- |
| 2 | `10` |
| 3 | `11` |
| 4 | `100` |
| 9 | `1001` |

The square of 2 is `100`, whose first and last digits differ. The square of 3 is `1001`, which reads the same in both directions.

Queens at (row 1, column 2) and (row 2, column 1) attack each other: the absolute row and column differences are both 1.

## Independent tasks

### Palindromic Squares

For n from 1 to 8, the square strings in binary are `1`, `100`, `1001`, `10000`, `11001`, `100100`, `110001`, and `1000000`. Only the first and third are palindromes. Convert their roots as well, giving the output prefix:

```text
1 1
11 1001
```

### Chessboard and Queens

Eight legal queens require eight distinct rows and eight distinct columns. Choosing one distinct column for each successive row gives a bijection between candidate placements and column permutations. Check every candidate for reservations and at most 8 × 7 / 2 = **28** diagonal pairs.

The empty board has **92** solutions. Reserving the upper-left square leaves **88**. The four excluded solutions placed a queen at (0, 0); each remaining arrangement already avoids that square. For example, the column permutation `0,4,7,5,2,6,1,3` passes all the diagonal checks on an empty board and fails the reservation check on the new board.

### Maximum Multiple Sum

For n = 3, x = 2 scores 2 and x = 3 scores 3. For n = 2, the only candidate is x = 2. The combined input prints:

```text
3
2
```
