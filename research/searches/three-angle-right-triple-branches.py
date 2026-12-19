"""Count necessary right-profile branches seeded at persistent full triples."""

from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path


options = run_path(str(Path(__file__).with_name("three-angle-pentagon-bank-options.py")))
vector = options["vector"]
primitive = options["primitive"]
subtract = options["subtract"]
ZERO = (0,) * 10
FULL = {(0, 1, 2), (4, 0, 0)}
HALF = (2, 0, 0)


def branches(words):
    rays = {}
    transverse = {}
    for species, word in enumerate(words):
        for corner in range(5):
            for hand in (-1, 1):
                far = (corner + hand) % 5
                index = corner if hand == 1 else far
                slot = species * 5 + index
                rays[species, corner, hand] = (slot, word[corner], word[far])
                right = corner if word[corner] == 0 else far if word[far] == 0 else None
                if right is not None:
                    left = (right - 1) % 5
                    transverse[slot] = species * 5 + (left if index == right else right)

    def listings(ray):
        slot, _, far = rays[ray]
        yield (slot,), far, ZERO
        if far == 0:
            for other, start, end in rays.values():
                if start == 0:
                    row = primitive(subtract(vector((transverse[slot],)),
                                             vector((transverse[other],))))
                    yield (slot, other), end, row

    def choices(first, second):
        result = set()
        for left, right in product(listings(first), listings(second)):
            a, end_a, tau_a = left
            b, end_b, tau_b = right
            far = vector((end_a, end_b))[:3]
            if not any(all(i <= j for i, j in zip(far, row))
                       for row in FULL | {HALF}):
                continue
            row = primitive(subtract(vector(a), vector(b)))
            if row != ZERO and not min(row) < 0 < max(row):
                continue
            rows = frozenset((row, tau_a, tau_b)) - {ZERO}
            if len(a) == len(b) == 2:
                prefix = primitive(subtract(vector(a[:1]), vector(b[:1])))
                if prefix == ZERO or prefix in rows:
                    continue
            result.add(rows)
        return result

    transitions = {(a, b): choices(a, b) for a, b in product(rays, repeat=2)}
    corners = tuple(product(range(2), range(5)))
    combinations = Counter()
    single_rows = set()
    for triple in product(corners, repeat=3):
        if vector(words[species][corner] for species, corner in triple)[:3] != (0, 1, 2):
            continue
        for hands in product((-1, 1), repeat=3):
            sets = [transitions[(triple[i] + (hands[i],),
                                 triple[(i + 1) % 3] + (-hands[(i + 1) % 3],))]
                    for i in range(3)]
            for rows in product(*sets):
                signature = frozenset.union(*rows)
                combinations[len(signature)] += 1
                if len(signature) == 1:
                    a_species = next(s for s, i in triple if words[s][i] == 1)
                    row, = signature
                    assert all(index // 5 == a_species
                               for index, value in enumerate(row) if value)
                    single_rows.add(row)
    assert 0 not in combinations
    return combinations, sorted(single_rows)


def main():
    variants = [(0, 1, 0, 2, 2), (0, 1, 2, 0, 2)]
    for words in ((variants[0], variants[0]), tuple(variants),
                  (variants[1], variants[1])):
        counts, single_rows = branches(words)
        print(words, sorted(counts.items()))
        print("single rows:", single_rows)


if __name__ == "__main__":
    main()
