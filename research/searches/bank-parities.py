"""Simultaneous sign tests, star frequencies, and the 31-system coverage test.

See ../lemmas/bank-parities.md. All numerical constraints are linear over
the reals, including the angle constraints activated by positive frequencies.
"""

import json
import runpy
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

import z3

cases = [('01234', '01526'), ('01234', '02516'), ('03142', '05126')]
darts = [(i, d) for i in range(10) for d in (1, -1)]


def adj(i, d):
    return i // 5 * 5 + (i + d) % 5


def rev(a):
    # Other side at this corner.
    i, d = a
    return i, -d


def flip(a):
    # Other endpoint of this side.
    i, d = a
    return adj(i, d), -d


def opp(p):
    return tuple(rev(x) for x in p[::-1])


def rings(p, full):
    return [q[i:] + q[:i] for q in (p, opp(p)) for i in range(len(p) if full else 1)]


def budget(p):
    return tuple(sorted(i for i, d in p))


def setup(kw):
    """Enumerate stars up to reversal and (for full stars) cyclic rotation."""
    global words, labels, signs, tests, L, H, C, G, legal, rays
    words = kw
    w = ''.join(kw)
    labels = '0123456'
    tests = []
    for bits in product((0, 1), repeat=6):
        s = dict(zip(labels, (0, *bits)))
        if all(sum(s[x] == s[y] for x, y in zip(v, v[1:] + v[:1])) == 1 for v in words):
            tests.append(s)
    assert tests
    allbits = 2 ** len(tests) - 1
    signs = {x: sum(t[x] << i for i, t in enumerate(tests)) for x in labels}
    L = {a: w[a[0] if a[1] == 1 else adj(a[0], -1)] for a in darts}
    H = {(x, y): signs[x] ^ signs[y] for x, y in product(labels, repeat=2)}
    C = {a: allbits ^ H[L[a], L[rev(a)]] for a in darts}
    G = {(a, b): H[L[a], L[b]] for a, b in product(darts, repeat=2)}

    def generate(m, p=(), mask=0):
        # mask records the tests already having an unchanged gap.
        if len(p) == m:
            yield p, mask
            return
        for a in darts:
            h = G[rev(p[-1]), a] if p else 0
            if (h & C[a]) | (mask & (h | C[a])):
                continue
            yield from generate(m, p + (a,), mask | h | C[a])

    legal = set()
    for k in (2, 3, 4):
        for p, mask in generate(k):
            g = G[rev(p[-1]), p[0]]
            for f in (0, 1):
                if not 2 + f <= k <= 3 + f:
                    continue
                last = g if f else allbits ^ g
                if k == 2 + f and mask != allbits ^ last:
                    continue
                if k == 3 + f and (mask or last):
                    continue
                if k == 2 and any(p[0][0] == adj(p[1][0], d) for d in (1, -1)):
                    continue
                if k == 3 and f and any(
                    budget(p) == tuple(sorted((i, adj(i, 1), adj(i, 2)))) for i in range(10)
                ):
                    continue
                if p == min(rings(p, f)):
                    legal.add((f, p))
    rays = {(f, p): [tuple(sorted((rev(a), b))) for a, b in zip(p, p[1:] + p[:f])]
            for f, p in legal}


def fmt(st):
    f, p = st
    return ('F' if f else 'T') + ' '.join('AB'[i // 5] + L[i, d] + L[i, -d] for i, d in p)


def keep(stars):
    """Delete local patterns missing the required opposite side ends."""
    while True:
        r = {a for p in stars for a in rays[p]}
        t = {p[0] for f, s in stars if not f for p in [s, opp(s)]}

        def viable(a, b):
            if L[a] == L[b]:
                return tuple(sorted((flip(a), flip(b)))) in r
            return flip(a) in t and flip(b) in t

        use = {flip(a) for a, b in r if L[a] != L[b]} | {flip(b) for a, b in r if L[a] != L[b]}
        use |= {flip(a) for a in t}
        s = {st for st in stars if all(viable(*pair) for pair in rays[st])
             and (st[0] or st[1][0] in use and rev(st[1][-1]) in use)}
        if s == stars:
            return s
        stars = s


def model(stars, angle=True, unrestricted=False):
    """The proof calls this with angle=True and unrestricted=True.

    The default exploratory subproblem requires a positive density of
    mismatches and both species. No such restriction enters the coverage test.
    """
    global a
    s = z3.Solver()
    a = [z3.Real('a%d' % i) for i in range(10)]
    for i, x in enumerate(a):
        s.add(0 < x, x < 1, x + a[adj(i, 1)] != 1)
    s.add(sum(a[:5]) == sum(a[5:]), sum(a[:5]) == 3)
    v = {st: z3.Real('v%d' % n) for n, st in enumerate(sorted(stars))}
    n = z3.Reals('p q')
    if unrestricted:
        s.add(n[0] >= 0, n[1] >= 0, n[0] + n[1] == 1)
    else:
        s.add(n[0] > 0, n[1] > 0, n[0] + n[1] == 1)
    for i in range(10):
        count = sum(budget(p).count(i) * v[f, p] for f, p in v if i in budget(p))
        s.add(count == n[i // 5])

    # Whole matches, mismatched ends and the outside darts of T's.
    w, m, b = defaultdict(list), defaultdict(list), defaultdict(list)
    for st, r in v.items():
        f, p = st
        s.add(r >= 0)
        if angle:
            s.add(z3.Implies(r > 0, sum(a[i] for i, d in p) == 1 + f))
        for x, y in rays[st]:
            if L[x] == L[y]:
                w[x, y].append(r)
            else:
                m[x].append(r)
                m[y].append(r)
        if not f:
            b[p[0]].append(r)
            b[rev(p[-1])].append(r)
    for x, y in list(w):
        s.add(sum(w[x, y]) == sum(w[tuple(sorted((flip(x), flip(y))))]))
    for x in darts:
        s.add(sum(b[x]) + sum(m[x]) == sum(b[flip(x)]) + sum(m[flip(x)]))
    s.add(sum(sum(b[x]) for x in darts) >= sum(sum(m[x]) for x in darts))
    if not unrestricted:
        s.add(sum(sum(m[x]) for x in darts) > 0)

    # Every bipartition of the seven labels.
    for r in range(1, 64):
        def delta(x, y):
            return ((r >> int(L[x])) ^ (r >> int(L[y]))) & 1
        cost = {}
        for st in v:
            cost[st] = sum(delta(x, y) for x, y in rays[st])
            if not st[0]:
                cost[st] -= delta(st[1][0], rev(st[1][-1]))
        s.add(sum(k * v[st] for st, k in cost.items() if k) <= 0)

    # First interior T on each bank, tested on subsets of sign coordinates.
    for x in darts:
        groups = {H[L[x], L[y]] for y in darts if L[x] != L[y]}
        for g in groups | {2 ** len(tests) - 1}:
            c = Counter()
            for st in v:
                for pair in rays[st]:
                    if x in pair and L[pair[0]] != L[pair[1]] and not G[pair] & ~g:
                        c[st] += 1
                if st[0] == 0:
                    pair = st[1][0], rev(st[1][-1])
                    if not G[pair] & ~g:
                        c[st] -= pair.count(flip(x))
            if any(k > 0 for k in c.values()):
                s.add(sum(k * v[st] for st, k in c.items() if k) <= 0)
    return s, v


def collect(kw):
    """Exploratory support discovery. Replay uses only the checked maps."""
    setup(kw)
    s, v = model(keep(legal))
    out = []
    while True:
        result = s.check()
        if result != z3.sat:
            assert result == z3.unsat
            break
        u = s.model()
        used = {st for st, r in v.items() if u[r].as_fraction() > 0}
        out.append([(st, str(u[v[st]])) for st in sorted(used)])
        s.add(z3.Or([sum(a[i] for i, d in p) != 1 + f for f, p in used]))
    return out


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    data = json.loads((here.parent / 'certificates/bank-parities.json').read_text())
    check = runpy.run_path(str(here / 'bank-parities-check.py'))['check']
    assert len(data) == 31
    for kw in cases:
        setup(kw)
        stars = keep(legal)
        s, v = model(stars, unrestricted=True)
        count = 0
        for key, row in data:
            if key != ' '.join(kw):
                continue
            equations, _, _ = check(kw, row)
            s.add(z3.Or([sum(a[i] for i in indices) != total for total, indices in sorted(equations)]))
            count += 1
        result = s.check()
        print(*kw, 'tests', len(tests), 'stars', len(legal), 'retained', len(v),
              'gluings', count, 'uncovered', result, flush=True)
        assert result == z3.unsat
