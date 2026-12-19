"""Generate necessary short bank relations at mandatory full triples."""

import runpy
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import gcd
from pathlib import Path


inventory = runpy.run_path(str(Path(__file__).with_name(
    "three-angle-pentagon-star-inventory.py")))


def vector(items):
    counts = Counter(items)
    return tuple(counts[i] for i in range(10))


def subtract(left, right):
    return tuple(a-b for a, b in zip(left, right))


def primitive(row):
    divisor = gcd(*row)
    if not divisor:
        return row
    if next(value for value in row if value) < 0:
        divisor = -divisor
    return tuple(value // divisor for value in row)


def prefixes(listing):
    return [vector(listing[:i]) for i in range(1, len(listing)+1)]


def templates(words, fan, bound, full_rows):
    """No cyclic inequalities are inferred from possible slot labels."""
    rays = {}
    for species, word in enumerate(words):
        for corner in range(5):
            for direction in (-1, 1):
                end = (corner+direction) % 5
                index = corner if direction == 1 else end
                rays[species, corner, direction] = (5*species+index, word[corner], word[end])

    def extend(slots, end):
        yield tuple(slots), end
        if len(slots) == bound or not fan[end]:
            return
        for slot, start, nxt in rays.values():
            if vector((end, start))[:3] == fan:
                yield from extend(slots+[slot], nxt)

    lists = {ray: list(extend([slot], end)) for ray, (slot, _, end) in rays.items()}

    def can_share(end1, end2):
        needed = vector((end1, end2))[:3]
        return any(all(a >= b for a, b in zip(row, needed)) for row in full_rows)

    def options(ray1, ray2):
        result = set()
        for (one, end1), (two, end2) in product(lists[ray1], lists[ray2]):
            if not can_share(end1, end2):
                continue
            left, right = prefixes(one), prefixes(two)
            difference = primitive(subtract(left[-1], right[-1]))
            if any(difference) and not min(difference) < 0 < max(difference):
                continue
            impossible = any(
                # Simultaneous endpoints before the end would split the block.
                not any(prefix) or primitive(prefix) == difference
                for a in left[:-1]
                for b in right[:-1]
                for prefix in (subtract(a, b),)
            )
            if impossible:
                continue
            result.add(difference)
        return result

    # Cache only the 20 by 20 possible pairs of native directed starting rays.
    transitions = {(a, b): options(a, b) for a, b in product(rays, repeat=2)}
    relations = set()
    configurations = 0
    trivial_triples = 0
    corner_states = tuple((species, corner) for species in range(2) for corner in range(5))
    for triple in product(corner_states, repeat=3):
        angles = vector(words[species][corner] for species, corner in triple)[:3]
        if angles not in full_rows or sum(angles) != 3:
            continue
        for signs in product((-1, 1), repeat=3):
            sets = []
            for i, (species, corner) in enumerate(triple):
                other_species, other_corner = triple[(i+1) % 3]
                sets.append(transitions[(species, corner, signs[i]),
                                        (other_species, other_corner, -signs[(i+1) % 3])])
            if all(sets):
                configurations += 1
                if all((0,)*10 in subset for subset in sets):
                    trivial_triples += 1
                relations.update(set.union(*sets) - {(0,)*10})
    return configurations, trivial_triples, len(relations)


def profile(words, triple, fan):
    def canonical(word):
        return min(w[i:] + w[:i] for w in (word, word[::-1]) for i in range(5))

    choices = []
    for order in permutations(range(3)):
        renumber = {original: new for new, original in enumerate(order)}
        choices.append((tuple(triple[i] for i in order),
                        tuple(fan[i] for i in order),
                        tuple(sorted(canonical(tuple(renumber[i] for i in word))
                                     for word in words))))
    return min(choices)


def main():
    seen = set()
    profiles = Counter()
    for c in inventory["counts"](5):
        if min(c) == 0:
            continue
        for s in inventory["counts"](3):
            endpoints = inventory["segment"](c, s, 2)
            if not endpoints or (c, endpoints) in seen:
                continue
            seen.add((c, endpoints))
            persistent, _, _, _ = inventory["line_stars"](endpoints)
            target = tuple(Fraction(i, 3) for i in c)
            if not min(persistent) <= target <= max(persistent):
                continue
            words = sorted(inventory["supplement_free_words"](c, *endpoints))
            if not words:
                continue
            mid = inventory["interpolate"](*endpoints, Fraction(1, 2))
            fans = {y for y in inventory["half_fans_at"](mid)
                    if all(inventory["dot"](y, p) == 1 for p in endpoints)}
            assert len(fans) == 1
            fan = next(iter(fans))
            bound = inventory["short_bank_bound"](c, fans)
            doubled = tuple(2*i for i in fan)
            for pair in combinations_with_replacement(words, 2):
                profiles[profile(pair, s, fan)] += 1
                counts = templates(pair, fan, bound, {s, fan, doubled})
                print(c, endpoints, pair, counts)
    print('Angular port profiles and multiplicities:')
    for key, count in sorted(profiles.items()):
        print(key, count)


if __name__ == "__main__":
    main()
