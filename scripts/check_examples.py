#!/usr/bin/env python3
"""Compile the published examples and check their inputs and outputs."""

from itertools import combinations, product
import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory

from check_practice import check, load_cases
from contest_cases import contest_cases

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = (ROOT / "courses", ROOT / "training-camps")
SHP = Path("courses/science-honors-program/fall-2026")
DP_EXAMPLES = Path("training-camps/mexico-2026/dynamic-programming/examples")
PRACTICE = {
    DP_EXAMPLES / "matrix_fibonacci.cpp": "dp-sequence",
    DP_EXAMPLES / "tree_diameter.cpp": "dp-tree",
    DP_EXAMPLES / "palindromic_substrings.cpp": "dp-palindromes",
    DP_EXAMPLES / "cutting_sticks.cpp": "dp-stick",
}


def shp_example(session, filename):
    return SHP / f"session-{session:02}" / "examples" / f"{filename}.cpp"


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


def chain_tree_input(nodes):
    return f"{nodes}\n" + "".join(f"{v} {v + 1}\n" for v in range(1, nodes))


def traversal_chain_case(vertices):
    edges = "".join(f"{v} {v + 1}\n" for v in range(vertices - 1))
    order = " ".join(map(str, range(vertices))) + "\n"
    return f"{vertices} {vertices - 1}\n" + edges, order * 2


def brute_palindromic_substrings(text):
    count = 0
    for start in range(len(text)):
        for end in range(start + 1, len(text) + 1):
            substring = text[start:end]
            if substring == substring[::-1]:
                count += 1
    return count


def brute_minimum_palindrome_insertions(text):
    # The minimum insertions equal the number of characters outside a longest
    # palindromic subsequence. Enumerate subsequences without the interval DP.
    for length in range(len(text), -1, -1):
        for subsequence in combinations(text, length):
            if subsequence == subsequence[::-1]:
                return len(text) - length


def palindrome_cases(expected):
    texts = [
        "".join(chars)
        for length in range(6)
        for chars in product("abc", repeat=length)
    ]
    texts.extend(("mbadm", "racecar", "a b a", "abcdefgh"))
    return [(f"{text}\n", f"{expected(text)}\n") for text in texts]


CASES = {
    **contest_cases(),
    shp_example(1, "bubble_sort"): [
        ("5\n3 -1 3 0 -8\n", "-8 -1 0 3 3\n"),
        ("0\n", "\n"),
        ("1\n7\n", "7\n"),
        ("3\n1 2 3\n", "1 2 3\n"),
        ("3\n3 2 1\n", "1 2 3\n"),
        ("3\n2 1 2\n", "1 2 2\n"),
        ("5\n5 3 3 0 -2\n", "-2 0 3 3 5\n"),
    ],
    shp_example(1, "fibonacci"): [(f"{n}\n", f"{value} {value}\n") for n, value in
                  [(0, 1), (1, 1), (2, 2), (5, 8), (7, 21), (30, 1346269)]],
    shp_example(2, "graph_traversal"): [
        ("5 5\n0 1\n0 2\n1 3\n2 3\n2 4\n", "0 1 2 3 4\n0 1 3 2 4\n"),
        ("4 1\n1 2\n", "0\n0\n"),
        ("6 5\n0 2\n0 1\n2 3\n1 3\n3 4\n", "0 2 1 3 4\n0 2 3 1 4\n"),
        ("7 5\n0 1\n1 2\n2 0\n2 3\n4 5\n", "0 1 2 3\n0 1 2 3\n"),
        traversal_chain_case(200_000),
    ],
    shp_example(2, "graph_practice_answer"): [
        ("7 5\n0 1\n1 2\n2 0\n2 3\n4 5\n", "0 1 1 2 -1 -1 -1\n3\n"),
        ("1 0\n", "0\n1\n"),
        ("5 4\n0 1\n0 2\n1 3\n3 4\n", "0 1 1 2 3\n1\n"),
        ("4 0\n", "0 -1 -1 -1\n4\n"),
    ],
    shp_example(3, "chessboard_and_queens"): [
        ("........\n" * 8, "92\n"),
        ("********\n" + "........\n" * 7, "0\n"),
        ("*.......\n" + "........\n" * 7, "88\n"),
        ("........\n.*...*..\n........\n....*...\n........\n........\n........\n..*.....\n", "47\n"),
    ],
    shp_example(3, "palindromic_squares"): [(f"{b}\n", palindromic_squares(b)) for b in (2, 10, 20)],
    shp_example(3, "maximum_multiple_sum"): [
        ("99\n" + "".join(f"{n}\n" for n in range(2, 101)), "2\n3\n" + "2\n" * 97),
    ],
    DP_EXAMPLES / "matrix_fibonacci.cpp": [
        ("0\n", "0\n"),
        ("1\n", "1\n"),
        ("2\n", "1\n"),
        ("13\n", "233\n"),
        ("100\n", "687995182\n"),
        ("1000000000000000000\n", "209783453\n"),
    ],
    DP_EXAMPLES / "cutting_sticks.cpp": [
        ("20 0\n", "0\n"),
        ("20 1\n8\n", "20\n"),
        ("10 3\n4 5 7\n", "19\n"),
        ("20 3\n3 8 10\n", "37\n"),
        ("1000000000 3\n250000000 500000000 750000000\n", "2000000000\n"),
    ],
    DP_EXAMPLES / "tree_diameter.cpp": [
        ("1\n", "0\n"),
        ("2\n1 2\n", "1\n"),
        ("8\n1 2\n2 3\n3 4\n4 5\n2 6\n6 7\n6 8\n", "5\n"),
        ("7\n1 2\n2 3\n3 4\n2 5\n5 6\n2 7\n", "4\n"),
        ("6\n1 2\n2 3\n2 4\n4 5\n5 6\n", "4\n"),
        (chain_tree_input(200_000), "199999\n"),
    ],
    DP_EXAMPLES / "minimum_palindrome_insertions.cpp": palindrome_cases(
        brute_minimum_palindrome_insertions
    ),
    DP_EXAMPLES / "palindromic_substrings.cpp": palindrome_cases(brute_palindromic_substrings),
}


def main():
    sources = {
        path.relative_to(ROOT)
        for collection in COLLECTIONS
        for path in collection.rglob("examples/*.cpp")
    }
    if missing := sources - CASES.keys():
        raise SystemExit("Missing test cases for: " + ", ".join(map(str, sorted(missing))))
    if stale := CASES.keys() - sources:
        raise SystemExit("Test cases point to missing examples: " + ", ".join(map(str, sorted(stale))))
    if stale := PRACTICE.keys() - sources:
        raise SystemExit("Practice fixtures point to missing examples: " + ", ".join(map(str, sorted(stale))))
    compiler = shlex.split(os.getenv("CXX", "cl" if os.name == "nt" else "c++"))
    msvc = Path(compiler[0]).stem.lower() == "cl"
    with TemporaryDirectory() as directory:
        for source in sorted(sources):
            executable = Path(directory) / (source.stem + (".exe" if os.name == "nt" else ""))
            if msvc:
                flags = ["/nologo", "/std:c++17", "/EHsc", "/W4", "/WX",
                         str(ROOT / source), f"/Fe:{executable}"]
            else:
                flags = ["-std=c++17", "-Wall", "-Wextra", "-Werror", "-pedantic",
                         str(ROOT / source), "-o", str(executable)]
            subprocess.run([*compiler, *flags], check=True, cwd=directory)
            for number, (stdin, expected) in enumerate(CASES[source], 1):
                result = subprocess.run(
                    [executable], input=stdin, check=True, capture_output=True,
                    text=True, timeout=10,
                )
                if result.stdout != expected:
                    raise SystemExit(
                        f"{source}, case {number}, input starts with {stdin[:80]!r}: "
                        f"expected {expected!r}, got {result.stdout!r}"
                    )
            if exercise := PRACTICE.get(source):
                if check(load_cases(exercise), executable):
                    raise SystemExit(f"{source} failed the {exercise} learner fixtures")
    print(f"Passed {sum(map(len, CASES.values()))} cases across {len(CASES)} C++17 examples.")


if __name__ == "__main__":
    main()
