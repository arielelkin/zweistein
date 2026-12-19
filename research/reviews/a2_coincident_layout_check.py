"""Cross-check the frozen layouts by independently walking both outer paths."""
from fractions import Fraction
import json
from pathlib import Path
import sys

import z3

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "searches"))
from a2_coincident_rational import layouts
from a2_coincident import board, closed

MARKS = ("", "+", "-", "+-", "-+", "c")


def independent(codes, hits, p, q):
    boundary = "".join(("!" if hit else ".") + MARKS[code]
                       for code, hit in zip(codes, hits, strict=True))
    cuts = [i for i, incidence in enumerate(boundary) if incidence in "!+c"]
    assert len(cuts) == 2
    for start, finish in (cuts, cuts[::-1]):
        paths = []
        for left, right in ((start, finish), (finish, start)):
            count = (right - left) % len(boundary)
            shape = {4: p, 5: q}.get(count)
            if shape is None:
                break
            paths.append([(tuple((left + k) % len(boundary)
                                 for k in range(count + 1)), hand)
                          for hand in (shape, shape[::-1])])
        if len(paths) < 2:
            continue
        for indices_a, hand_a in paths[0]:
            for indices_b, hand_b in paths[1]:
                sectors = [z3.IntVal(0)] * len(boundary)
                for indices, hand in ((indices_a, hand_a), (indices_b, hand_b)):
                    for k, angle in zip(indices, hand, strict=True):
                        sectors[k] += angle
                junctions, arcs = [], []
                for mark, angle in zip(boundary, sectors, strict=True):
                    if mark in ".!":
                        junctions.append(angle)
                        arcs.append([])
                    else:
                        arcs[-1].append(2 - angle if mark == "+" else angle)
                yield junctions, arcs


def normalized(options):
    def flatten(sectors, arcs):
        return tuple(z3.simplify(angle, sort_sums=True).sexpr()
                     for angle in sectors + sum(arcs, []))
    return {flatten(sectors, arcs) for sectors, arcs in options}


def main():
    data = json.loads((ROOT / "certificates/a2-coincident-incidence.json").read_text())
    p = tuple(z3.Real(f"p{k}") for k in range(5))
    q = tuple(z3.Real(f"q{k}") for k in range(6))
    for i, (codes, hits) in data["faces"].items():
        a = normalized(independent(codes, hits, p, q))
        b = normalized(layouts(len(codes), tuple(codes + hits), p, q))
        assert a == b and a
        print(i, len(a))
    sharp_threshold(data)


def sharp_threshold(data):
    faces = (1, 2, 4, 13, 14, 18)
    indices = (1, 1, 0, 2, 2, 1)
    cells = board(data["depth"])
    star = closed(data["depth"])[3]
    words = (
        "5/6 1/3 1/3 1 1/2 1/2 1 5/6 5/6 1/3 1/2",
        "1501/1800 151/450 299/900 299/300 301/600 "
        "449/900 1799/1800 749/900 1499/1800 299/900 227/450",
    )
    for k, word in enumerate(words):
        angles = tuple(map(Fraction, word.split()))
        p, q = angles[:5], angles[5:]
        assert sum(p) == 3 and sum(q) == 4
        if k == 0:
            assert min(angles) == Fraction(1, 3) and max(angles) == 1
        else:
            assert min(angles) > 0 and max(angles) < 1
        states = {}
        for i, index in zip(faces, indices, strict=True):
            codes, hits = data["faces"][str(i)]
            states[i] = list(layouts(len(codes), tuple(codes + hits), p, q))[index]
        assert sum(states[i][0][j] for i, j in star) == 2
        for i in faces:
            for j, neighbor in enumerate(cells[i][1]):
                if neighbor not in states or neighbor <= i:
                    continue
                mate = cells[neighbor][1].index(i)
                code = data["faces"][str(i)][0][j]
                for x, y in zip(states[i][1][j], reversed(states[neighbor][1][mate]), strict=True):
                    assert (x + y == 2 if code == 5 else x == y)
    print("sharp lower angle threshold verified")


if __name__ == "__main__":
    main()
