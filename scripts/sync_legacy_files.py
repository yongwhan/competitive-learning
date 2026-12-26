#!/usr/bin/env python3
"""Keep old raw C++ and slide-source URLs serving the current file contents."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHP = Path("courses/science-honors-program/fall-2026")
MEXICO = Path("training-camps/mexico-2026")
LEGACY_COPIES = {
    "examples/bubble_sort.cpp": SHP / "session-01/examples/bubble_sort.cpp",
    "examples/fibonacci.cpp": SHP / "session-01/examples/fibonacci.cpp",
    "examples/graph_traversal.cpp": SHP / "session-02/examples/graph_traversal.cpp",
    "examples/chessboard_and_queens.cpp": SHP / "session-03/examples/chessboard_and_queens.cpp",
    "examples/maximum_multiple_sum.cpp": SHP / "session-03/examples/maximum_multiple_sum.cpp",
    "examples/palindromic_squares.cpp": SHP / "session-03/examples/palindromic_squares.cpp",
    "slide-sources/shp-1.json": SHP / "session-01/slides.json",
    "slide-sources/shp-2.json": SHP / "session-02/slides.json",
    "slide-sources/shp-3.json": SHP / "session-03/slides.json",
    "slide-sources/contest-4.json": MEXICO / "contest-04/slides.json",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if any copy is missing or stale")
    args = parser.parse_args()
    stale = []
    for old, canonical in LEGACY_COPIES.items():
        target = ROOT / old
        data = (ROOT / canonical).read_bytes()
        if target.is_file() and target.read_bytes() == data:
            continue
        if args.check:
            stale.append(old)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            print(f"Refreshed {old}")

    if stale:
        raise SystemExit("Missing or stale public copies (run python scripts/sync_legacy_files.py):\n"
                         + "\n".join(stale))
    print(f"Verified {len(LEGACY_COPIES)} public code and slide-source copies.")


if __name__ == "__main__":
    main()
