"""Direct physical check before restricting the number of hub registrations."""

from collections import Counter
import itertools as it
import z3

from sphinx_chiral_metric import add, sub, norm, rot, turns, area, congruent
from verify_sphinx_chiral_hub_pairs import face_pairs, collapses, incidence
from verify_sphinx_sectors import hubs, triangles


def representatives(A):
    if 2 in A:
        maps = [{2: 2, 3: z, -3: -z} for z in [3, -3]]
    else:
        maps = [{3: z, -3: -z, 5: w, -5: -w} for z, w in it.product(A, A) if abs(z) != abs(w)]
    for t, s in face_pairs(A):
        T, R = set(triangles(t)), set(triangles(s))
        F = T | R
        if not {(u[0], u[3]) for u in T} & {(v[3], v[0]) for v in R}:
            continue
        if any(not any((a[0], a[3]) == (b[3], b[0]) for b in F) for a in F):
            continue
        if any(tuple(sorted(min(triangles(tuple(map(g.get, k)))) for k in (t, s))) < (t, s)
               for g in maps):
            continue
        H = hubs(F)
        if len(H) < 2:
            continue
        if (incidence(t, 2).keys() | incidence(s, 2).keys()
                != set().union(*(incidence(h, 1).keys() for h in H))):
            continue
        yield t, s, H


def test(A, t, s, H, C, slots, stats):
    x, y, b, d, e = z3.Reals("x y b d e")
    zero, half = z3.RealVal(0), z3.RealVal("1/2")
    if frozenset((2,)) in C:
        b = half
    if frozenset((3, -3)) in C:
        x = half
    if frozenset((5, -5)) in C:
        d = half
    if frozenset((3, 5)) in C:
        d, e = 1-x, -y
    if frozenset((3, -5)) in C:
        d, e = 1-x, y
    L = {2: (b, zero), 3: (x, y), -3: (x, -y), 5: (d, e), -5: (d, -e)}
    side = (z3.RealVal(1), zero)
    apex = rot(side, 1)
    constraints = []
    for i, j in it.combinations(A, 2):
        constraints.append(norm(sub(L[i], L[j])) > 0)
    for i, j in it.combinations_with_replacement(A, 2):
        X, Y = sub(add(L[i], L[j]), side)
        ok = z3.And(X == 0, Y == 0)
        constraints.append(ok if frozenset((i, j)) in C else z3.Not(ok))

    def face(T, slot):
        a, b, c, d, e, f = map(L.get, T)
        v = [a, sub(side, d), add(side, rot(c, 2)), sub(apex, rot(f, 2)),
             sub(apex, rot(e, 1)), rot(b, 1)]
        return v[:slot+1]+v[slot+2:]

    def possible(cs):
        M = z3.SolverFor("QF_NRA")
        M.add([z3.simplify(v, som=True) for v in cs])
        ans = M.check()
        assert ans in (z3.sat, z3.unsat)
        return ans == z3.sat

    U, V = face(t, slots[0]), face(s, slots[1])
    constraints += [a > 0 for a in turns(U)+turns(V)]
    constraints += [area(U) == area(V), 0 < area(U), 2*area(U) < 1]
    if not possible(constraints):
        stats["faces_areas"] += 1
        return
    for stride in (1, 2):
        constraints.append(sum(norm(sub(U[i], U[i-stride])) for i in range(5)) ==
                           sum(norm(sub(V[i], V[i-stride])) for i in range(5)))
    constraints.append(congruent(U, V))
    if not possible(constraints):
        stats["faces_congruence"] += 1
        return
    candidates = {}
    geometry = {}
    for h in H:
        P = [rot(L[a], i) for i, a in enumerate(h)]
        T = turns(P)
        new = [area(P)+2*area(U) == 1]
        new += [v >= 0 for v in T]
        new += [z3.Or(a > 0, b > 0) for a, b in it.combinations(T, 2)]
        new += [norm(sub(P[i-1], P[i])) > 0 for i in range(6)]
        if possible(constraints + new):
            candidates[h] = new
            geometry[h] = P
    if len(candidates) < 2:
        stats["single_hub"] += 1
        return
    if (incidence(t, 2).keys() | incidence(s, 2).keys()
            != set().union(*(incidence(h, 1).keys() for h in candidates))):
        stats["missing_wedge"] += 1
        return
    count = 0
    for q, p in it.combinations(candidates, 2):
        both = constraints + candidates[q] + candidates[p]
        if not possible(both):
            continue
        P, Q = geometry[q], geometry[p]
        fit = z3.Or(congruent(P, Q), z3.And(z3.Or([u == 0 for u in turns(P)]),
                                          z3.Or([u == 0 for u in turns(Q)])))
        if possible(both + [fit]):
            count += 1
    if not count:
        stats["no_pair"] += 1
        return
    stats["open"] += 1
    print("open", t, s, C, count, sorted(candidates), flush=True)


def main():
    for A in [(2, 3, -3), (3, -3, 5, -5)]:
        c = Counter()
        for t, s, H in representatives(A):
            c["words"] += 1
            if c["words"] % 100 == 0:
                print(A, c, flush=True)
            for C in collapses(A):
                indices = [[i for i in (0, 2, 4) if frozenset((T[i], T[(i+3) % 6])) in C]
                           for T in (t, s)]
                if all(len(r) == 1 for r in indices):
                    test(A, t, s, H, C, [r[0] for r in indices], c)
        print(A, c, flush=True)
        assert not c["open"]


if __name__ == "__main__":
    main()
