"""Optional heuristic search for new binary certificates. Run the independent verifier separately."""

import json
import sys
from pathlib import Path
from collections import defaultdict
from math import lcm

import z3
from hexall_binary import native, normalize, phases, stars
from hexall_produce import add, amount, check, dirs, filter1, search, sh, torus


def patchblock(w, ll, av, b, r, cap=3000):
    # For all 24 labels, collect only failed angle tests used along this particular search.
    labels = [(i, h) for i in range(12) for h in (1, -1)]

    def corner(z, d):
        i, h = labels[z]
        return sh(i, d * h)

    def angle(z, d):
        return av[corner(z, d)]

    def length(z, d):
        i, h = labels[z]
        return w[sh(i, d * h - (h < 0))]

    active = {(0, 0): b * 2}
    positions = [
        (u, v)
        for u in range(-r, r + 1)
        for v in range(-r, r + 1)
        if abs(u + v) <= r and (u or v)
    ]
    neighbors = {p: [add(p, d) for d in dirs] for p in positions}
    legal = defaultdict(int)
    eq = defaultdict(int)
    alltriples = {amount(t) for t in ll}
    why = set()
    for i in range(24):
        for d in range(6):
            legal[d, length(i, d)] |= 1 << i
            eq[d, angle(i, d)] |= 1 << i

    def dfs():
        nonlocal cap
        cap -= 1
        if cap < 0:
            return True
        best = (25, 25)
        where = None
        for p in positions:
            if p in active:
                continue
            base = maybe = (1 << 24) - 1
            guards = []
            nbr = neighbors[p]
            for d, j in enumerate(nbr):
                if j not in active:
                    continue
                base &= legal[(d - 1) % 6, length(active[j], d + 2)]
                if not base:
                    return False
                k = nbr[(d + 1) % 6]
                if k not in active:
                    continue
                c, e = corner(active[j], d + 2), corner(active[k], d + 4)
                val = eq[d, -av[c] - av[e]]
                maybe &= val
                guards.append((d, c, e, val))
            score = ((base & maybe).bit_count(), base.bit_count())
            if score < best:
                best, where, values, missing, conds = (
                    score,
                    p,
                    base & maybe,
                    base & ~maybe,
                    guards,
                )
        if where is None:
            return True
        while missing:
            i = (missing & -missing).bit_length() - 1
            missing &= missing - 1
            options = [
                tuple(sorted((corner(i, d), c, e)))
                for d, c, e, val in conds
                if not ((val >> i) & 1)
            ]
            if all(t in alltriples and t not in why for t in options):
                why.add(options[0])
        while values:
            i = (values & -values).bit_length() - 1
            values &= values - 1
            active[where] = i
            if dfs():
                return True
            del active[where]
        return False

    if not dfs():
        return sorted(why)


def produce(k, limit=5000):
    assert len(k) == 12 and set(k) == {"0", "1"}
    w = tuple(map(int, k))
    ll = filter1(w)
    assert isinstance(ll, list)
    triples = sorted(set(map(native, ll)))
    s = z3.Solver()
    s.set("smt.arith.solver", 2)
    s.set(timeout=0)
    a = [z3.Real(f"a{i}") for i in range(12)]
    ll = normalize(s, w, a, ll)
    stars(s, a, ll)
    cells = []
    cuts = []
    rays = []
    seed = json.loads((Path(__file__).parents[1] / 'certificates/hexall-binary-seeds.json').read_text())
    if k in seed:
        cells,cuts,rays=seed[k]
        for g in cells:
            s.add(z3.Or([sum(a[i] for i in u)!=0 for u in check(w,*g)]))
        for _,_,missing in cuts:
            s.add(z3.Or([sum(a[i] for i in t)==0 for t in missing]))
        for b,aa in rays:
            assert phases(w[b:b+6],aa)
            if not any(aa):
                s.add(z3.Or([x!=0 for x in a[b:b+6]]))
            else:
                t=aa.index(max(aa))
                s.add(z3.Or(a[b+t]<=0,*[a[b+j]*aa[t]!=a[b+t]*aa[j] for j in range(6)]))
    for it in range(limit):
        result = s.check()
        print(
            k, it, len(cells), len(cuts), len(rays), result, file=sys.stderr, flush=True
        )
        if result == z3.unsat:
            return cells, cuts, rays
        if result != z3.sat:
            raise RuntimeError("solver query did not finish")
        m = s.model()
        av = [m.eval(v, model_completion=True).as_fraction() for v in a]
        d = lcm(*(x.denominator for x in av))
        av = [int(x * d) for x in av]
        avail = [t for t in ll if sum(av[i] for i, h in t) == 0]
        g = torus(w, avail, maxsize=16, cap=30000)
        if not g:
            g = search(w, set(map(amount, avail)), 5, 500, 2)
        if not g:
            cut = next(
                (
                    (b, r, missing)
                    for r in (1, 2, 3, 4)
                    for b in (0, 6)
                    if (missing := patchblock(w, ll, av, b, r, cap=30000)) is not None
                ),
                None,
            )
            if cut:
                b, r, missing = cut
                s.add(z3.Or([sum(a[i] for i in t) == 0 for t in missing]))
                mask = sum(1 << triples.index(t) for t in missing)
                cuts.append((b, r, missing))
                continue
            g = torus(w, avail, maxsize=36, cap=300000)
        if not g:
            refuted = False
            for b in (0, 6):
                aa = av[b : b + 6]
                if len(set(w[b : b + 6])) == 1 or max(map(abs, aa)) > 192:
                    continue
                if phases(w[b : b + 6], aa):
                    refuted = True
                    rays.append((b, aa))
                    if not any(aa):
                        s.add(z3.Or([x != 0 for x in a[b : b + 6]]))
                    else:
                        t = aa.index(max(aa))
                        s.add(
                            z3.Or(
                                a[b + t] <= 0,
                                *[
                                    a[b + j] * aa[t] != a[b + t] * aa[j]
                                    for j in range(6)
                                ],
                            )
                        )
            if refuted:
                continue
            raise RuntimeError("unresolved model", av)
        used = check(w, *g)
        assert set(used) <= set(map(amount, avail))
        cells.append(g)
        s.add(z3.Or([sum(a[i] for i in u) != 0 for u in used]))
    raise RuntimeError("refinement limit")


if __name__ == "__main__":
    data = {k: produce(k) for k in sys.argv[1:]}
    print(json.dumps(data, separators=(",", ":")))
