"""Independently check the unit census terminal exclusions and last seven gluings."""
from base64 import b64decode
from functools import lru_cache
import json
from pathlib import Path

from sage.all import QQ, RealIntervalField
from ppl import C_Polyhedron, Variable

ROOT = Path(__file__).resolve().parents[1] / "certificates"
R = RealIntervalField(90)
RAD = R.pi() / 3
Y = [Variable(i) for i in range(12)]


@lru_cache(maxsize=50000)
def direction(t):
    x = RAD * t
    return x.cos(), x.sin()


def turned(v):
    headings = [QQ.zero()]
    for y in v[1:]:
        headings.append(headings[-1] + (3 - y) / 2)
    shift = sum(headings) / len(v)
    return tuple(h - shift for h in headings)


def separated(face):
    # Complex sums at exact rational turns with a common per-vertex
    # remainder bound valid for both real and imaginary parts.
    headings = list(map(turned, face))
    center = [(max(a) + min(a)) / 2 for a in zip(*headings)]
    coordinates = []
    for row in headings:
        error = RAD**2 * sum((a - b)**2 for a, b in zip(row, center)) / 2
        pad = R(-1, 1) * error
        coordinates.append([sum(xs) + pad for xs in zip(*map(direction, row))])
    return any(all(a > 0 for a in axis) or all(a < 0 for a in axis)
               for axis in zip(*coordinates))


def excludes(poly, depth):
    generators = list(poly.minimized_generators())
    if not generators:
        return True
    assert all(g.is_point() for g in generators)
    vertices = [tuple(QQ(x) / QQ(g.divisor()) for x in g.coefficients())
                for g in generators]
    widths = []
    for i, column in enumerate(zip(*vertices)):
        a, b = min(column), max(column)
        if b == 0:
            return True
        widths.append((b - a, i, (a + b) / 2))
    if separated(v[:5] for v in vertices) or separated(v[5:] for v in vertices):
        return True
    width, i, mid = max(widths)
    if depth == 0 or width == 0:
        return False
    lhs = Y[i] * int(mid.denominator()) - int(mid.numerator())
    for constraint in (lhs <= 0, lhs >= 0):
        child = C_Polyhedron(poly)
        child.add_constraint(constraint)
        if not excludes(child, depth - 1):
            return False
    return True


def check_gluing(word, allowed):
    signs, data = word.split(".")
    mate = b64decode(data, validate=True)
    corners, successor = [], []
    assert len(signs) in (8, 16)
    for i, sign in enumerate(signs):
        start, size = (0, 5) if i < len(signs) // 2 else (5, 7)
        offset = len(corners)
        step = {"+": 1, "-": -1}[sign]
        for j in range(size):
            corners.append(start + (step * j) % size)
            successor.append(offset + (j + 1) % size)
    assert len(mate) == len(corners)
    assert all(i != j and mate[j] == i for i, j in enumerate(mate))
    orbit = {0}
    while True:
        enlarged = orbit | {mate[i] for i in orbit} | {successor[i] for i in orbit}
        if enlarged == orbit:
            break
        orbit = enlarged
    assert len(orbit) == len(corners)
    link = [successor[j] for j in mate]
    for i, j in enumerate(link):
        k = link[j]
        assert len({i, j, k}) == 3 and link[k] == i
        assert tuple(sorted(corners[t] for t in (i, j, k))) in allowed


def run():
    extra = json.loads((ROOT / "unit-census-extra.json").read_text())
    assert len(extra) == 7
    excluded = 0
    for k in range(5, 13):
        for d in (3, 4):
            path = ROOT / f"unit-terminal-{k}-{d}.json"
            for word in json.loads(path.read_text())[1]:
                triples = {tuple(int(c, 16) for c in t) for t in word.split()}
                if word in extra:
                    check_gluing(extra.pop(word), triples)
                    continue
                poly = C_Polyhedron(12)
                for x in Y:
                    poly.add_constraint(x >= 0)
                for i, j, h in triples:
                    poly.add_constraint(Y[i] + Y[j] + Y[h] == 3)
                poly.add_constraint(sum(Y[:5]) == 3)
                assert excludes(poly, 20), word
                excluded += 1
        print(k, excluded, len(extra), flush=True)
    assert excluded == 1423 and not extra


if __name__ == "__main__":
    run()
