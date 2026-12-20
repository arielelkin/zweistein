"""Exact link-frequency verifier for two reflection-symmetric equilateral hexagons."""
import json
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

import z3

from hexall import gluing, shift


def mirror(mode, cells):
    a = z3.Reals('a0 a1 a2 a3 a4 a5 b0 b1 b2 b3 b4 b5')
    s = z3.Solver()
    s.set('smt.arith.solver', 2)
    for k, b in zip(mode, (0, 6)):
        e, o = a[b:b+6:2], [a[b+i] for i in (3, 5, 1)]
        T = sum(e)/2
        s.add(T > 0, sum(e) + sum(o) == 0)
        for i in range(3):
            s.add(T < e[i]-o[i], e[i]-o[i] < 2*T)
        for i in range(2):
            if k == i+1:
                s.add(e[i] == e[i+1], o[i] == o[i+1])
            else:
                s.add(e[i] > e[i+1], e[i]-e[i+1] < o[i]-o[i+1])
        for t in combinations(range(b, b+6), 3):
            s.add(sum(a[i] for i in t) != 0)
    if mode[0] == mode[1]:
        s.add(sum(a[:6:2]) >= sum(a[6::2]))
    for cell in cells:
        triples = gluing((0,)*12, *cell)
        s.add(z3.Or([sum(a[i] for i in t) != 0 for t in triples]))

    x = z3.Real('m')
    s.add(x > 0)
    valid = {}
    rays, corners = defaultdict(list), defaultdict(list)
    for t in combinations_with_replacement(range(12), 3):
        q = sum(a[i] for i in t) == 0
        s.push()
        s.add(q)
        if s.check() != z3.unsat:
            valid[t] = q
        s.pop()

    # With all faces positive, retain orientation and quotient by rotations only.
    count = 0
    for t in product(range(12), repeat=3):
        if t != min(t, t[1:]+t[:1], t[2:]+t[:2]):
            continue
        row = tuple(sorted(t))
        if row not in valid:
            continue
        v = z3.Real(f'v{count}')
        count += 1
        s.add(v >= 0, z3.Implies(v > 0, valid[row]))
        for i, j in zip(t, t[1:]+t[:1]):
            rays[i, j].append(v)
            corners[i].append(v)
    for i in range(12):
        s.add(sum(corners[i]) == (1 if i < 6 else x))
    for i, j in list(rays):
        s.add(sum(rays[i, j]) == sum(rays[shift(j, -1), shift(i, 1)]))
    assert s.check() == z3.unsat
    print(mode, count, len(cells), 'unsat', flush=True)


if __name__ == '__main__':
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-mirror.json').read_text())
    for k in ('11', '12', '22'):
        mirror(tuple(map(int, k)), data[k])
