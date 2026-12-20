"""Verify integer inequalities and the resulting angle systems for complementary pentagons."""

from collections import Counter
from itertools import product
import json
import runpy

import z3

from pentagon_bank_more import b, here

cert = here.parent / "certificates" / "zero-metric.json"
cells, _ = runpy.run_path(str(here / "parity-five-one.py"))["systems"]()
cases = ("P0", "P0Q1", "P0Q2", "P0P1", "P0P1Q2", "P0P1Q3", "P0P1Q2Q4")


def label(d):
    i, h = d
    return int("0123402413"[i if h == 1 else b.adj(i, -1)])


def pair(e):
    return tuple(sorted(map(label, e)))


def mismatch(e):
    return label(e[0]) != label(e[1])


def small_stars():
    # Key each star by its position, starting at 1.
    consecutive = {tuple(sorted(b.adj(i, j) for j in range(3))) for i in range(10)}
    for f in (0, 1):
        for p in product(sorted(b.darts), repeat=2+f):
            if p != min(b.rings(p, f)):
                continue
            if f and b.budget(p) in consecutive:
                continue
            if not f and any(p[0][0] == b.adj(p[1][0], h) for h in (-1, 1)):
                continue
            rays = [tuple(sorted((b.rev(x), y))) for x, y in zip(p, p[1:]+p[:f])]
            if sum(map(mismatch, rays)) <= 1:
                yield f, p, rays


def neg(cols):
    return [-j for j in cols]


def system(code):
    # All columns are nonnegative. Signed indices give repeated summands
    # with coefficient +1 or -1. Rows store a left side and an integer RHS.
    stars = dict(enumerate(small_stars(), 1))
    angles = {i: (f+1, b.budget(p)) for i, (f, p, _) in stars.items()}
    outside = {i: (p[0], b.rev(p[-1])) for i, (f, p, _) in stars.items() if not f}
    miss = [(i, e) for i, (_, _, rays) in stars.items() for e in rays if mismatch(e)]
    matched = [(i, e) for i, (_, _, rays) in stars.items() for e in rays if not mismatch(e)]
    Z, S, L, U, V = [], [], [], [], []
    centers = {}
    for i, (f, _, rays) in stars.items():
        if f:
            if any(map(mismatch, rays)):
                S.append(i)
                continue
            Z.append(i)
            e, = [e for e in rays if e[0][0]//5 == e[1][0]//5]
            centers[i] = "PQ"[e[0][0]//5] + str(label(e[0]))
        elif mismatch(rays[0]):
            U.append(i)
        elif mismatch(outside[i]):
            L.append(i)
        else:
            V.append(i)
    assert len(stars) == 300 and len(set(angles.values())) == 175
    assert len(Z) == len(set(centers.values())) == 10 and len(L) == 20
    columns = iter(range(len(stars)+1, 1000))
    N = [next(columns), next(columns)]  # species counts
    B, Q, K, H3, J, R, W = [next(columns) for _ in range(7)]
    H = L + U + V + [H3]
    M = S + U + [B, W, R]
    ineq, eq = [], []
    exceptional = next(columns)

    def ge(row, rhs=0, loss=0):
        ineq.append((row + [exceptional]*loss, rhs))

    def zero(row):
        eq.append((row, 0))

    ge([J, -H3])
    ge([W, -B])
    ge(Z*6 + neg(N), loss=16)
    ge(N*2 + neg(Z)*3)
    zero(H + [Q, K, J]*2 + neg(N))
    zero(Z + S + [B, -K, -J] + neg(N))
    ge(H + neg(M) + neg(V), loss=2)
    whole = {e: next(columns) for e in sorted(set(e for _, e in matched))}
    assert len(whole) == 50
    for e, j in whole.items():
        ge([j] + [-i for i, r in matched if e == r])
        zero([j, -whole[tuple(sorted(map(b.flip, e)))]])
    u = {d: next(columns) for d in b.darts}
    y = {d: next(columns) for d in b.darts}
    doubles = []
    for d in b.darts:
        ge([u[d]] + [-i for i, e in outside.items() for a in e if a == d])
        ge([y[d]] + [-i for i, e in miss if d in e])
        ge([u[b.flip(d)], -y[d]], loss=2)
        zero([u[d], y[d], -N[d[0]//5]] + [i for e, i in whole.items() for a in e if a == d])
        if d[1] == 1:
            j = next(columns)
            doubles.append(j)
            ge([j, u[d], y[d]] + [-i for i in L for a in outside[i] if a in (d, b.flip(d))])
    ge(Z + L + neg(N) + [-W, -R] + neg(doubles), loss=2)
    zero(list(u.values()) + neg(H)*2)
    zero(list(y.values()) + neg(M)*2)

    for mask in range(1, 16):
        def cut(e):
            x, y0 = pair(e)
            return ((mask >> x) ^ (mask >> y0)) & 1
        ge([H3] + [i for i, e in outside.items() if cut(e)] + [-i for i, e in miss if cut(e)], loss=2)

    bad = []
    for i in L:
        for a in outside[i]:
            j = next(columns)
            bad.append(j)
            other = [k for k, e in miss if b.flip(a) in e and pair(e) != pair(outside[i])]
            ge([j, -i, u[a]] + neg(other), loss=2)
    ge((H + neg(M) + neg(V))*2 + neg(bad), loss=8)
    for i in Z:
        if centers[i] not in code:
            zero([i])
    ge(N, 1)
    assert next(columns)-1 == 450
    return angles, centers, ineq, eq, exceptional


def angular(code, angles, centers):
    s = z3.Solver()
    a = z3.Reals(" ".join(f"a{i}" for i in range(10)))
    for i, x in enumerate(a):
        s.add(0 < x, x < 1, x+a[b.adj(i, 1)] != 1)
    s.add(sum(a[:5]) == 3, sum(a[5:]) == 3)

    def test(key):
        q, p = key
        return sum(a[i] for i in p) == q

    for cell in cells:
        s.add(z3.Not(z3.And([test(k) for k in cell])))
    clause = {k: test(k) for k in sorted(set(angles.values()))}
    for i, name in centers.items():
        if name in code:
            s.add(clause[angles[i]])
    return s, clause


def witness(angles, ineq, eq, exceptional, weights):
    # Only the inequality multipliers need to be nonnegative.
    lhs = Counter()
    rhs = 0
    rows = ineq + eq
    for j, v in weights:
        assert type(j) is type(v) is int and 0 <= j < len(rows)
        assert j >= len(ineq) or v >= 0
        row, c = rows[j]
        rhs += v*c
        for k in row:
            assert 1 <= abs(k) <= 450
            lhs[abs(k)] += v if k > 0 else -v
    assert rhs > 0
    assert lhs.pop(exceptional, 0) <= 11000*rhs
    return {angles[i] for i, v in lhs.items() if v > 0}


if __name__ == "__main__":
    assert __debug__
    data = json.loads(cert.read_text())
    assert set(cases) == set(data)
    for code in cases:
        angles, centers, ineq, eq, exceptional = system(code)
        s, clause = angular(code, angles, centers)
        for weights in data[code]:
            keys = witness(angles, ineq, eq, exceptional, weights)
            s.add(z3.Or([clause[k] for k in sorted(keys)]))
        result = s.check()
        print(code, len(data[code]), result, flush=True)
        assert result == z3.unsat
