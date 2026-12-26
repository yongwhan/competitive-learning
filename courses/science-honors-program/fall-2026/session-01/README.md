# Session 1 · Complexity, sorting, and C++ setup

Use this text companion with [the slides](../../../../Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%201.pdf). You should be able to explain a time and space bound, trace an in-place sort, and build a C++17 program.

Studying independently? Use the [45-minute self-study guide](self-study.md) and [answer key](answers.md).

[Editable slide deck](deck.md) · [Archived slide-source manifest](slides.json) · [Fall 2026 sessions](../)

## Complexity and recurrence · Slides 7–18

Count operations and memory as functions of input size. Big O gives an asymptotic upper bound, big Omega a lower bound, and big Theta a tight bound. A loop over an existing vector takes Theta(n) time and Theta(1) additional space if it only maintains a sum. Allocating a separate vector of n elements takes Theta(n) space.

The slides use F(0) = F(1) = 1 and F(n) = F(n−1) + F(n−2) for n ≥ 2. In the call tree for F(4), the root calls F(3) and F(2). Both branches eventually compute F(2), so the tree includes repeated work. The call count satisfies T(n) = 1 + T(n−1) + T(n−2), which gives Theta(φⁿ) time where φ = (1 + √5) / 2. At most Theta(n) calls are live along any one path. Tabulation takes Theta(n) time and can keep just the previous two values for Theta(1) additional space.

[Run the Fibonacci example](examples/fibonacci.cpp). It accepts n from 0 to 30 and prints the recursive and iterative answers. Try `0`, `1`, and `5`. The respective outputs are `1 1`, `1 1`, and `8 8`.

## Bubble sort · Slides 19–28

Compare adjacent values from left to right. Swap a pair when its left value is greater. At the end of the first pass, the greatest value is at the right end. Each subsequent pass can stop one position earlier. A pass with no swaps finishes the sort.

For `5 3 2 7 1 4 6`, the first pass yields `3 2 5 1 4 6 7` and the second yields `2 3 1 4 5 6 7`. The worst case takes Theta(n²) time. An already sorted input finishes in Theta(n) time, and the auxiliary space is Theta(1).

[Run the bubble-sort example](examples/bubble_sort.cpp). Give it the count followed by the values, such as `5 3 -1 3 0 -8`. The output is `-8 -1 0 3 3`.

## Build a portable C++17 program · Slides 35–50

Install Apple Command Line Tools on macOS (`xcode-select --install`), or GCC or Clang through your Linux distribution. In a Visual Studio Developer Command Prompt on Windows, use the Desktop development with C++ workload.

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, world!\n";
}
```

Save the program as `hello.cpp`. From the same directory, run one of these command sequences.

| Compiler | Build | Run |
| --- | --- | --- |
| Clang or GCC | `c++ -std=c++17 -Wall -Wextra hello.cpp -o hello` | `./hello` |
| MSVC Developer Command Prompt | `cl /std:c++17 /EHsc /W4 hello.cpp` | `hello.exe` |

Use standard headers such as `<iostream>` for streams and `<vector>` for vectors. The GNU libstdc++ convenience header `<bits/stdc++.h>` and the GNU policy-based data structures under `<ext/pb_ds/>` depend on the judge's toolchain.

## Integer and floating-point limits · Slides 38–45

A 32-bit unsigned integer has maximum 2³² − 1, or 4,294,967,295. For a particular C++ type, get the actual range with `std::numeric_limits<T>::lowest()` and `max()` from `<limits>`. For a floating-point type, `min()` is the smallest positive normal value. See [std::numeric_limits](https://en.cppreference.com/cpp/types/numeric_limits) for precision and other properties.

C++ measures `sizeof` in bytes. Read `CHAR_BIT` from `<climits>` to get bits per byte. A `char` occupies one byte, while a Unicode code point can span several bytes in a UTF-8 string.

[Practice for Session 1](../../../../problem-sets/#session-1-complexity-and-basic-io) · [Signed-out practice route](../../../../problem-sets/#signed-out-session-1-practice)
