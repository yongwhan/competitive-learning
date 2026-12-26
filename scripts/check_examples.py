#!/usr/bin/env python3
"""Compile the published examples and check their inputs and outputs."""

import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def palindromic_squares(base):
    alphabet = "0123456789ABCDEFGHIJ"

    def format_number(number):
        digits = ""
        while number:
            number, remainder = divmod(number, base)
            digits = alphabet[remainder] + digits
        return digits

    pairs = [(format_number(n), format_number(n * n)) for n in range(1, 301)]
    return "".join(f"{n} {square}\n" for n, square in pairs if square == square[::-1])


CASES = {
    "bubble_sort": [
        ("5\n3 -1 3 0 -8\n", "-8 -1 0 3 3\n"),
        ("0\n", "\n"),
        ("1\n7\n", "7\n"),
        ("3\n1 2 3\n", "1 2 3\n"),
        ("3\n3 2 1\n", "1 2 3\n"),
    ],
    "fibonacci": [(f"{n}\n", f"{value} {value}\n") for n, value in
                  [(0, 1), (1, 1), (2, 2), (5, 8), (30, 1346269)]],
    "graph_traversal": [
        ("5 5\n0 1\n0 2\n1 3\n2 3\n2 4\n", "0 1 2 3 4\n0 1 3 2 4\n"),
        ("4 1\n1 2\n", "0\n0\n"),
    ],
    "chessboard_and_queens": [
        ("........\n" * 8, "92\n"),
        ("********\n" + "........\n" * 7, "0\n"),
        ("........\n........\n..*.....\n........\n........\n.....**.\n...*....\n........\n", "65\n"),
    ],
    "palindromic_squares": [(f"{b}\n", palindromic_squares(b)) for b in (2, 10, 20)],
    "maximum_multiple_sum": [
        ("99\n" + "".join(f"{n}\n" for n in range(2, 101)), "2\n3\n" + "2\n" * 97),
    ],
}


def main():
    sources = {path.stem: path for path in EXAMPLES.glob("*.cpp")}
    if sources.keys() != CASES.keys():
        raise SystemExit("Every published .cpp file must have a test case.")
    compiler = shlex.split(os.getenv("CXX", "c++"))
    with TemporaryDirectory() as directory:
        for name, source in sorted(sources.items()):
            executable = Path(directory) / name
            subprocess.run(
                [*compiler, "-std=c++17", "-Wall", "-Wextra", "-Werror", "-pedantic",
                 str(source), "-o", str(executable)],
                check=True,
            )
            for number, (stdin, expected) in enumerate(CASES[name], 1):
                result = subprocess.run(
                    [executable], input=stdin, check=True, capture_output=True,
                    text=True, timeout=10,
                )
                if result.stdout != expected:
                    raise SystemExit(f"{name}, case {number}: unexpected output {result.stdout!r}")
    print(f"Passed {sum(map(len, CASES.values()))} cases across {len(CASES)} C++17 examples.")


if __name__ == "__main__":
    main()
