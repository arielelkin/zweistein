"""Audit the reduced sweep records and crossed-annulus atlas geometry."""

from ast import literal_eval
from collections import Counter
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
from math import ceil
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CERTIFICATES = HERE.parent / "certificates"
spec = spec_from_file_location("glide_review", HERE / "three-angle-right-glide-strips.py")
glide = module_from_spec(spec)
spec.loader.exec_module(glide)


def statuses():
    expected = set()
    for line in (CERTIFICATES / "three-angle-right-flow-review.txt").read_text().splitlines():
        rank, profile, tail = line.split(" ", 2)
        alias_text, status = tail.rsplit(" ", 1)
        if rank != "2" or status != "sat":
            continue
        aliases = literal_eval(alias_text)
        flanks = tuple((5 * k + a, 5 * k + b) for k, word in enumerate(profile)
                       for a, b in {"0": ((0, 2), (1, 4)), "1": ((0, 3), (2, 4))}[word])
        if set(flanks).isdisjoint(aliases):
            expected.add((profile, aliases))
    for profile in ("00", "01", "11"):
        path = CERTIFICATES / f"three-angle-right-continuous-flow-{profile}.txt"
        for line in path.read_text().splitlines():
            match = re.fullmatch(r"\d+ (\(.+\)) unsat \d+", line)
            if match:
                expected.discard((profile, literal_eval(match[1])))
    lines = (CERTIFICATES / "three-angle-right-reduced-sweep.txt").read_text().splitlines()
    assert len(expected) == len(lines) - 1 == 78
    counts = Counter()
    for line in lines[:-1]:
        match = re.fullmatch(r"(00|01|11) (\(.+\)) (sat|unsat|unknown|iteration limit) (\d+)(?: timeout)?", line)
        assert match, line
        profile, aliases, status, step = match.groups()
        expected.remove((profile, literal_eval(aliases)))
        assert (int(step) == 10 if status == "iteration limit" else 0 <= int(step) < 10)
        counts[status] += 1
    assert not expected
    assert counts == literal_eval(lines[-1]) == {"unsat": 30, "sat": 43, "unknown": 4,
                                               "iteration limit": 1}
    print(counts)


def geometry():
    [record] = json.loads((CERTIFICATES / "three-angle-right-crossed-annulus-atlas.json").read_text(),
                          parse_float=F)
    assert record["id"] == "right-pentagon-mixed-crossed-annulus"
    assert record["kinds"] == [0, 1, 0, 1]
    basis = [tuple(map(F, v)) for v in record["basis"]]
    assert basis == [(F(-7, 16), F(-49, 16)), (F(329, 64), F(-47, 64))]
    faces = [[tuple(map(F, v)) for v in face] for face in record["faces"]]
    lengths = [(152, 92, 156, 35, 111), (156, 64, 152, 35, 83)]
    directions = [(25, 0), (7, 24), (-24, 7), (-20, -15), (0, -25)]
    for face, kind in zip(faces, record["kinds"], strict=True):
        native = [(F(0), F(0))]
        for length, direction in zip(lengths[kind], directions, strict=True):
            native.append(tuple(x + F(length, 1600)*d for x, d in zip(native[-1], direction)))
        assert native.pop() == native[0]
        for i, (a, b) in enumerate(glide.sides(native)):
            assert all(glide.cross(glide.sub(b, a), glide.sub(v, a)) > 0
                       for j, v in enumerate(native) if j not in (i, (i+1) % 5))
        for i, j in product(range(5), repeat=2):
            assert sum(x*x for x in glide.sub(face[i], face[j])) == sum(
                x*x for x in glide.sub(native[i], native[j]))
    det = glide.cross(*basis)
    assert sum(abs(glide.signed_area(face)) for face in faces) == abs(det) == F(8225, 512)
    lattice = [[(glide.cross(v, basis[1])/det, glide.cross(basis[0], v)/det)
                for v in face] for face in faces]
    lattice = [face if glide.signed_area(face) > 0 else face[::-1] for face in lattice]
    bounds = []
    for axis in (0, 1):
        coordinates = [v[axis] for face in lattice for v in face]
        bound = ceil(max(coordinates) - min(coordinates))
        bounds.append(range(-bound, bound + 1))
    checks = 0
    for i, p in enumerate(lattice):
        for j, q in enumerate(lattice):
            for m, n in product(*bounds):
                if i == j and m == n == 0:
                    continue
                overlap = [(x + m, y + n) for x, y in q]
                for a, b in glide.sides(p):
                    overlap = glide.clip(overlap, a, b)
                assert glide.signed_area(overlap) == 0, (i, j, m, n)
                checks += 1
    print("Exact crossed-annulus motif", checks, "overlap clips")


if __name__ == "__main__":
    statuses()
    geometry()
