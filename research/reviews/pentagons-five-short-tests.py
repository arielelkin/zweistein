"""Small independent checks for direct cuts. Also checks geometry in projections."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import gzip
import json
import runpy

import z3

here = Path(__file__).resolve().parent
flags = runpy.run_path(str(here / "pentagons-five-short.py"))
sparse = runpy.run_path(str(here / "sparse-tori.py"))
cell, move = flags["cell"], flags["move"]


def geometry(w, row, cells):
    s = z3.SolverFor("QF_LRA")
    # Three positive sectors at each vertex, split by its two diagonals.
    sectors = [[z3.FreshReal() for _ in range(3)] for i in range(10)]
    a = [sum(t) for t in sectors]
    for i, t in enumerate(sectors):
        s.add([x > 0 for x in t])
        s.add(a[i] < 1, a[i]+a[move(i)] != 1)
    sides = {j: z3.FreshReal() for j in set(w)}
    s.add(z3.Distinct(list(sides.values())))
    length = {frozenset((i, move(i))): sides[j] for i, j in enumerate(w)}
    length.update({frozenset((i, move(i, 2))): z3.FreshReal() for i in range(10)})
    s.add([x > 0 for x in length.values()])

    def order(x, y, u, v):
        s.add(z3.Or(z3.And(x < y, u < v), z3.And(x > y, u > v), z3.And(x == y, u == v)))

    sas = defaultdict(list)
    for b in (0, 5):
        s.add(sum(a[b:b+5]) == 3)
        for t in combinations(range(b, b+5), 3):
            triangle = []
            for i in t:
                j, k = sorted((p-i) % 5 for p in t if i != p)
                ang = sum(sectors[i][j-1:k-1])
                opp = length[frozenset(t)-{i}]
                x, y = [length[frozenset((i, p))] for p in t if p != i]
                s.add(x+y > opp)
                sas[tuple(sorted((x.get_id(), y.get_id())))].append((ang, opp))
                triangle.append((ang, opp))
            s.add(sum(v for v, l in triangle) == 1)
            for (x, u), (y, v) in combinations(triangle, 2):
                order(x, y, u, v)
    for tris in sas.values():
        for (x, u), (y, v) in combinations(tris, 2):
            order(x, y, u, v)
    for t in row:
        s.add(sum(a[i] for i in t) == 2)
    for f, m in cells:
        s.add(z3.Or([sum(a[i] for i in t) != 2 for t in cell(w, f, m)]))
    assert s.check() == z3.unsat


def flow(w, low):
    rows, group = flags["counts"](w, low)
    variables = {name: z3.FreshReal() for eq, strict, row in rows for name, k in row if name}
    variables[""] = z3.RealVal(1)
    s = z3.SolverFor("QF_LRA")
    s.add([v >= 0 for v in variables.values()])
    for eq, strict, row in rows:
        lhs = sum(variables[name]*k for name, k in row)
        s.add(lhs == 0 if eq else lhs > 0 if strict else lhs >= 0)
    s.add(z3.Or(variables["high"] > 0, sum(variables["h%d" % i] for i in range(10)) == 0))
    return s, {t: sum(variables[v] for v in vs) for t, vs in group.items()}


def endpoint(w, low, missing, target):
    ts = {tuple(flags["sector"](*v) for v in t) for t in low}
    ts.update((i, j) for i, j in combinations_with_replacement(range(20), 2)
              if w[i//2] == w[j//2])
    decode = {sparse["signed"](t): t for t in ts}
    assert len(ts) == len(decode)
    remove = {decode[tuple(map(tuple, t))] for t in missing}
    assert decode[tuple(map(tuple, target))] not in sparse["survive"](ts - remove)


def audit():
    data = json.loads(gzip.decompress((here.parent / "certificates" /
                                     "pentagon-five-short.json.gz").read_bytes()))
    tests = defaultdict(int)
    for w, entry in sorted(data.items()):
        cuts = [c for c in entry.get("project", []) + entry.get("cuts", [])
                if c[0] != "sub" and len(c) < 4]
        if not cuts:
            continue
        low = flags["links"](w, (3, 4))
        s = None
        for kind, row, *rest in cuts:
            if kind in ("g", "gmap"):
                geometry(w, row, entry["maps"] if kind == "gmap" else [])
            elif kind in ("cl", "ang"):
                if s is None:
                    s, groups = flow(w, low)
                absent = set(map(tuple, row))
                s.push()
                s.add([v == 0 for t, v in groups.items() if t in absent])
                if rest and rest[0]:
                    s.add(sum(groups[tuple(t)] for t in rest[0]) > 0)
                assert s.check() == z3.unsat
                s.pop()
            else:
                assert kind == "f"
                endpoint(w, low, row, rest[0])
            tests[kind] += 1
    print(sorted(tests.items()))


if __name__ == "__main__":
    assert __debug__
    audit()
