"""Generate small Contest 4 cases from independent exhaustive oracles."""

from functools import cache
from itertools import combinations, product
from pathlib import Path

EXAMPLES = Path("training-camps/mexico-2026/contest-04/examples")


def cool_partition(values):
    best = 1
    for mask in range(1 << (len(values) - 1)):
        previous = set()
        current = set()
        segments = 0
        for i, value in enumerate(values):
            current.add(value)
            if i == len(values) - 1 or mask & (1 << i):
                if not previous <= current:
                    break
                previous, current = current, set()
                segments += 1
        else:
            best = max(best, segments)
    return best


@cache
def maximize_digits(digits):
    reachable = [digits]
    for i in range(1, len(digits)):
        if digits[i] != "0":
            moved = digits[:i - 1] + str(int(digits[i]) - 1) + digits[i - 1] + digits[i + 1:]
            reachable.append(maximize_digits(moved))
    return max(reachable)


def min_mismatches(a, b, target):
    scores = []
    for a_positions in combinations(range(len(target)), len(a)):
        a_positions = set(a_positions)
        ai, bi = iter(a), iter(b)
        scores.append(sum(char != next(ai if i in a_positions else bi)
                          for i, char in enumerate(target)))
    return min(scores)


def count_sequences(parents):
    depth = [0]
    for parent in parents:
        depth.append(depth[parent] + 1)

    def visit(v):
        return 1 + sum(visit(w) for w, parent in enumerate(parents, start=1)
                       if depth[w] == depth[v] + 1 and (v == 0 or parent != v))

    return visit(0)


def batch(cases):
    inputs, outputs = zip(*cases)
    return [(f"{len(inputs)}\n" + "\n".join(inputs) + "\n",
             "\n".join(map(str, outputs)) + "\n")]


def contest_cases():
    small_arrays = (values for n in range(1, 7)
                    for values in product(range(1, min(n, 3) + 1), repeat=n))
    digit_strings = {"".join(chars) for n in range(1, 6) for chars in product("01239", repeat=n)}
    digit_strings.update(("10000000009", "1324"))
    strings = ["".join(chars) for n in range(1, 3) for chars in product("ab", repeat=n)]
    trees = (parents for n in range(2, 8) for parents in product(*(range(v) for v in range(1, n))))
    return {
        EXAMPLES / "cool_partition.cpp": batch([
            (f"{len(values)}\n" + " ".join(map(str, values)), cool_partition(values))
            for values in small_arrays
        ]),
        EXAMPLES / "digital_string_maximization.cpp": batch([
            (digits, maximize_digits(digits)) for digits in sorted(digit_strings)
        ]),
        EXAMPLES / "three_strings.cpp": batch([
            (f"{a}\n{b}\n{target}", min_mismatches(a, b, target))
            for a in strings for b in strings
            for chars in product("ab", repeat=len(a) + len(b))
            for target in ["".join(chars)]
        ]),
        EXAMPLES / "tree_jumps.cpp": batch([
            (f"{len(parents) + 1}\n" + " ".join(str(p + 1) for p in parents), count_sequences(parents))
            for parents in trees
        ]),
    }
