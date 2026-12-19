"""Exact periodic certificate for two word-01022 glide strips."""

import argparse
from fractions import Fraction as F
from itertools import product
import json
from math import ceil, floor
from pathlib import Path


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def sub(a, b):
    return add(a, neg(b))


def scale(a, k):
    return tuple(k*x for x in a)


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def edges(poly):
    return [sub(b, a) for a, b in zip(poly, poly[1:]+poly[:1])]


def area(poly):
    return abs(sum(cross(a, b) for a, b in zip(poly, poly[1:]+poly[:1]))) / 2


def native(lengths):
    dirs = [(25, 0), (7, 24), (-24, 7), (-20, -15), (0, -25)]
    poly = [(F(0), F(0))]
    for n, d in zip(lengths, dirs):
        poly.append(add(poly[-1], scale(d, F(n, 1600))))
    assert poly.pop() == poly[0]
    for i, direction in enumerate(edges(poly)):
        for j, vertex in enumerate(poly):
            if j not in (i, (i+1) % len(poly)):
                assert cross(direction, sub(vertex, poly[i])) > 0
    return poly


def reflect(point):
    x, y = point
    return ((-24*x+7*y)/25, (7*x+24*y)/25)


def separated(poly, other):
    for d in edges(poly)+edges(other):
        a = [cross(d, x) for x in poly]
        b = [cross(d, x) for x in other]
        if max(a) <= min(b) or max(b) <= min(a):
            return True
    return False


def certificate():
    p = native((39, 23, 39, 10, 27))
    q = native((151, 7, 151, 10, 43))
    tp, tq = (neg(reflect(poly[2])) for poly in (p, q))
    h = (F(0), F(20, 64))
    right = add(add(tp, reflect(h)), tq)
    basis = [add(tp, reflect(tp)), sub(h, right)]
    assert basis[0] == add(tq, reflect(tq))
    ga = [add(reflect(a), tp) for a in p]
    gb = [add(reflect(b), tq) for b in q]
    faces = [p, ga, [sub(h, b) for b in q], [sub(h, b) for b in gb]]
    det = cross(*basis)
    assert det != 0
    assert sum(map(area, faces)) == abs(det)

    # Potential overlaps are limited by the bounding boxes in lattice coordinates.
    coordinates = [[(cross(x, basis[1])/det, cross(basis[0], x)/det)
                    for x in poly] for poly in faces]
    boxes = [[(min(col), max(col)) for col in zip(*poly)] for poly in coordinates]
    for i, j in product(range(len(faces)), repeat=2):
        ranges = [range(ceil(lo-hi_j), floor(hi-lo_j)+1)
                  for (lo, hi), (lo_j, hi_j) in zip(boxes[i], boxes[j])]
        for m, n in product(*ranges):
            if i == j and m == n == 0:
                continue
            shift = add(scale(basis[0], m), scale(basis[1], n))
            assert separated(faces[i], [add(x, shift) for x in faces[j]]), (i, j, m, n)
    return basis, faces


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", type=Path)
    args = parser.parse_args()
    basis, faces = certificate()
    print("basis", basis)
    print("area", sum(map(area, faces)))
    if args.atlas:
        record = {
            "id": "right-pentagon-mixed-glide-strips",
            "name": "Right pentagons in mixed glide strips",
            "group": "Pentagons",
            "doc": "research/lemmas/three-angle-right-glide-strips.md",
            "basis": [list(map(float, v)) for v in basis],
            "faces": [[list(map(float, v)) for v in poly] for poly in faces],
            "kinds": [0, 0, 1, 1],
            "details": "Two cyclic-word 01022 pentagons form separate glide strips with the same zigzag boundary, which match by half-turns. The exact four-face cell uses two tiles of each species.",
        }
        args.atlas.write_text(json.dumps([record], indent=2)+"\n")


if __name__ == "__main__":
    main()
