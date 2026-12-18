"""Finite exact sample of the crossing-stripe construction, with atlas export."""
from collections import Counter
import json
from math import isqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
DOC = "research/searches/golden-stripe-hexagons.md"
SLUG = "golden-stripe-hexagons"


def p(i):
    # For negative i use floor(-x) = -1-floor(x) for irrational x.
    return -1-p(-i) if i < 0 else (isqrt(5*i*i)-i)//2


def bit(i):
    return p(i+1)-p(i)


def k(i, j):
    return p(i*(j+p(j)))


def f(i, j):
    return 2 + p(i)*(1+bit(j)) - k(i, j+1) + k(i, j)


def g(i, j):
    return 1 - j + k(i+1, j) - k(i, j)


def carry(i, j):
    return p(i-j) - p(i) + p(j)


def x(i, j):
    return 10*i - p(i) - 3*j + f(i, j)


def y(i, j):
    return 10*j - 3*i + g(i, j)


def face(i, j):
    left, right = x(i, j), x(i+1, j)
    bottom, top = y(i, j), y(i, j+1)
    return [(x(i, j-1), bottom), (right, bottom), (right, y(i+1, j+1)),
            (x(i+1, j+1), top), (left, top), (left, y(i-1, j))]


def signature(poly):
    # Cyclic squared-distance matrix up to both hands.
    def word(t):
        return tuple((a-c)**2 + (b-d)**2 for a, b in t for c, d in t)
    return min(word(t[k:]+t[:k]) for t in (poly, poly[::-1]) for k in range(6))


def verify(i, j):
    a, b = bit(i), bit(j)
    assert a in (0, 1) and b in (0, 1)
    assert f(i, j) in (0, 1, 2) and g(i, j) in (0, 1) and carry(i, j) in (-1, 0)
    assert carry(i+1, j+1)-carry(i, j) == b-a
    assert f(i+1, j)-f(i, j)+g(i, j+1)-g(i, j) == a*b+a-1
    poly = face(i, j)
    neighbors = [(0,-1), (1,0), (1,1), (0,1), (-1,0), (-1,-1)]
    for side, (di, dj) in enumerate(neighbors):
        u, v = poly[side], poly[(side+1)%6]
        other = face(i+di, j+dj)
        assert v == other[(side+3)%6] and u == other[(side+4)%6]
        assert all((v[0]-u[0])*(z[1]-u[1]) > (v[1]-u[1])*(z[0]-u[0])
                   for z in poly if z not in (u, v))
    assert sum(max(axis)-min(axis) for axis in zip(*poly)) == 19+a*b
    return poly


def run():
    sample = [(i, j) for j in range(-10, 10) for i in range(-10, 10)]
    faces = [verify(i, j) for i, j in sample]
    kinds = [bit(i)*bit(j) for i, j in sample]
    counts = Counter(map(signature, faces))
    print(len(faces), "cells,", len(counts), "shapes,", Counter(kinds), "by total span")
    record = dict(id=SLUG, date="2026-12-18", name="Two crossing golden stripes",
        mechanism="Coupled spacings", status="retired", evidence="exact",
        caption=f"No translation survives. The two colors hide {len(counts)} distinct shapes in this patch.",
        summary="Can two crossing sequences force an irrational spacing in both directions while making only two shapes?",
        outcome="Bounded shifts of the seams give a plane tiling without a translation. The two span groups cannot reduce to two shapes for any allowed choice of shifts in this construction.",
        diversity=f"{len(counts)} shapes in the displayed 400 cells, counting reflections together. This is a sample count.",
        symmetry="Every translation would repeat at least one of two sequences with irrational frequency.",
        related=SLUG,
        sources=[dict(label="Construction and obstruction", path=DOC),
                 dict(label="Exact sample check", path="research/searches/golden_stripe_hexagons.py")],
        patches=[dict(name="Crossing stripes", faces=faces, kinds=kinds,
                      legend=["Total span 19", "Total span 20"],
                      note="Color records width plus height. A crossing of two marked lines has the larger total.")])
    path = ROOT/"atlas/experiments/catalog/golden-stripe-hexagons.json"
    output = json.dumps([record], ensure_ascii=False, separators=(",", ":")) + "\n"
    if "--write" in sys.argv:
        path.write_text(output)
    else:
        assert path.read_text() == output


if __name__ == "__main__":
    run()
