"""Reconstruct the unsigned two-face cases from hubs and check exact witnesses."""
from collections import Counter
import itertools as it
import json
from pathlib import Path
from ortools.sat.python import cp_model


def rename(w):
    code = {x: i for i, x in enumerate(dict.fromkeys(w))}
    return tuple(map(code.get, w))


def dihedral(x, stride):
    return {tuple(x[(i+j) % 6] for j in range(6)) for i in range(0, 6, stride)} | {
        tuple(x[(i-j-1) % 6] for j in range(6)) for i in range(0, 6, stride)}


def identity(h, t, s):
    z = min(rename(a+b+c)
            for x, y in ((t, s), (s, t))
            for a in dihedral(x, 2)
            for b in dihedral(y, 2)
            for c in dihedral(h, 1))
    return "".join(map(str, z))


def balanced(left, center, right):
    delta = [y-x for x, y in zip(left, right)]
    diff = [y-x for x, y in zip(left, center)]
    if not any(delta):
        return not any(diff)
    p = next(i for i, x in enumerate(delta) if x)
    return (0 < abs(diff[p]) < abs(delta[p]) and diff[p]*delta[p] > 0 and
            all(x*delta[p] == y*diff[p] for x, y in zip(diff, delta)))


def reconstruct():
    for h in it.product(range(6), repeat=6):
        if h != rename(h) or h != min(map(rename, dihedral(h, 1))):
            continue
        wedges = [(h[i-1], h[i]) for i in range(6)]
        pool = set(wedges) | {(b, a) for a, b in wedges}
        edges = sorted({tuple(sorted(x)) for x in pool})
        target = [sum(tuple(sorted(z)) == e for z in wedges) for e in edges]
        groups = {}
        for a, b, c in it.product(pool, repeat=3):
            t = a+b+c
            if t != min(dihedral(t, 2)):
                continue
            signature = tuple(2*sum(tuple(sorted(z)) == e for z in (a, b, c)) for e in edges)
            groups.setdefault(signature, []).append(t)
        for u, v in it.combinations_with_replacement(groups, 2):
            if balanced(u, target, v):
                for t, s in it.product(groups[u], groups[v]):
                    if t != s:
                        yield identity(h, t, s)


D = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]


def near(p, i):
    return (p[0]+D[i % 6][0], p[1]+D[i % 6][1])


def face(u, v, w, i):
    return u[i], u[(i+1) % 6], v[(i+2) % 6], v[(i+3) % 6], w[(i+4) % 6], w[(i+5) % 6]


def gap(h, H, F):
    # After an isometry we can use h at the origin. At each step
    # propagate all possible words at one more neighboring lattice site.
    starts = {(u, u) for u in H}
    for i in range(6):
        starts = {(x, v) for x, u in starts for v in H if face(h, u, v, i) in F}
    return all(x != y for x, y in starts)


def radius_two(H, F):
    pts = {(0, 0)}
    for _ in range(2):
        pts |= {near(v, i) for v in pts for i in range(6)}
    model = cp_model.CpModel()
    rows = {p: [model.new_int_var(0, 5, "") for _ in range(6)] for p in sorted(pts)}
    for v, r in rows.items():
        model.add_allowed_assignments(r, sorted(H))
        for i in [0, 3]:
            a, b = near(v, i), near(v, i+1)
            if a in pts and b in pts:
                model.add_allowed_assignments(face(r, rows[a], rows[b], i), sorted(F))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 0
    return solver.solve(model) == cp_model.INFEASIBLE


def main():
    lookup = json.loads(Path("research/certificates/sphinx-dual-registration.json").read_text())
    assert set(lookup) == set(reconstruct())
    counts = Counter()
    for key, data in lookup.items():
        k = tuple(map(int, key))
        h = k[12:]
        H = dihedral(h, 1)
        F = dihedral(k[:6], 2) | dihedral(k[6:12], 2)
        if data in [0, 1]:
            assert gap(h, H, F)
            counts["no_ring"] += 1
        elif data == 2:
            assert radius_two(H, F)
            counts["no_radius_two"] += 1
        else:
            w, l, s, rows = data
            assert 0 < w*l <= 4 and 0 <= s < w and len(rows) == w*l
            assert all(tuple(x) in H for x in rows)
            def get(v):
                a, b = v
                d, j = divmod(b, l)
                return rows[j*w+((a-s*d) % w)]
            for p in it.product(range(w), range(l)):
                for i in range(6):
                    assert face(get(p), get(near(p, i)), get(near(p, i+1)), i) in F
            counts[f"period_{len(rows)}"] += 1
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
