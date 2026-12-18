"""Exact geometry for the mixed two-orbit supports and one-face exceptions."""
from collections import Counter
import itertools as it
import json
from pathlib import Path
import z3

from sphinx_sector_subsets import orbit
from verify_sphinx_chiral_hub_pairs import collapses


def normalized(a, q, p, t, s):
    if 2 in a:
        rel = [{2: 2, 3: z, -3: -z} for z in [3, -3]]
    else:
        rel = [{3: z, -3: -z, 5: w, -5: -w} for z, w in it.product(a, a) if abs(z) != abs(w)]
    return min(tuple(sorted(orbit(tuple(map(g.get, k)), 1)[0] for k in (q, p))
                     + sorted(orbit(tuple(map(g.get, k)), 2)[0] for k in (t, s))) for g in rel)


def cases():
    D = Path("research/certificates")
    data = json.loads((D/"sphinx-chiral-hub-pairs.json").read_text())
    for a, q, p, t, s, r in data:
        if isinstance(r, list):
            yield tuple(a), normalized(a, q, p, t, s)
    sectors = json.loads((D/"sphinx-sector-subsets.json").read_text())
    for c in sectors["cases"]:
        t = c["template"]
        orbits = sorted(set(map(abs, t)))
        fixed = [u for u in orbits if not u % 2]
        paired = [u for u in orbits if u % 2]
        if len(orbits) > 2 or len(fixed) > 1:
            continue
        A = (2, 3, -3) if fixed else (3, -3, 5, -5)
        names = {u: 2 for u in fixed}
        for u, i in zip(paired, (3, 5)):
            names[u], names[-u] = i, -i
        for mask, form, data in c["yes"]:
            if len(data) <= 4:
                continue
            assert mask.bit_count() == 2
            q, p = [u for i, u in enumerate(c["hubs"]) if mask >> i & 1]
            u, v, r = [[names[x] for x in word] for word in (q, p, t)]
            yield A, normalized(A, u, v, r, r)


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def norm(d):
    return d[0]*d[0] + 3*d[1]*d[1]


def rot(u, i):
    # Coordinates x + i*sqrt(3)*y.
    x, y = u
    for _ in range(i):
        x, y = (x-3*y)/2, (x+y)/2
    return z3.simplify(x), z3.simplify(y)


def area(v):
    return sum(det(v[i-1], v[i]) for i in range(len(v)))


def congruent(u, v):
    n = len(u)
    assert n == len(v)
    # Pairwise distance tables for all cyclic orders and their reversals.
    V = [[norm(sub(a, b)) for b in v] for a in v]
    U = [[norm(sub(a, b)) for b in u] for a in u]
    return z3.Or([z3.And([U[i][j] == V[(k+i*d) % n][(k+j*d) % n]
                          for i in range(n) for j in range(i)])
                  for k in range(n) for d in (-1, 1)])


def turns(v):
    return [det(sub(v[i], v[i-1]), sub(v[(i+1) % len(v)], v[i])) for i in range(len(v))]


def metric(A, w, C, slots):
    q, p, t, s = w
    x, y, b, d, e = z3.Reals("x y b d e")
    labels = {2: (b, z3.RealVal(0)), 3: (x, y), -3: (x, -y), 5: (d, e), -5: (d, -e)}
    S = z3.SolverFor("QF_NRA")
    for i, j in it.combinations(A, 2):
        S.add(norm(sub(labels[i], labels[j])) > 0)
    one = (z3.RealVal(1), z3.RealVal(0))
    omega = rot(one, 1)
    for i, j in it.combinations_with_replacement(A, 2):
        dx, dy = sub(add(labels[i], labels[j]), one)
        zero = z3.And(dx == 0, dy == 0)
        S.add(zero if frozenset([i, j]) in C else z3.Not(zero))

    def hub(Q):
        return [rot(labels[a], i) for i, a in enumerate(Q)]

    def face(T, slot):
        a, b, c, d, e, f = map(labels.get, T)
        v = [a, sub(one, d), add(one, rot(c, 2)), sub(omega, rot(f, 2)),
             sub(omega, rot(e, 1)), rot(b, 1)]
        return v[:slot+1]+v[slot+2:]

    U, V = hub(q), hub(p)
    F, G = face(t, slots[0]), face(s, slots[1])
    S.add(area(U) == area(V), area(F) == area(G), area(U)+2*area(F) == 1)
    for poly in (F, G):
        S.add([u > 0 for u in turns(poly)])
    for poly in (U, V):
        S.add([u >= 0 for u in turns(poly)])
        S.add([z3.Or(a > 0, b > 0) for a, b in it.combinations(turns(poly), 2)])
        S.add([norm(sub(poly[i-1], poly[i])) > 0 for i in range(6)])
    for stage in range(3):
        if stage == 1:
            S.add(congruent(F, G))
        elif stage == 2:
            both_flat = z3.And(z3.Or([u == 0 for u in turns(U)]),
                               z3.Or([u == 0 for u in turns(V)]))
            S.add(z3.Or(congruent(U, V), both_flat))
        ans = S.check()
        if ans == z3.unsat:
            return f"rejected_{stage}"
    print(w, slots, ans, S.model() if ans == z3.sat else "", flush=True)
    return str(ans)


def main():
    stats = Counter()
    for A, w in sorted(set(cases())):
        if stats["instances"] % 100 == 0:
            print(stats, flush=True)
        stats["instances"] += 1
        for C in collapses(A):
            indices = [[i for i in (0, 2, 4) if frozenset((T[i], T[(i+3) % 6])) in C]
                       for T in w[2:]]
            if all(len(r) == 1 for r in indices):
                stats[metric(A, w, C, [r[0] for r in indices])] += 1
    print(stats)
    assert stats["sat"] == stats["unknown"] == 0


if __name__ == "__main__":
    main()
