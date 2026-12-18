"""Necessary native-side covers, including arbitrary continuous endpoint overhangs."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import json
import runpy

helpers = runpy.run_path(str(Path(__file__).with_name("corner-charge-mixed-candidates-2026-12-01.py")))


def side_lengths(polygon):
    lengths = []
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        squared = sum((x - y)**2 for x, y in zip(a, b))
        factor = max(i for i in range(1, isqrt(squared) + 1) if squared % (i*i) == 0)
        lengths.append((factor, squared // (factor*factor)))
    return lengths


@lru_cache(None)
def compare(left, right):
    """Compare sums of lengths k sqrt(r) for squarefree r, using exact intervals."""
    coefficients = Counter()
    for k, r in left:
        coefficients[r] += k
    for k, r in right:
        coefficients[r] -= k
    if not any(coefficients.values()):
        return 0
    # Distinct squarefree radicals (including 1) are linearly independent over Q.
    precision = 20
    while True:
        scale = 1 << precision
        low = high = 0
        for r, k in coefficients.items():
            n = r * scale**2
            floor = isqrt(n)
            ceiling = floor + (floor*floor != n)
            low += min(k*floor, k*ceiling)
            high += max(k*floor, k*ceiling)
        if low > 0:
            return 1
        if high < 0:
            return -1
        precision *= 2


def angle_relations(types, stars=None):
    together, at_split, can_overhang = set(), set(), set()
    for star in helpers["star_counts"](types) if stars is None else stars:
        phase = (1, 0)
        for i in star:
            phase = helpers["_primitive"](helpers["multiply_angles"](phase, types[i]))
        half = phase[0] < 0
        if half:
            can_overhang.update(types[i] for i in star)
        # Different positions, permitting two occurrences of the same angle.
        for i, j in product(range(len(star)), repeat=2):
            if i != j:
                pair = types[star[i]], types[star[j]]
                together.add(pair)
                if half:
                    at_split.add(pair)
    return together, at_split, can_overhang


def examine(candidate):
    words = [[helpers["_primitive"](z) for z in helpers["corner_angles"](p)]
             for p in candidate["polygons"]]
    together, at_split, can_overhang = angle_relations(sorted(set(words[0] + words[1])))
    sides = [list(zip(side_lengths(p), w, w[1:] + w[:1])) for p, w in zip(candidate["polygons"], words)]
    return examine_sides(sides, together, at_split, can_overhang)


def examine_sides(sides, together, at_split, can_overhang, *, node_cap=None):
    """Length pairs k*sqrt(r) must use a common unit and squarefree r."""
    edges = {orientation for group in sides for length, a, b in group
             for orientation in ((length, a, b), (length, b, a))}

    nodes = 0

    def count_node():
        nonlocal nodes
        if nodes == node_cap:
            raise TimeoutError("arbitrary overhang node budget")
        nodes += 1

    def possible(length, root_start, root_end):
        target = (length,)

        @lru_cache(None)
        def continue_chain(previous_end, interior, leading, left_partial):
            for last, start, end in edges:
                count_node()
                if (previous_end, start) not in at_split:
                    continue
                for right_partial in (False, True):
                    if right_partial and root_end not in can_overhang:
                        continue
                    if not right_partial and (root_end, end) not in together:
                        continue
                    minimum = interior + (() if left_partial else (leading,)) + (() if right_partial else (last,))
                    maximum = interior + (leading, last)
                    if left_partial or right_partial:
                        if compare(minimum, target) < 0 and compare(maximum, target) > 0:
                            return True
                    elif compare(maximum, target) == 0:
                        return True
                # Extend by treating this last edge as fully covered and internal.
                extended = tuple(sorted(interior + (last,)))
                if compare(extended + (() if left_partial else (leading,)), target) < 0:
                    if continue_chain(end, extended, leading, left_partial):
                        return True
            return False

        for leading, start, end in edges:
            count_node()
            for left_partial in (False, True):
                if left_partial and root_start not in can_overhang:
                    continue
                if not left_partial and (root_start, start) not in together:
                    continue
                for right_partial in (False, True):
                    if right_partial and root_end not in can_overhang:
                        continue
                    if not right_partial and (root_end, end) not in together:
                        continue
                    if compare((leading,), target) == int(left_partial or right_partial):
                        return True
                if left_partial or compare((leading,), target) < 0:
                    if continue_chain(end, (), leading, left_partial):
                        return True
        return False

    return [[i for i, side in enumerate(group) if not possible(*side)] for group in sides]


if __name__ == "__main__":
    print(json.dumps({row["id"]: examine(row) for row in helpers["frozen_pairs"]()}, indent=2))
