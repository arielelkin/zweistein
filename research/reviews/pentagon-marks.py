"""Endpoint check for the marked-corner pentagon theorem. No producer imports."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import runpy
import sys
import z3

here = Path(__file__).resolve().parent
six = runpy.run_path(str(here / "pentagons-six-lengths.py"))
move, cycles = six["move"], six["cycles"]


def domain():
    # Introduce letters in order of first use. Discard all encodings in
    # the orbit when taking its least element.
    todo = {""}
    for _ in range(10):
        todo = {w + str(i) for w in todo for i in range(min(5, 1 + len(set(w))))}
    todo = {w for w in todo if len(set(w)) == 5}
    assert len(todo) == 42525
    residual = set()
    for w in sorted(todo):
        if w not in todo:
            continue
        for p, q in product(cycles(0), cycles(5)):
            for r in (p+q, q+p):
                labels = {}
                todo.discard("".join(labels.setdefault(w[i], str(len(labels))) for i in r))
        if six["unresolved"](w) and min(len(set(w[:5])), len(set(w[5:]))) < 5:
            residual.add(w)
    assert not todo and len(residual) == 313
    for w in sorted(residual):
        marks = []
        for m in product(range(5), range(5, 10)):
            edges = {frozenset((w[i], w[move(i, -1)])) for i in range(10) if i not in m}
            if all(len(e) == 2 for e in edges) and not any(
                    all(frozenset(e) in edges for e in combinations(t, 2))
                    for t in combinations("01234", 3)):
                marks.append(m)
        if marks:
            yield w, marks


def links(w, marks):
    # A flag identifies one endpoint of a side. XOR 1 changes endpoints.
    # Record the neighboring flag at each flag of a central corner.
    paths = [()]
    for size in range(1, 5):
        paths = [t + ((a, b),) for t in paths for i in range(10)
                 for a, b in ((2*i, 2*move(i, -1)+1), (2*move(i, -1)+1, 2*i))
                 if not t or w[t[-1][1]//2] == w[a//2]]
        if size < 3:
            continue
        for t in paths:
            if w[t[0][0]//2] != w[t[-1][1]//2]:
                continue
            row = []
            for k, (a, b) in enumerate(t):
                partners = {a: t[k-1][1], b: t[(k+1)%size][0]}
                i = (a if a % 2 == 0 else b)//2
                row.append((i, partners[2*move(i, -1)+1] ^ 1, partners[2*i]))
            counts = Counter(i for i, _, _ in row)
            if any(counts[a]+counts[b] != 4-size for a, b in marks):
                continue
            if any(v == 2 and counts[move(i)] == 2 for i, v in counts.items()):
                continue
            rays = tuple(sorted(tuple(sorted((t[j-1][1], a))) for j, (a, _) in enumerate(t)))
            yield tuple(sorted(row)), rays


def opposite(r):
    return tuple(sorted(i ^ 1 for i in r))


def checked_links(w, marks):
    rows = set(links(w, marks))
    while rows:
        supply = {r for _, rays in rows for r in rays}
        kept = {(p, rr) for p, rr in rows if all(opposite(r) in supply for r in rr)}
        if kept == rows:
            break
        rows = kept
    return rows if len({i for p, _ in rows for i, _, _ in p}) == 10 else set()


def check(w, marks, record):
    rows = checked_links(w, marks)
    if not rows:
        assert record == {"status": "empty", "coronas": 0, "cells": []}
        return
    assert record["status"] == "ok"
    s = z3.SolverFor("QF_LRA")
    a = [z3.Real(f"a{i}") for i in range(10)]
    for x in a:
        s.add(0 < x, x < 1)
    for base in (0, 5):
        s.add(sum(a[base:base+5]) == 3)
        for p in cycles(base):
            x, y, z, t, u = (a[i] for i in p)
            A, B, C, D, E = (w[i if p[1] == move(p[0]) else move(i, -1)] for i in p)
            s.add(x+y+z != 2)
            if C == E:
                s.add(x+y+t != 2)
            if A == E and B != D:
                s.add(z3.Or(y != u, z != t))
    m = z3.Real("m")
    s.add(m > 0)
    trans, totals, rays = (defaultdict(list) for _ in range(3))
    for k, (row, rr) in enumerate(sorted(rows)):
        v = z3.Real(f"v{k}")
        s.add(v >= 0, z3.Or(v == 0, sum(a[i] for i, _, _ in row) == 2))
        for tr in row:
            totals[tr[0]].append(v)
            trans[tr].append(v)
        for r in rr:
            rays[r].append(v)
    for i in range(10):
        s.add(sum(totals[i]) == (1 if i < 5 else m))
    for r in rays:
        s.add(sum(rays[r]) == sum(rays[opposite(r)]))
    if record["coronas"]:
        through = defaultdict(list)
        count = 0
        for base in (0, 5):
            # A tile chooses a neighboring endpoint flag at each side start.
            options = [{v for j, _, v in trans if i == j} for i in range(base, base+5)]
            for p in product(*map(sorted, options)):
                tile = [(base+k, p[k-1], p[k]) for k in range(5)]
                if all(t in trans for t in tile):
                    weight = z3.Real(f"tile{count}")
                    count += 1
                    s.add(weight >= 0)
                    for t in tile:
                        through[t].append(weight)
        assert count == record["coronas"], (w, count)
        for t in trans:
            s.add(sum(through[t]) == sum(trans[t]))
    for faces, mates in record["cells"]:
        s.add(z3.Or([sum(a[i] for i in vertex) != 2
                     for vertex in six["cell"](w, faces, mates)]))
    verdict = s.check()
    assert verdict == z3.unsat, (w, verdict)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    data = json.loads((here.parent / "certificates" / "pentagon-marks.json").read_text())
    inputs = dict(domain())
    assert inputs.keys() == data.keys() and len(data) == 154
    print(sys.version.split()[0], z3.get_version_string(), len(data))
    print(Counter((r["status"], bool(r["cells"])) for r in data.values()))
    print(Counter(len(f) for r in data.values() for f, m in r["cells"]))
    print([(w, r["coronas"]) for w, r in sorted(data.items()) if r["coronas"]])
    for w, marks in inputs.items():
        check(w, marks, data[w])
    print("All early deletions verified and remaining systems UNSAT")
