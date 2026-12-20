"""Exact verifier for binary side-length pairs."""

import json
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import accumulate, combinations, product
from math import comb
from pathlib import Path

import z3

from hexall import gluing, key, orbit, perms, prune, shift
from hexall_rest import block


def native(t):
    return tuple(sorted(i for i, h in t))


def phases(w, a):
    # Positive multiples of a. A zero deviation vector is tested separately.
    assert len(set(w)) == 2 and len(a) == 6 and sum(a) == 0
    assert all(type(v) == int for v in a)
    if not any(a):
        return any(
            sum(v for v, x in zip(coords, w) if x)
            for coords in ((2, 1, -1, -2, -1, 1), (0, 1, 1, 0, -1, -1))
        )
    p = max(a)
    up = min(Fraction(1, -3 * min(a)), Fraction(2, 3 * p) if p > 1 else Fraction(1))
    h = list(accumulate(a))
    d = max(h) - min(h)
    # Twice the oriented determinant divided by sqrt(3), with common denominator removed.
    C = (2, 1, -1, -2, -1, 1)
    S = (0, 1, 1, 0, -1, -1)
    poly = [0] * (2 * d + 1)
    for i, j in product(range(6), repeat=2):
        if (w[i], w[j]) != (0, 1):
            continue
        n = h[j] - h[i]
        m = abs(n)
        k = (j - i) % 6
        for b in range(2 * m + 1):
            coef = comb(2 * m, b) * (-3) ** (b // 2)
            coef *= S[k] if b % 2 == 0 else C[k] * (1 if n >= 0 else -1)
            for r in range(d - m + 1):
                poly[b + 2 * r] += coef * comb(d - m, r) * 3**r
    # Map (0,infinity) to (0,up) and inspect the coefficients.
    q = [0] * (2 * d + 1)
    for j, c in enumerate(poly):
        for r in range(2 * d - j + 1):
            q[j + r] += (
                c * up.numerator**j * up.denominator ** (2 * d - j) * comb(2 * d - j, r)
            )
    return any(q) and (min(q) >= 0 or max(q) <= 0)


def normalize(s, w, a, ll):
    s.add(sum(a[:6]) == 0, sum(a[6:]) == 0)
    for i in range(12):
        b, c, d, e, f, g = (shift(i, t) for t in range(6))
        if w[b] == w[e]:
            s.add(a[c] + a[d] + a[e] != 0)
            if w[d] == w[f]:
                s.add(a[b] + a[g] + a[e] != 0)
        if w[c] == w[e] and w[d] == w[g]:
            s.add(a[b] + a[c] + a[e] != 0)
        if w[b] != w[e] or w[c] != w[d] or w[f] != w[g]:
            continue
        u = a[b] - a[f]
        j = u + a[c] - a[e]
        h = a[c] + a[d] + a[e]
        s.add(z3.Implies(u == 0, j == 0))
        for sign in (-1, 1):
            s.add(
                z3.Implies(
                    z3.And(sign * u > 0, h > 0),
                    z3.And(sign * j > 0, sign * j < sign * u),
                )
            )
            s.add(z3.Implies(z3.And(sign * u > 0, h < 0), sign * j < 0))
            if w[b] == w[c]:
                s.add(z3.Implies(sign * u > 0, sign * j > -sign * u))
    # A member with opposite sides pairwise equal has alternating opposite differences.
    for b in (0, 6):
        if w[b : b + 3] == w[b + 3 : b + 6]:
            s.add(
                z3.Or(
                    [
                        z3.And(
                            [
                                h * (a[i] - a[shift(i, 3)]) > 0
                                for i in range(b, b + 6, 2)
                            ]
                        )
                        for h in (1, -1)
                    ]
                )
            )
    for base in (0, 6):
        block = w[base:base+6]
        if len(set(block)) == 2 and block[:2] * 3 == block:
            ok = [a[i] + a[shift(i, 1)] == 0 for i in range(base, base+6)]
            for j in range(6):
                s.add(z3.Implies(z3.And(ok[j-1], ok[j]), z3.And(ok)))
    mono = len(set(w[6:])) == 1
    if mono:
        even, odd = a[6::2], [a[9], a[11], a[7]]
        T = sum(even) / 2
        s.add(T > 0)
        for t in range(3):
            s.add(T < even[t] - odd[t], even[t] - odd[t] < 2 * T)
        for t in (0, 1):
            u, v = even[t] - even[t + 1], odd[t] - odd[t + 1]
            s.add(z3.Or(z3.And(u > 0, u < v), z3.And(u == 0, v == 0)))
        for t in combinations(range(6, 12), 3):
            s.add(sum(a[i] for i in t) != 0)
        ll = [
            link
            for link in ll
            if not (min(i for i, h in link) >= 6 and len({i for i, h in link}) == 3)
        ]

    def actions(start):
        for i, h in product(range(6), (1, -1)):
            u = [start + (i + h * k) % 6 for k in range(6)]
            yield u, [w[shift(x, -(h < 0))] for x in u]

    # Choose the lexicographically largest deviation vector among the allowed relabelings.
    for b in (0, 6):
        for (u, p), (v, q) in product(actions(b), actions(6 - b)):
            if mono and v != list(range(6, 12)):
                continue
            if len({x ^ y for x, y in zip(w, p + q)}) != 1:
                continue
            for i, j in enumerate(u + v):
                if i != j:
                    s.add(a[i] >= a[j])
                    break
    return ll


def stars(s, a, ll):
    # Arc at a positive host corner from the preceding neighbor state to the next.
    supported = [z3.Bool(f"l{j}") for j in range(len(ll))]
    arcs = defaultdict(set)
    choices = defaultdict(list)
    for j, t in enumerate(ll):
        s.add(z3.Implies(supported[j], sum(a[i] for i, h in t) == 0))
        choices[native(t)].append(supported[j])
        for (c, h), (y, g), x in perms(t):
            if h > 0:
                arcs[c].add((x, (shift(y, -g), g), j))
    mixed = []
    incidence = defaultdict(list)
    for j, t in enumerate(sorted(choices)):
        v = z3.Real(f"n{j}")
        s.add(v >= 0, z3.Implies(v > 0, z3.Or(choices[t])))
        if min(t) < 6 <= max(t):
            mixed.append(v)
        for i in t:
            incidence[i].append(v)
    m = z3.Real("m")
    s.add(m > 0, sum(mixed) > 0)
    for i in range(12):
        s.add(sum(incidence[i]) == (1 if i < 6 else m))
    for base in (0, 6):
        corners = range(base, base + 6)
        root = min(corners, key=lambda i: len({x for x, y, j in arcs[i]}))

        def walk(first, idx, direction, root=root, base=base):
            state = {first: True}
            yield state
            for d in range(5):
                corner = shift(root, d if direction == 1 else -d - 1)
                options = defaultdict(list)
                for x, y, j in sorted(arcs[corner]):
                    u, v = (x, y) if direction == 1 else (y, x)
                    if u in state:
                        options[v].append(z3.And(supported[j], state[u]))
                state = {}
                for n, (v, q) in enumerate(options.items()):
                    bit = z3.Bool(f"p{base}_{idx}_{direction}_{d}_{n}")
                    s.add(z3.Implies(bit, z3.Or(q)))
                    state[v] = bit
                yield state

        possible = defaultdict(list)
        for idx, x0 in enumerate(sorted({x for x, y, j in arcs[root]})):
            forward = list(walk(x0, idx, 1))
            backward = list(walk(x0, idx, -1))
            for d in range(6):
                i = shift(root, d)
                for x, y, j in sorted(arcs[i]):
                    if x in forward[d] and y in backward[5 - d]:
                        possible[i, x, y, j].append(
                            z3.And(forward[d][x], backward[5 - d][y])
                        )
        for i in corners:
            for x, y, j in sorted(arcs[i]):
                s.add(z3.Implies(supported[j], z3.Or(possible[i, x, y, j])))


def verify(w, cells, cuts, rays):
    assert len(w) == 12 and set(w) == {0, 1}
    s = z3.Solver()
    s.set("smt.arith.solver", 2)
    a = [z3.Real(f"a{i}") for i in range(12)]
    ll = prune(w)
    triples = sorted(set(map(native, ll)))
    ll = normalize(s, w, a, ll)
    stars(s, a, ll)
    for f, mate in cells:
        s.add(z3.Or([sum(a[i] for i in t) != 0 for t in gluing(w, f, mate)]))
    for root, r, missing in cuts:
        assert all(tuple(t) in triples for t in missing)
        assert root in (0, 6) and not block(ll, root, r, missing)
        s.add(z3.Or([sum(a[i] for i in t) == 0 for t in missing]))
    for b, ray in rays:
        assert b in (0, 6) and phases(w[b : b + 6], ray)
        if any(ray):
            p = ray.index(max(ray))
            s.add(
                z3.Or(
                    a[b + p] <= 0,
                    *[a[b + i] * ray[p] != a[b + p] * v for i, v in enumerate(ray)],
                )
            )
        else:
            s.add(z3.Or([u != 0 for u in a[b : b + 6]]))
    assert s.check() == z3.unsat, w


def domain():
    singles = [w for w in product((0, 1), repeat=6) if w == min(orbit(w))]
    return {
        key(u + v)
        for u in singles
        for v in singles
        if len(set(u + v)) == 2 and prune(u + v)
    }


if __name__ == "__main__":
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-binary-partial.json').read_text())
    assert all(len(k) == 12 and set(k) == {"0", "1"} for k in data)
    if not sys.argv[1:]:
        seen = {key(tuple(map(int, t))) for t in data}
        seeds=json.loads((Path(__file__).parents[1] / 'certificates/hexall-binary-seeds.json').read_text())
        rest={key(tuple(map(int,t))) for t in seeds}
        assert len(data)==len(seen) and not seen & rest and seen | rest == domain()
        print("Checking partial results only",len(data),"of",len(seen|rest))
    for k in sys.argv[1:] or data:
        print(k, "checking", flush=True)
        verify(tuple(map(int, k)), *data[k])
        print(k, *(len(x) for x in data[k]), "unsat", flush=True)
