"""Can the endpoint states of all successive side covers close around one tile?"""
from itertools import permutations
import json
from pathlib import Path
import runpy

from sage.all import AA

BASE = Path(__file__).resolve().parents[2]
side_gate = runpy.run_path(str(Path(__file__).with_name("arbitrary-overhang-side-cover-2026-12-01.py")))
helpers = side_gate["helpers"]


def meets(a, b, c, d):
    """Intersection of open intervals, with a collapsed interval denoting a point."""
    if a == b:
        return c < a < d if c != d else a == c
    if c == d:
        return a < c < b
    return max(a, c) < min(b, d)


def examine(polygons):
    words = [[helpers["_primitive"](z) for z in helpers["corner_angles"](p)] for p in polygons]
    types = sorted(set(words[0] + words[1]))
    together, at_split, overhang = side_gate["angle_relations"](types)
    compatible = set()
    for star in helpers["star_counts"](types):
        compatible.update(permutations((types[i] for i in star), 3))
    # If a flanking tile overruns the root vertex, its angle there is flat.
    # The root and the corner across its other side must share a half star.
    for a, b in at_split:
        compatible.update(((None, a, b), (b, a, None)))

    sides = []
    for polygon, word in zip(polygons, words):
        lengths = [factor*AA(radicand).sqrt() for factor, radicand in side_gate["side_lengths"](polygon)]
        sides.append(list(zip(lengths, word, word[1:] + word[:1])))
    return examine_sides(sides, together, at_split, overhang, compatible)


def examine_sides(sides, together, at_split, overhang, compatible, *, node_cap=None):
    '''Evaluate cyclic covers for exact lengths and precomputed angle relations.'''
    choices = {pose for group in sides for length, a, b in group
               for pose in ((length, a, b), (length, b, a))}

    nodes = 0

    def endpoint_options(host, left, right):
        nonlocal nodes
        result, stack, seen = set(), [], set()

        def advance(lo, hi, size, first, last):
            # The next edge starts in (lo, hi), or at lo if lo == hi.
            if (right, last) in together and meets(lo, hi, host-size, host-size):
                result.add((first, last))
            if right in overhang and meets(lo, hi, host-size, host):
                result.add((first, None))
            if meets(lo+size, hi+size, 0, host):
                stack.append((lo+size, hi+size, first, last))

        for size, x, y in choices:
            if left in overhang:
                advance(-size, 0, size, None, y)
            if (left, x) in together:
                advance(0, 0, size, x, y)
        while stack:
            state = stack.pop()
            if state in seen:
                continue
            seen.add(state)
            lo, hi, first, last = state
            for size, x, y in choices:
                if nodes == node_cap:
                    raise TimeoutError("cyclic side-cover node budget")
                nodes += 1
                if (last, x) in at_split:
                    advance(lo, hi, size, first, y)
        return result

    result = []
    for group in sides:
        options = [endpoint_options(*side) for side in group]
        states = options[0]
        for (_, angle, _), opts in zip(group[1:], options[1:]):
            states = {(start, end) for start, prev in states for tip, end in opts
                      if (prev, angle, tip) in compatible}
        result.append({"side_option_counts": list(map(len, options)),
                       "closing_endpoint_pairs": sum((end, group[0][1], start) in compatible
                                                     for start, end in states)})
    return result


if __name__ == "__main__":
    from research.discovery.smith_refinement_controls import _POSITIVES
    from research.discovery.smith_transfer_control import _POLYGONS
    survivor, = (c for c in helpers["frozen_pairs"]() if c["id"] == "free-0-2743")
    result = {survivor["id"]: examine(survivor["polygons"])}
    assert all(r["closing_endpoint_pairs"] == 0 for r in result[survivor["id"]])
    for name, polygons in [(r[0],r[1]) for r in _POSITIVES] + [("transfer", _POLYGONS)]:
        result[name] = examine(polygons)
        assert all(r["closing_endpoint_pairs"] > 0 for r in result[name])
    print(json.dumps(result, indent=2))
