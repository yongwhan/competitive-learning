# Competitive Programming · SHP Session 1

Science Honors Program · Introduction to Algorithms

Christian Yongwhan Lim · October 3, 2026

<!-- slide -->

# Christian Yongwhan Lim

- Education: Stanford and MIT.
- Industry experience includes Google Research and Two Sigma.
- Competitive programming roles include workshop instructor, coach, and judge.

[Instructor website](https://www.yongwhan.io)

<!-- slide -->

# Teaching and coaching

Christian Yongwhan Lim

- Chief Architect, Probook
- Director of Internships, ICPC Foundation
- Head Coach, Columbia ICPC Team
- Chief Judge, ICPC North America Mid-Central
- Trainer, ICPC North America Programming Camp and IOI Team Pakistan
- Adjunct, Columbia CS

[Instructor website](https://www.yongwhan.io)

<!-- slide -->

# Fall 2026 · October

- October 3 — Introduction
- October 10 — Data structures
- October 17 — Ad hoc problems and complete search
- October 24 — Greedy algorithms, sorting, and dynamic programming
- October 31 — Divide and conquer

<!-- slide -->

# Fall 2026 · November

- November 7 — Combinatorics
- November 14 — Modular arithmetic
- November 21 — Strings
- November 28 — No class, Thanksgiving weekend

<!-- slide -->

# Fall 2026 · December

- December 5 — Geometry and games
- December 12 — What's next?

<!-- slide -->

# Time, total space, and auxiliary space

Time complexity describes how the number of operations grows as the input size increases.

Total space includes the input and any extra memory used by the program. Auxiliary space counts the extra memory, including active function calls.

For example, summing a vector already in memory uses Theta(n) time and Theta(1) auxiliary space. The vector itself takes Theta(n) space.

<!-- slide -->

# Big O, Big Omega, and Big Theta

For nonnegative cost functions f and g, compare their growth once n is large enough.

O(g(n)): f(n) &lt;= C * g(n) for some C &gt; 0 and all n &gt;= n0.

Omega(g(n)): f(n) &gt;= c * g(n) for some c &gt; 0 and all n &gt;= n0.

Theta(g(n)): both bounds hold, possibly with different positive constants.

<!-- slide -->

# Practice upper bounds

For each pair, decide whether the first function is Big O of the second. Give a constant and threshold, or explain why they do not exist.

- n² and n
- n² and n³
- n² + 1,000,000,000 and n³
- 2ⁿ and n!
- log n and n
- 7n² and n²

<!-- slide -->

# Practice lower bounds

For each pair, decide whether the first function is Big Omega of the second.

- n² and n
- n² and n³
- n² + 1,000,000,000 and n³
- 2ⁿ and n!
- log n and n
- 7n² and n²

<!-- slide -->

# Practice tight bounds

For each pair, decide whether the first function is Big Theta of the second.

- n² and n
- n² and n³
- n² + 1,000,000,000 and n³
- 2ⁿ and n!
- log n and n
- 7n² and n²

<!-- slide -->

# Complexity exercise · A counter

```cpp
int count = 0;
for (int i = 0; i < n; ++i) {
    ++count;
}
```

What are the time and space bounds?

<!-- slide -->

# Complexity answer · A counter

```cpp
int count = 0;
for (int i = 0; i < n; ++i) {
    ++count;
}
```

Time: Theta(n). Auxiliary space: Theta(1).

<!-- slide -->

# Complexity exercise · A vector

```cpp
std::vector<int> a(n);
for (int i = 0; i < n; ++i) {
    std::cin >> a[i];
}
int sum = 0;
for (int value : a) {
    sum += value;
}
```

What are the time and space bounds?

<!-- slide -->

# Complexity answer · A vector

```cpp
std::vector<int> a(n);
for (int i = 0; i < n; ++i) {
    std::cin >> a[i];
}
int sum = 0;
for (int value : a) {
    sum += value;
}
```

Time: Theta(n). Storage for the vector: Theta(n). The summation itself uses Theta(1) auxiliary space.

<!-- slide -->

# Recurrence relation

For this lesson, use F(0) = 1 and F(1) = 1. For n ≥ 2, F(n) = F(n − 1) + F(n − 2).

Other named sequences defined by linear recurrences include the Lucas, Padovan, Pell, Pell–Lucas, and Perrin sequences.

[Linear recurrence equations](https://mathworld.wolfram.com/LinearRecurrenceEquation.html)

<!-- slide -->

# Fibonacci by tabulation

Use F(0) = F(1) = 1. Scan indices in increasing order, keeping the two previous values.

<!-- snippet {"example": "fibonacci.cpp", "start": "std::uint64_t fibonacci_iterative", "stop": "int main"} -->

Time: Theta(n). Auxiliary space: Theta(1).

<!-- slide -->

# Fibonacci by recursion

<!-- snippet {"example": "fibonacci.cpp", "start": "std::uint64_t fibonacci_recursive", "stop": "std::uint64_t fibonacci_iterative"} -->

F(4) calls F(3) and F(2); F(3) also calls F(2). The total work follows T(n) = 1 + T(n-1) + T(n-2), or Theta(phi^n), where phi is the golden ratio.

Only one branch is active at a time. The deepest path is F(4), F(3), F(2), F(1), so peak stack space is Theta(n).

<!-- slide -->

# Sorting a sequence

Sorting orders elements by a comparison rule. For a C++ vector v, `std::sort(v.begin(), v.end())` uses ascending order by default.

<!-- slide -->

# Sorting example · Input

```
5  3  2  7  1  4  6
```

Which value would come first in ascending order? Which would come last?

<!-- slide -->

# Sorting example · Output

```
Before:  5  3  2  7  1  4  6
After:   1  2  3  4  5  6  7
```

The elements stay the same. Only their order changes.

<!-- slide -->

# Sorting algorithms

Examples include bubble sort, insertion sort, selection sort, quicksort, and merge sort.

Today, trace bubble sort one adjacent comparison at a time.

<!-- slide -->

# Bubble sort

Compare adjacent values. Swap the pair if its left value is greater than its right value.

<!-- slide -->

# A pass of bubble sort

Scan adjacent pairs from left to right. Each swap sends the larger value to the right. One complete pass puts the biggest remaining value in its final position.

<!-- slide -->

# Bubble sort · First pass

![First pass. Start with 5, 3, 2, 7, 1, 4, 6. Swap 5 with 3, then 5 with 2. Leave 5 and 7 in order. Swap 7 with 1, then 4, then 6. The result is 3, 2, 5, 1, 4, 6, 7.](figures/bubble-pass-1.svg)

<!-- slide -->

# Bubble sort · Second pass

![Second pass. Start with 3, 2, 5, 1, 4, 6, 7. Leave 7 fixed at the end. Swap 3 with 2, then later swap 5 with 1 and 5 with 4. The result is 2, 3, 1, 4, 5, 6, 7.](figures/bubble-pass-2.svg)

<!-- slide -->

# Bubble sort · Stop condition

Keep making passes through the unsorted prefix. A pass with no swaps shows that the remaining values are already in order.

```
1  2  3  4  5  6  7
```

<!-- slide -->

# Bubble sort in C++17

<!-- snippet {"example": "bubble_sort.cpp", "start": "void bubble_sort", "stop": "int main"} -->

After each pass, the largest remaining value is in place. Worst-case time: Theta(n^2). Already sorted: Theta(n). Auxiliary space: Theta(1).

<!-- slide -->

# Break

Take a short break.

<!-- slide -->

# Class Discord

[Join the SHP Discord group](https://discord.gg/wcuDEqgwkt)

<!-- slide -->

# Find your practice problems

SHP students can use the course’s Codeforces group. If you see a browser challenge or a sign-in prompt, use the signed-out CSES route in the public practice list.

[SHP Codeforces group](https://codeforces.com/group/lfDmo9iEr5)

[Public practice list with a signed-out Session 1 route](https://github.com/yongwhan/competitive-learning/tree/main/problem-sets)

<!-- slide -->

# Practice strategy · Choose a difficulty

As a starting point, try problems around a chosen target rating plus 300, with a spread of 100. Adjust based on what you can solve and explain.

For example, if you are targeting 2400, that heuristic suggests trying problems rated around 2600, 2700, and 2800.

<!-- slide -->

# Practice strategy · Use a time limit

Aim to make progress in about 30 minutes. If you regularly get stuck across a rating range, try a lower range and work upward.

<!-- slide -->

# Practice strategy · Revisit stuck problems

1. Read a hint and try again.
2. Read the editorial and rederive the solution.
3. Compare with an accepted implementation if needed.
4. Try the problem again after two weeks.

<!-- slide -->

# C++ references for practice

Use standard library headers for portable code. The convenience header &lt;bits/stdc++.h&gt; is specific to GNU libstdc++.

[C++ Tricks by HosseinYousefi](https://codeforces.com/blog/entry/15643)

[C++ tips and tricks by Golovanov399](https://codeforces.com/blog/entry/74684)

[Some Tips for Coding in C++ in Competitive Programming by Nea1](https://cp-cpptips.netlify.app/)

<!-- slide -->

# Standard input and output

C++ streams use `std::cin` and `std::cout`. C-style I/O uses `scanf` and `printf`.

For a solution using streams only, disable synchronization and untie input from output where appropriate.

```cpp
std::ios::sync_with_stdio(false);
std::cin.tie(nullptr);
```

[Further C++ input and output notes](https://codeforces.com/blog/entry/5217)

<!-- slide -->

# Primitive types

Examples include `int`, `long long`, `float`, `double`, `long double`, and `char`. Choose a type based on the values the program needs to store and operate on.

<!-- slide -->

# Integers and bytes

int stores whole numbers. Its range depends on the implementation, so use &lt;limits&gt; to check it on your compiler.

sizeof(int) measures storage in bytes. CHAR_BIT from &lt;climits&gt; gives bits per byte: at least eight, and usually eight.

When a fixed width matters, use a type from &lt;cstdint&gt;, such as std::int32_t when it is available.

<!-- slide -->

# Integer examples

```
6    13    1993    -777    10    2021
```

<!-- slide -->

# Floating point

Use floating-point types for values that can have a fractional part. Precision is finite, so many fractions are rounded in their stored representation.

<!-- slide -->

# Floating-point examples

```
-777.77    12.22021    3.141592    10.22021    0.0
```

<!-- slide -->

# Characters and encodings

A char occupies exactly one C++ byte. Use single quotes for a character literal such as 'A' or '7'.

Text can use multiple bytes for one Unicode code point. In UTF-8, a code point uses one to four bytes.

Counting char values in a UTF-8 std::string counts bytes. A code point and a user-perceived character can also differ.

<!-- slide -->

# Character examples

```cpp
'A'  '7'  '$'  '@'  '#'  '_'  '^'  '&'
```

<!-- slide -->

# Integer limits in C++

A 32-bit unsigned integer ranges from 0 to 2^32 - 1 = 4,294,967,295. Common 32-bit signed integers range from -2,147,483,648 to 2,147,483,647.

The range of int and long depends on the implementation. Query the type you actually use.

```cpp
#include <limits>
using IntLimits = std::numeric_limits<int>;
constexpr auto smallest = IntLimits::lowest();
constexpr auto largest = IntLimits::max();
```

For unsigned types, lowest() is zero. digits counts value bits and excludes the sign bit.

<!-- slide -->

# Floating-point limits in C++

For IEEE binary32 and binary64, digits10 is 6 and 15, respectively. The floating-point formats used by C++ types depend on the implementation.

```cpp
#include <limits>
using Limits = std::numeric_limits<double>;
constexpr auto digits = Limits::digits10;
constexpr auto most_negative = Limits::lowest();
constexpr auto largest = Limits::max();
```

For floating-point types, min() is the smallest positive normal value. Use lowest() for the most negative finite value.

<!-- slide -->

# Declare variables

Declare a variable's type before using it. Give it an initial value when it needs one.

```cpp
int day = 3;
int cents = 125;
float x = 0;
float y1 = 0, y2 = 0;
double degrees = 90;
```

<!-- slide -->

# Set up a C++17 compiler

macOS: install Apple's Command Line Tools with xcode-select --install.

Linux: install GCC or Clang through your distribution's package manager.

Windows: install the Visual Studio Desktop development with C++ workload and open a Developer Command Prompt.

[Try C++17 in the browser with OnlineGDB](https://www.onlinegdb.com/)

<!-- slide -->

# Use portable headers

&lt;iostream&gt; provides standard streams. &lt;vector&gt; provides std::vector. &lt;algorithm&gt; provides std::sort and other algorithms.

&lt;bits/stdc++.h&gt; and &lt;ext/pb_ds/...&gt; are GNU libstdc++ extensions. Use them only when the judge's toolchain supplies them.

Build this course's programs in C++17 mode.

<!-- slide -->

# Hello, world

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, world!\n";
}
```

Save as hello.cpp. Compile and run it using the commands on the next slide.

<!-- slide -->

# Compile and run

Clang or GCC

```sh
c++ -std=c++17 -Wall -Wextra hello.cpp -o hello
./hello
```

MSVC Developer Command Prompt

```bat
cl /std:c++17 /EHsc /W4 hello.cpp
hello.exe
```

Expected output: Hello, world!

<!-- slide -->

# Next session

Next week: data structures.

<!-- slide -->

# Thank you
