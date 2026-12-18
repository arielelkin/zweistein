"""Independent integer check and exact drawing data for two Sphinx tilings."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import argparse
import json
from pathlib import Path


P = ((0, 0), (3, 0), (2, 1), (1, 1), (0, 2))
TRAPEZOID = ((0, 0), (3, 0), (2, 1), (0, 1))
TRIANGLE = ((0, 1), (1, 1), (0, 2))
# (mirror, 60 degree rotations, oblique translation)
RULE = (((1, 2), (3, 0)), ((0, 4), (0, 4)),
        ((1, 5), (1, 2)), ((1, 2), (6, 0)))
ACTIONS = tuple(product(range(2), range(6)))
MOD2 = tuple(product(range(2), repeat=2))
OUTPUT = Path("research/certificates/sphinx-plane-examples-2026-12-18.json")


def zero_scale_maps(p, a):
    x, y = p
    if a[0]:
        x, y = y, x
    return ((x, y), (-y, x+y), (-x-y, x), (-x, -y), (y, -x-y), (x+y, -x))[a[1]]


def transform(points, a, offset):
    return tuple((x + offset[0], y + offset[1]) for x, y in (zero_scale_maps(p, a) for p in points))


def elementary_triangle(x, y, down):
    if down:
        return frozenset(((x, y+1), (x+1, y), (x+1, y+1)))
    return frozenset(((x, y), (x+1, y), (x, y+1)))


def base_atoms(n, piece):
    triangles = set()
    for x, y, down in product(range(3*n), range(2*n), (0, 1)):
        sx, sy = 3*x+1+down, 3*y+1+down
        low = sy < 3*n and sx+sy < 9*n
        high = sy > 3*n and sx+sy < 6*n
        if {"S": low or high, "A": low, "B": high}[piece]:
            triangles.add(elementary_triangle(x, y, down))
    return frozenset(triangles)


def move_atoms(atoms, a, offset):
    return frozenset(frozenset(transform(t, a, offset)) for t in atoms)


def verify_dissection():
    split_atoms = [base_atoms(1, piece) for piece in "AB"]
    assert list(map(len, split_atoms)) == [5, 1]
    assert split_atoms[0].isdisjoint(split_atoms[1])
    assert base_atoms(1, "S") == split_atoms[0] | split_atoms[1]
    children = [move_atoms(base_atoms(1, "S"), a, v) for a, v in RULE]
    assert all(len(c) == 6 for c in children)
    assert len(set.union(*(set(c) for c in children))) == 24
    assert set.union(*(set(c) for c in children)) == base_atoms(2, "S")


def orientation_composition(a, b):
    # F R = R^-1 F in our convention R^k F^m.
    return (a[0] + b[0]) % 2, (a[1] + (-1)**a[0] * b[1]) % 6


def verify_orientations():
    possible = {(0, 0)}
    counts = []
    for _ in range(4):
        possible = {orientation_composition(a, b) for a in possible for b, _ in RULE}
        counts.append(len(possible))
    assert counts == [3, 7, 11, 12]
    return counts


def verify_parser(split):
    pieces = {"A": TRAPEZOID, "B": TRIANGLE} if split else {"S": P}
    base = [(a, v, name) for a, v in RULE for name in pieces]
    table = defaultdict(set)
    cached_children = {}
    for parent_orientation in ACTIONS:
        for a, v, name in base:
            linear = orientation_composition(parent_orientation, a)
            child_offset = zero_scale_maps(v, parent_orientation)
            vertices = transform(pieces[name], linear, child_offset)
            x, y = min(vertices)
            even = 2*(x//2), 2*(y//2)
            tag = (name, tuple(sorted((u-x, w-y) for u, w in vertices)), (x % 2, y % 2))
            parent = (parent_orientation, tuple(-t for t in even))
            table[tag].add(parent)
            if parent not in cached_children:
                translations = ((linear, displacement) for linear, displacement in RULE)
                child_atoms = frozenset(
                    move_atoms(move_atoms(base_atoms(1, ch), k, t), *parent)
                    for k, t in translations for ch in pieces
                )
                assert len(child_atoms) == len(base)
                cached_children[parent] = child_atoms
    phase_shifts = [
        (u, w) for u, w in MOD2
        if all((name, shape, ((x+u) % 2, (y+w) % 2)) in table for name, shape, (x, y) in table)
    ]
    assert phase_shifts == [(0, 0)]
    collisions = Counter()
    for options in table.values():
        for other, parent in combinations(sorted(options), 2):
            a = cached_children[parent]
            b = cached_children[other]
            common = a & b
            a_only = frozenset().union(*(a-common))
            b_only = frozenset().union(*(b-common))
            count = len(a_only & b_only)
            assert count > 0
            collisions[count] += 1
    assert len(table) == (20 if split else 24)
    assert sum(collisions.values()) == (240 if split else 24)
    return {
        "states": len(table),
        "competing_parser_pairs_by_overlapping_atoms": dict(sorted(collisions.items())),
        "translation_phase_stabilizer_mod_2": phase_shifts,
    }


def verify_nest():
    # The second child gives the contraction G=(R^4 z+(0,4))/2.
    # Its inverse is H=2 R^2 z + (4,0). Concentric exhaustion follows
    # because the fixed point lies in the open triangular top of P.
    x, y = Fraction(4, 7), Fraction(8, 7)
    a, b = zero_scale_maps((x, y), (0, 4))
    assert (a/2, (b+4)/2) == (x, y)
    assert x > 0 and y > 1 and x+y < 2
    assert transform(((0, -4),), (0, 2), (0, 0)) == ((4, 0),)
    return {"fixed_point": ["4/7", "8/7"], "inverse_contraction": ((0, 2), (4, 0), 2)}


def exact_drawing(order):
    placements = [((0, 0), (0, 0))]
    for n in range(order):
        contribution = 2 ** (order - 1 - n)
        placements = [
            (orientation_composition(pa, ca), (px + contribution*cx, py + contribution*cy))
            for pa, (px, py) in placements
            for ca, cv in RULE
            for cx, cy in [zero_scale_maps(cv, pa)]
        ]
    outer_translation = (0, 0)
    for _ in range(order):
        x, y = zero_scale_maps(outer_translation, (0, 2))
        outer_translation = (2*x+4, 2*y)
    outer_rotation = (0, (2*order) % 6)

    def global_face(face, a, v):
        return transform(transform(face, a, v), outer_rotation, outer_translation)

    return {
        "order": order,
        "outer_sphinx": transform(tuple((2**order*x, 2**order*y) for x, y in P), outer_rotation, outer_translation),
        "source_sphinxes": [global_face(P, a, v) for a, v in placements],
        "triangle_trapezoid_faces": [
            {"species": name, "polygon": global_face(face, a, v)}
            for a, v in placements for name, face in (("A", TRAPEZOID), ("B", TRIANGLE))
        ],
    }


def escapes():
    # Half-turn about the midpoint of the right sloping edge in each case.
    # The two pieces cover precisely the named parallelogram of lattice atoms.
    results = {}
    for name, face, shift, w in (("A", TRAPEZOID, (5, 1), 5), ("B", TRIANGLE, (1, 3), 1)):
        atoms = base_atoms(1, name)
        partner = move_atoms(atoms, (0, 3), shift)
        y0 = 0 if name == "A" else 1
        frame_atoms = {elementary_triangle(x, y0, d) for x in range(w) for d in (0, 1)}
        assert atoms.isdisjoint(partner) and atoms | partner == frame_atoms
        results[name] = {"periods": ((w, 0), (0, 1)), "faces": (face, transform(face, (0, 3), shift))}
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    verify_dissection()
    data = {
        "basis": ["(1,0)", "(1/2,sqrt(3)/2)"],
        "source": P,
        "rule": RULE,
        "nest": verify_nest(),
        "orientations_by_level": verify_orientations(),
        "source_parser": verify_parser(False),
        "split_y_parser": verify_parser(True),
        "prototiles": {"A": TRAPEZOID, "B": TRIANGLE},
        "drawing": exact_drawing(4),
        "singleton_periods": escapes(),
    }
    serialized = json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        assert OUTPUT.read_text() == serialized
    else:
        OUTPUT.write_text(serialized)
    print("Sphinx and triangle–trapezoid parsers, plane nest, and singleton periods verified.")


if __name__ == "__main__":
    main()
