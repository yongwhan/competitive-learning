#!/usr/bin/env python3
"""Check a learner's local executable against original practice fixtures."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


FIXTURES = Path(__file__).resolve().parents[1] / "problem-sets" / "local"


def load_cases(exercise):
    return json.loads((FIXTURES / f"{exercise}.json").read_text(encoding="utf-8"))


def check(cases, executable):
    for number, case in enumerate(cases, start=1):
        try:
            result = subprocess.run([str(executable)], input=case["input"],
                                    capture_output=True, encoding="utf-8", timeout=5)
        except UnicodeDecodeError:
            print(f"Case {number}: program output is not valid UTF-8 text.", file=sys.stderr)
            return 1
        except (OSError, subprocess.TimeoutExpired) as error:
            print(f"Case {number}: {error}", file=sys.stderr)
            return 1
        if result.returncode != 0 or result.stdout.split() != case["output"].split():
            print(f"Case {number} failed (exit {result.returncode})\n"
                  f"Input: {case['input']!r}\nExpected: {case['output']!r}\n"
                  f"Actual: {result.stdout!r}\nStderr: {result.stderr!r}", file=sys.stderr)
            return 1
    print(f"Passed {len(cases)} cases.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=sorted(path.stem for path in FIXTURES.glob("*.json")))
    parser.add_argument("executable", type=Path)
    args = parser.parse_args()
    return check(load_cases(args.exercise), args.executable.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
