"""Three pooled lengths with at most two on the second face."""

import json
import sys
from pathlib import Path
from collections import defaultdict
from itertools import product

import z3

from hexall import (
    D,
    shift,
    gluing,
    prune,
    rays,
    far,
    perms,
    key,
    orbit,
    verify as check_signed,
)


def block(ll, root, r, missing):
    pending = {
        (i, j)
        for i in range(-r, r + 1)
        for j in range(-r, r + 1)
        if abs(i + j) <= r and (i or j)
    }
    neighbors = {p: [(p[0] + u, p[1] + v) for u, v in D] for p in pending}
    active = {(0, 0): 2 * root}

    def label(t, d):
        i, h = t
        return shift(i, -d * h) * 2 + (h < 0)

    pairs = defaultdict(int)
    triangles = defaultdict(int)
    forbidden = set(map(tuple, missing))
    for link in ll:
        if tuple(sorted(i for i, h in link)) in forbidden:
            continue
        for c, b, a in perms(link):
            for d in range(6):
                x, y, z = label(c, d), label(a, d + 2), label(b, d + 4)
                pairs[d, y] |= 1 << x
                triangles[d, y, z] |= 1 << x
    # One representative for each identical family of ordered neighbor pairs.
    signatures = {}
    for i in range(24):
        sig = tuple(k for k, v in triangles.items() if v >> i & 1)
        signatures.setdefault(sig, i)
    stopmask = sum(1 << i for i in signatures.values())

    def visit():
        if not pending:
            return True
        best = (25, 25)
        where = None
        for p in sorted(pending):
            nbr = neighbors[p]
            mask = stopmask
            for d, k in enumerate(nbr):
                if k not in active:
                    continue
                l = nbr[(d + 1) % 6]
                if l in active:
                    mask &= triangles[d, active[k], active[l]]
                else:
                    mask &= pairs[d, active[k]]
                if not mask:
                    return False
            score = (mask.bit_count(), -sum(k in active for k in nbr))
            if score < best:
                best, where, poss = score, p, mask
        pending.remove(where)
        while poss:
            active[where] = (poss & -poss).bit_length() - 1
            poss &= poss - 1
            if visit():
                return True
            del active[where]
        pending.add(where)
        return False

    return visit()


def verify(w, cells, cuts, kind):
    assert kind in ("px", "pb", "pg", "pe", "ps")
    s = z3.Solver()
    s.set("smt.arith.solver", 2)
    a = [z3.Real(f"a{i}") for i in range(12)]
    s.add(sum(a[:6]) == 0, sum(a[6:]) == 0)
    for i in range(12):
        if w[i] == w[shift(i, 3)]:
            s.add(sum(a[shift(i, j)] for j in (1, 2, 3)) != 0)
    ll = prune(w)
    native = sorted({tuple(sorted(i for i, h in t)) for t in ll})
    if kind in ("pg", "pe", "ps"):
        for i in range(12):
            b, c, d, e, f, g = (shift(i, t) for t in range(6))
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
    if kind in ("pe", "ps") and len(set(w[6:])) == 1:
        even, odd = a[6::2], [a[9], a[11], a[7]]
        T = sum(even) / 2
        s.add(T > 0)
        for t in range(3):
            s.add(T < even[t] - odd[t], even[t] - odd[t] < 2 * T)
        for t in (0, 1):
            u, v = even[t] - even[t + 1], odd[t] - odd[t + 1]
            s.add(z3.Or(z3.And(u > 0, u < v), z3.And(u == 0, v == 0)))
        from itertools import combinations

        for t in combinations(range(6, 12), 3):
            s.add(sum(a[i] for i in t) != 0)
        ll = [
            link
            for link in ll
            if not (min(i for i, h in link) >= 6 and len({i for i, h in link}) == 3)
        ]
    if kind == "ps":
        assert w == tuple(map(int, "000001000002"))
        s.add(a[0] >= a[5], a[6] >= a[11], a[0] - a[5] >= a[6] - a[11])
        for i in range(12):
            if w[shift(i, 1)] == w[shift(i, 3)] and w[shift(i, 2)] == w[shift(i, 5)]:
                s.add(a[i] + a[shift(i, 1)] + a[shift(i, 3)] != 0)
    # The supported Booleans identify a ray and its far ray.
    viable = {}
    terms = defaultdict(list)
    incidence = defaultdict(list)
    supported = {}
    for link in ll:
        t = tuple(sorted(i for i, h in link))
        viable[t] = sum(a[i] for i in t) == 0
        row = list(rays(link))
        flags = []
        for e in row:
            k = min(e, far(e))
            if k not in supported:
                supported[k] = z3.Bool("e%d" % len(supported))
            flags.append(supported[k])
        terms[t].append(z3.And(flags))
        for j, e in enumerate(row):
            incidence[e].append(z3.And(viable[t], flags[j - 1], flags[j - 2]))
    for e, v in supported.items():
        s.add(z3.Implies(v, z3.Or(incidence[e])))
        s.add(z3.Implies(v, z3.Or(incidence[far(e)])))
    count = defaultdict(list)
    mixed = []
    for j, (t, q) in enumerate(viable.items()):
        v = z3.Real("w%d" % j)
        s.add(v >= 0, z3.Implies(v > 0, q), z3.Implies(v > 0, z3.Or(terms[t])))
        if min(t) < 6 <= max(t):
            mixed.append(v)
        for i in t:
            count[i].append(v)
    m = z3.Real("m")
    s.add(m > 0, sum(mixed) > 0)
    for i in range(12):
        s.add(sum(count[i]) == (1 if i < 6 else m))
    for f, mate in cells:
        equations = gluing(w, f, mate)
        s.add(z3.Or([sum(a[i] for i in t) != 0 for t in equations]))
    for root, r, mask in cuts:
        code = int(mask, 16)
        missing = [t for j, t in enumerate(native) if code >> j & 1]
        assert root in (0, 6) and not block(ll, root, r, missing)
        s.add(z3.Or([viable[tuple(t)] for t in missing]))
    assert s.check() == z3.unsat


def domain():
    colors = range(3)
    singles = [w for w in product(colors, repeat=6) if w == min(orbit(w))]
    return {
        key(u + v)
        for u in singles
        for v in singles
        if len(set(v)) <= 2 and len(set(u + v)) == 3 and prune(u + v)
    }


if __name__ == "__main__":
    z3.set_param("smt.arith.solver", 2)
    data = json.loads(
        (Path(__file__).parents[1] / "certificates/hexall-rest.json").read_text()
    )
    if not sys.argv[1:]:
        seen = {key(tuple(map(int, t))) for t in data}
        assert len(data) == len(seen) == 298 and seen == domain()
    for k in sys.argv[1:] or data:
        kind, cells, cuts = data[k]
        w = tuple(map(int, k))

        if kind == "F":
            check_signed(w, prune(w), cells, cuts)
        else:
            verify(w, cells, cuts, kind)
        print(k, kind, len(cells), len(cuts), "unsat", flush=True)
