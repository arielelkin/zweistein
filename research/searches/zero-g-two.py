"""Projection onto exactly two active mixed supplemental pairs and matched triples."""
from itertools import product, combinations
from pathlib import Path
import runpy

import z3

source = runpy.run_path(str(Path(__file__).with_name("zero-g-equal.py")))
stars = source["init"]()
b = source["b"]
cells = source["base"]["systems"]()[0]
Z = {b.budget(t[1]): t for t in stars if t[0] and len(t[1]) == 3
     and not any(b.G[e] for e in b.rays[t])}
T = {b.budget(t[1]): t for t in stars if not t[0] and len(t[1]) == 2
     and not any(b.G[e] for e in b.rays[t]) and t[1][0][0]//5 != t[1][1][0]//5}


def center(t):
    return next((d[0]//5, int(b.L[d])) for d, e in b.rays[t] if d[0]//5 == e[0]//5)


def legal(i, j):
    (a, c), (v, d) = center(Z[i]), center(Z[j])
    return c != d and (a != v or (c-d) % 5 in [a+1, 4-a])


def whole(t):
    return b.rays[t][0]


def outside(t):
    return t[1][0], b.rev(t[1][1])


def side(d):
    return int(b.L[d]), d[0]//5


def flip(e):
    return tuple(sorted(map(b.flip, e)))


def solver():
    s = z3.Solver()
    a = z3.Reals(" ".join(f"a{i}" for i in range(10)))
    n = z3.Reals("p q")
    for j in range(2):
        s.add(sum(a[5*j:5*j+5]) == 3, n[j] > 0)
    s.add(sum(n) == 1)
    for i, x in enumerate(a):
        s.add(0 < x, x < 1, x+a[b.adj(i, 1)] != 1)
    for eq in cells:
        s.add(z3.Or([sum(a[i] for i in p) != q for q, p in eq]))
    z = {i: z3.Real(f"z{i}") for i in Z}
    l = {i: z3.Real(f"l{i}") for i in T}
    e = {whole(t): z3.Real(f"e{whole(t)}") for t in T.values()}
    assert len(e) == len(T) == 20 and len(Z) == 10
    for i, r in z.items():
        s.add(r >= 0, z3.Implies(r > 0, sum(a[j] for j in i) == 2))
    for i, r in l.items():
        s.add(r >= 0, z3.Implies(r > 0, sum(a[j] for j in i) == 1))
    for i, j in combinations(Z, 2):
        if not legal(i, j):
            s.add(z3.Or(z[i] == 0, z[j] == 0))
    total = sum(z.values())
    s.add(total >= z3.Q(1, 6), sum(l.values()) + total > 1)
    for j in range(10):
        s.add(sum(z[i] for i in Z if j in i) + sum(l[i] for i in T if j in i) <= n[j//5])
    for edge, r in e.items():
        at_t = sum(l[i] for i in T if edge == whole(T[i]))
        at_z = sum(z[i] for i in Z if edge in b.rays[Z[i]])
        s.add(r == e[flip(edge)], r >= at_t + at_z)
    free, doubles = [], []
    for j, k in product(range(2), range(5)):
        same = sum(z[i] for i, t in Z.items() if center(t) == (j, k))
        mixed = sum(r for edge, r in e.items() if int(b.L[edge[0]]) == k)/2
        f = n[j] - same - mixed
        s.add(f >= 0)
        free.append(f)
        dbl = z3.Real(f"dbl{j}{k}")
        used = sum(l[i] for i in T for d in outside(T[i]) if side(d) == (k, j))
        s.add(dbl >= 0, dbl >= used - f)
        doubles.append(dbl)
        for d in b.darts:
            if side(d) == (k, j):
                s.add(sum(l[i] for i in T if d in outside(T[i])) <= f)
    s.add(sum(free) >= 2*(1-total))
    slack = total + sum(l.values()) - 1 - sum(doubles)
    s.add(slack >= 0)
    return s, z, l, slack


if __name__ == "__main__":
    assert __debug__
    s, z, l, slack = solver()
    for t in sorted(T):
        if t == (4, 7):
            continue
        s.push()
        s.add(*[v > 0 if k in ((4, 7), t) else v == 0 for k, v in l.items()])
        results = []
        while True:
            status = s.check()
            if status == z3.unsat:
                break
            assert status == z3.sat
            m = s.model()
            yes = {i for i, v in z.items() if m[v].as_fraction()}
            code = "".join(sorted("PQ"[center(Z[i])[0]]+str(center(Z[i])[1]) for i in yes))
            match = z3.And([v > 0 if i in yes else v == 0 for i, v in z.items()])
            test = s.check(match, slack > 0)
            assert test in (z3.sat, z3.unsat)
            results.append(code + ("*" if test == z3.unsat else ""))
            s.add(z3.Not(match))
        print(t, len(results), *sorted(results), flush=True)
        s.pop()
