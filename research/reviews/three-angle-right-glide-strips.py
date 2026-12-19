"""Independent retained-status count and rational polygon clipping check."""

from ast import literal_eval
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import ceil
from pathlib import Path
import re

RESEARCH = Path(__file__).resolve().parents[1]
CERTIFICATES = RESEARCH / "certificates"


def status_counts():
    signatures = {p: set() for p in ("00", "01", "11")}
    for line in (CERTIFICATES / "three-angle-right-flow-review.txt").read_text().splitlines():
        rank, profile, tail = line.split(" ", 2)
        aliases, status = tail.rsplit(" ", 1)
        if rank == "2" and status == "sat":
            signature = literal_eval(aliases)
            assert signature not in signatures[profile]
            signatures[profile].add(signature)
    eliminated = Counter()
    retained = Counter()
    flank_pairs = {"0": ((0, 2), (1, 4)), "1": ((0, 3), (2, 4))}
    for profile, expected in signatures.items():
        statuses = {}
        for line in (CERTIFICATES / f"three-angle-right-continuous-flow-{profile}.txt").read_text().splitlines():
            if not line.startswith(profile + " ("):
                continue
            match = re.fullmatch(r"(\d\d) (.+?) (unsat|sat|unknown|iteration limit|solver error) (-?\d+)", line)
            assert match, line
            _, aliases, status, _ = match.groups()
            signature = literal_eval(aliases)
            assert statuses.setdefault(signature, status) == status
        assert statuses.keys() == expected
        print(profile, Counter(statuses.values()))
        for signature, status in statuses.items():
            singleton = any(
                (5 * species + a, 5 * species + b) in signature
                for species, word in enumerate(profile)
                for a, b in flank_pairs[word]
            )
            eliminated[(status == "unsat", singleton)] += 1
            if status != "unsat" and not singleton:
                retained[status] += 1
    assert eliminated == {(True, True): 6, (True, False): 9,
                          (False, True): 31, (False, False): 78}
    assert retained["sat"] == 9
    print("intersection counts", eliminated, "retained", retained)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def sides(poly):
    return zip(poly, poly[1:] + poly[:1])


def signed_area(poly):
    return sum(cross(a, b) for a, b in sides(poly)) / 2


def clip(poly, a, b):
    direction = sub(b, a)
    result = []
    for u, v in sides(poly):
        du, dv = (cross(direction, sub(x, a)) for x in (u, v))
        if (du < 0 < dv) or (dv < 0 < du):
            result.append(tuple((du * y - dv * x) / (du - dv) for x, y in zip(u, v)))
        if dv >= 0:
            result.append(v)
    return result


def geometry():
    [atlas] = json.loads((CERTIFICATES / "three-angle-right-glide-strips-atlas.json").read_text(),
                         parse_float=F)
    assert atlas["id"] == "right-pentagon-mixed-glide-strips"
    assert atlas["kinds"] == [0, 0, 1, 1]
    basis = [tuple(map(F, v)) for v in atlas["basis"]]
    assert basis == [(F(-1, 8), F(-7, 8)), (F(-47, 16), F(21, 16))]
    faces = [[tuple(map(F, v)) for v in face] for face in atlas["faces"]]
    expected = [(39, 23, 39, 10, 27), (151, 7, 151, 10, 43)]
    native_dirs = [(25, 0), (7, 24), (-24, 7), (-20, -15), (0, -25)]
    for face, kind in zip(faces, atlas["kinds"]):
        def distance(u, v):
            x, y = sub(u, v)
            return x*x + y*y
        native = [(F(0), F(0))]
        for length, direction in zip(expected[kind], native_dirs):
            native.append(tuple(x + F(length, 1600)*d for x, d in zip(native[-1], direction)))
        assert native.pop() == native[0]
        assert all(distance(face[i], face[j]) == distance(native[i], native[j])
                   for i, j in product(range(5), repeat=2))
    faces = [face if signed_area(face) > 0 else face[::-1] for face in faces]
    det = cross(*basis)
    assert sum(map(signed_area, faces)) == abs(det) == F(175, 64)
    lattice = [[(cross(v, basis[1]) / det, cross(basis[0], v) / det) for v in face]
               for face in faces]
    bounds = []
    for axis in (0, 1):
        coordinates = [v[axis] for face in lattice for v in face]
        bound = ceil(max(coordinates) - min(coordinates))
        bounds.append(range(-bound, bound + 1))
    for i, p in enumerate(lattice):
        for j, q in enumerate(lattice):
            for m, n in product(*bounds):
                if i == j and m == n == 0:
                    continue
                overlap = [(x + m, y + n) for x, y in q]
                for a, b in sides(p):
                    overlap = clip(overlap, a, b)
                assert signed_area(overlap) == 0, (i, j, m, n)
    print("atlas motif exact area and clipping verified")


if __name__ == "__main__":
    status_counts()
    geometry()
