# Start learning without an account

Use this route for your first practice session. Allow about 20 minutes after your tools are installed. You'll build a known program, solve one exercise, and check your own executable.

## Download and prepare

Use [Download ZIP](https://github.com/yongwhan/competitive-learning/archive/refs/heads/main.zip), then extract the archive. Open a terminal in the extracted folder that contains `README.md`, `courses`, and `scripts`. Work from this folder for all commands below. You need a C++17 compiler and Python 3. Use the [SHP setup notes](session-01/README.md#build-a-portable-c17-program--slides-3550) to install the compiler.

On macOS or Linux, check `c++ --version` and `python3 --version`. On Windows, open a Visual Studio Developer Command Prompt with the Desktop development with C++ workload and run `cl` and `py -3 --version`. A bare `cl` prints its version and usage. If Windows installed Python without the launcher, use `python` in place of `py -3`.

## Build and run a known example

On macOS or Linux:

```sh
c++ -std=c++17 courses/science-honors-program/fall-2026/session-01/examples/bubble_sort.cpp -o sort-demo
printf '3\n2 1 2\n' | ./sort-demo
```

In the Windows Developer Command Prompt:

```bat
cl /nologo /std:c++17 /EHsc courses\science-honors-program\fall-2026\session-01\examples\bubble_sort.cpp /Fe:sort-demo.exe
sort-demo.exe
```

On Windows, enter `3` and press Enter, then enter `2 1 2` and press Enter. In either shell, the output should be `1 2 2`. If the compiler reports a missing source file, check that your terminal is in the extracted archive root. You can also trace the [sorting lesson](session-01/self-study.md) while setting up your tools.

## Check your own program

Try [Positive increments](../../../problem-sets/local/#session-1--positive-increments). Before coding, predict the output for zero values and for three inputs of one billion. Save your own solution as `increments.cpp` in the archive root.

On macOS or Linux:

```sh
c++ -std=c++17 increments.cpp -o increments
python3 scripts/check_practice.py increments ./increments
```

On Windows:

```bat
cl /nologo /std:c++17 /EHsc increments.cpp /Fe:increments.exe
py -3 scripts\check_practice.py increments increments.exe
```

A correct program reports `Passed 4 cases.` If the checker prints a failing input, expected output, and actual output, use that one input to trace the bug and run again. If it cannot open the executable, verify the build completed before checking the path.

## Choose the next lesson

Continue with the [SHP sequence](README.md), then try the [DP bridge](dp-bridge.md). For upsolving, the [Contest 4 skill map](../../../training-camps/mexico-2026/contest-04/local-practice.md) gives every contest problem a local alternative. Once the archive and tools are in place, all of these routes work offline.
