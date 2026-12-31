#!/usr/bin/env python3
"""Enumerate threshold cascades on two small teaching graphs."""

from collections import Counter
from fractions import Fraction
from itertools import product


PATH = ((1,), (0, 2), (1, 3), (2,))
STAR = ((1, 2, 3), (0,), (0,), (0,))


def cascade_size(neighbors, seed, required):
    active = {seed}
    while True:
        next_round = {
            node for node, adjacent in enumerate(neighbors)
            if node not in active and len(active.intersection(adjacent)) >= required[node]
        }
        if not next_round:
            return len(active)
        active.update(next_round)


def size_counts(neighbors, seed):
    """Count final sizes for all equally likely threshold choices."""
    choices = [(0,) if node == seed else range(1, len(adjacent) + 1)
               for node, adjacent in enumerate(neighbors)]
    return Counter(cascade_size(neighbors, seed, required) for required in product(*choices))


def main():
    cases = [("Path end", PATH, 0), ("Path interior", PATH, 1),
             ("Star leaf", STAR, 1), ("Star center", STAR, 0)]
    for name, neighbors, seed in cases:
        sizes = size_counts(neighbors, seed)
        total = sum(sizes.values())
        mean = Fraction(sum(size * count for size, count in sizes.items()), total)
        full = Fraction(sizes[len(neighbors)], total)
        print(f"{name} | expected size {mean} | probability all switch {full}")


if __name__ == "__main__":
    main()
