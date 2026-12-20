"""Exact verifier for hexall.json. No imports from the certificate producer."""
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

import z3

MIRROR = (0, 0, 1, 2, 2, 3, 0, 0, 0, 0, 0, 0)
D = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def reindex(w):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in w)


def orbit(w):
    return {v[i:] + v[:i] for v in (w, w[::-1]) for i in range(6)}


def key(w):
    return min(reindex(a + b)
               for u in orbit(w[:6]) for v in orbit(w[6:])
               for a, b in ((u, v), (v, u)))


def words():
    # Restricted growth sequences. Canonicalize each hexagon separately.
    def gen(p, n):
        if len(p) == 12:
            if n >= 4 and set(p[:6]) & set(p[6:]):
                yield p
            return
        if len(p) == 6 and p != min(map(reindex, orbit(p))):
            return
        for x in range(n + 1):
            yield from gen(p + (x,), max(n, x + 1))

    canon = {}
    for w in gen((), 0):
        v = reindex(w[6:])
        if v not in canon:
            canon[v] = min(map(reindex, orbit(v)))
        if v == canon[v] and (max(w[:6]), w[:6]) >= (max(v), v):
            yield w


def shift(i, n):
    return 6 * (i // 6) + (i + n) % 6


def perms(t):
    for seq in (t, tuple((i, -h) for i, h in reversed(t))):
        for n in range(3):
            yield seq[n:] + seq[:n]


def links(w):
    starts = defaultdict(list)
    finish = {}
    for i, h in product(range(12), (1, -1)):
        starts[w[shift(i, -(h == 1))]].append((i, h))
        finish[i, h] = w[shift(i, -(h == -1))]
    return {min(perms((x, y, z))) for x in finish
            for y in starts[finish[x]] for z in starts[finish[y]]
            if x in starts[finish[z]]}


def rays(t):
    # Each endpoint is indexed by a native side and its start/end bit.
    for (i, h), (j, g) in zip(t, t[1:] + t[:1]):
        yield tuple(sorted(((shift(i, -(h == -1)), int(h == -1)),
                            (shift(j, -(g == 1)), int(g == 1)))))


def far(edge):
    return tuple(sorted((i, 1 - bit) for i, bit in edge))


def mixed(t):
    return min(i for i, _ in t) < 6 <= max(i for i, _ in t)


def prune(w):
    table = {t: tuple(rays(t)) for t in links(w)}
    while any(map(mixed, table)):
        if len({i for t in table for i, _ in t}) < 12:
            break
        remote = {far(e) for row in table.values() for e in row}
        keep = {t: row for t, row in table.items() if remote.issuperset(row)}
        if keep == table:
            return sorted(table)
        table = keep
    return []


def gluing(w, faces, mate):
    c = []
    side = []
    for f in faces:
        assert f in (1, 2, -1, -2)
        for k in range(6):
            i = 6 * (abs(f) - 1) + (k if f > 0 else -k) % 6
            c.append(i)
            side.append(w[shift(i, -(f < 0))])
    assert len(c) == len(mate) > 0
    for i, j in enumerate(mate):
        assert 0 <= j < len(mate) and i != j and mate[j] == i
        assert side[i] == side[j]
    used = set()
    triples = set()
    for i in range(len(mate)):
        if i not in used:
            j = shift(mate[i], 1)
            k = shift(mate[j], 1)
            assert len({i, j, k}) == 3 and shift(mate[k], 1) == i
            used.update([i, j, k])
            triples.add(tuple(sorted((c[i], c[j], c[k]))))
    return sorted(triples)


def impossible_patch(ll, mask, root, r):
    # Each elementary triangle of the dual must be an allowed oriented link.
    allowed = defaultdict(set)
    for index, t in enumerate(ll):
        if mask >> index & 1:
            for c, j, k in perms(t):
                allowed[k, j].add(c)
    assert root in (0, 6) or 12 <= root < len(ll) + 12 and mask >> (root - 12) & 1

    def turn(p, offset):
        i, h = p
        return shift(i, h * offset), h

    def radius(p):
        return max(abs(p[0]), abs(p[1]), abs(sum(p)))

    state = {(0, 0): (root, 1)}
    if root >= 12:
        c, j, k = ll[root - 12]
        state = {(0, 0): c, D[0]: turn(k, -2), D[1]: turn(j, -4)}
    order = set((x, y) for x in range(-r, r+1) for y in range(-r, r+1)
                if radius((x, y)) <= r) - state.keys()
    checks = {}
    for x, y in order:
        nbr = [(x + a, y + b) for a, b in D]
        checks[x, y] = [(d, nbr[d], nbr[(d+1) % 6]) for d in range(6)]

    def extend():
        if len(state) == 1 + 3*r*(r+1):
            return True
        best = 25
        choices = [(i, h) for i in range(12) for h in (-1, 1)]
        where = D[0]
        for p in order - state.keys():
            opts = None
            for d, j, k in checks[p]:
                if j in state and k in state:
                    pair = turn(state[j], d + 2), turn(state[k], d + 4)
                    ok = {turn(s, -d) for s in allowed[pair]}
                    opts = ok if opts is None else opts & ok
                    if not opts:
                        return False
            if opts and len(opts) < best:
                best, where, choices = len(opts), p, opts
        for s in choices:
            state[where] = s
            if extend():
                return True
            del state[where]
        return False

    return not extend()


def verify(w, ll, cells, patches):
    s = z3.Solver()
    m = z3.Real('q')
    a = [z3.Real(f'a{i}') for i in range(12)]
    s.add(m > 0, sum(a[:6]) == 0, sum(a[6:]) == 0)
    for i in range(12):
        if w[i] == w[shift(i, 3)]:
            s.add(sum(a[shift(i, j)] for j in (1, 2, 3)) != 0)

    n = [z3.Real(f'w{i}') for i in range(len(ll))]
    ends, corners, angles = (defaultdict(list) for _ in range(3))
    for v, t in zip(n, ll):
        s.add(v >= 0)
        for e in rays(t):
            ends[e].append(v)
        for i, h in t:
            corners[i].append(v)
        angles[tuple(sorted(i for i, h in t))].append(v)
    for ids, vs in angles.items():
        s.add(z3.Implies(sum(vs) > 0, sum(a[i] for i in ids) == 0))
    for i in range(12):
        s.add(sum(corners[i]) == (1 if i < 6 else m))
    for e in ends:
        if e < far(e):
            s.add(sum(ends[e]) == sum(ends[far(e)]))
    s.add(sum(v for v, t in zip(n, ll) if mixed(t)) > 0)

    for cell in cells:
        sums = gluing(w, *cell)
        s.add(z3.Or([sum(a[i] for i in t) != 0 for t in sums]))
    for h, root, r in patches:
        mask = int(h, 16)
        assert impossible_patch(ll, mask, root, r)
        exceptions = [v > 0 for j, v in enumerate(n) if not (mask >> j & 1)]
        if root >= 12:
            exceptions.append(n[root-12] == 0)
        s.add(z3.Or(exceptions))
    assert s.check() == z3.unsat, w


def main():
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall.json').read_text())
    registered = {key(tuple(map(int, w))) for w in data} | {key(MIRROR)}
    assert len(registered) == len(data) + 1
    found = set()
    for w in words():
        if prune(w):
            found.add(key(w))
    assert found == registered, (found - registered, registered - found)
    print('Mixed after pruning', Counter(len(set(w)) for w in found), flush=True)
    for w in sorted(data, key=lambda x: -len(links(tuple(map(int, x))))):
        v = tuple(map(int, w))
        verify(v, prune(v), *data[w])
    print('Cells by size', Counter(len(f) for cells, _ in data.values() for f, m in cells))
    print('Exclusions by radius', Counter(r for _, cuts in data.values() for _, _, r in cuts))
    print('Verified', len(data), 'linear systems')


if __name__ == '__main__':
    main()
