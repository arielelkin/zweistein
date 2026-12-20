"""Complementary pentagon coverage for discrepancy {3}."""

import runpy
from itertools import product


import z3

from pentagon_bank_more import b, here, swaps

words = '01234', '02413'


def bit(r, j):
    return r >> int(j) & 1


def init(r):
    # Corner potentials r on P, r XOR 8 on Q. Effective signs on P are t.
    tests = [t for t in range(0, 32, 2)
             if all(sum(bit(t ^ (8*i), j) ^ bit(t ^ (8*i), k)
                        for j, k in zip(w, w[1:] + w[:1])) == 4
                    for i, w in enumerate(words))]
    assert tests == [20]
    b.tests = tests

    def sign(i, x):
        return sum(bit(t ^ i, x) << j for j, t in enumerate(tests))

    # C = corner agreements of effective signs. H and G compare labels
    # within a block, using u = r XOR t on both species.
    b.L = {a: ''.join(words)[a[0] if a[1] == 1 else b.adj(a[0], -1)] for a in b.darts}
    b.C = {a: 1 ^ sign((a[0] // 5)*8, b.L[a]) ^ sign((a[0] // 5)*8, b.L[b.rev(a)])
           for a in b.darts}
    b.H = {(x, y): sign(r, x) ^ sign(r, y) for x, y in product(words[0], repeat=2)}
    b.G = {(x, y): b.H[b.L[x], b.L[y]] for x, y in product(b.darts, repeat=2)}

    def generate(m, p=(), mask=0):
        # On each test at most one agreement or differing ray is possible.
        if len(p) == m:
            yield p, mask
            return
        for a in b.darts:
            h = b.G[b.rev(p[-1]), a] if p else 0
            if (h & b.C[a]) | (mask & (h | b.C[a])):
                continue
            yield from generate(m, p + (a,), mask | h | b.C[a])

    legal = set()
    for k in (2, 3, 4):
        for p, mask in generate(k):
            g = b.G[b.rev(p[-1]), p[0]]
            for f in (0, 1):
                if not 2 + f <= k <= 3 + f:
                    continue
                last = g if f else 1 ^ g
                if k == 2 + f and mask != 1 ^ last:
                    continue
                if k == 3 + f and (mask or last):
                    continue
                if k == 2 and any(p[0][0] == b.adj(p[1][0], d) for d in (1, -1)):
                    continue
                if k == 3 and f and any(
                    b.budget(p) == tuple(sorted((i, b.adj(i, 1), b.adj(i, 2)))) for i in range(10)
                ):
                    continue
                if p == min(b.rings(p, f)):
                    legal.add((f, p))
    b.rays = {(f, p): [tuple(sorted((b.rev(a), c))) for a, c in zip(p, p[1:] + p[:f])]
              for f, p in legal}
    return legal



from pentagon_bank_more import ray_solver


def systems():
    base = runpy.run_path(str(here/'parity-five.py'))
    cells = set(base['maps']())
    perms = list(base['relabelings']())
    # Two P triangles centered at 0 and 3, then the relabelings.
    idx = {''.join(sorted((v[i-1], v[i]))): 5*j+i
           for j, v in enumerate(words) for i in range(5)}
    for d in perms:
        pair = ('FA40 A01 B14', 'FA23 A34 B42')
        cells.add(tuple(sorted(
            (2, tuple(sorted(idx[''.join(sorted(x[1:]))] for x in t.translate(d)[1:].split())))
            for t in pair)))
    assert len(cells) == 95
    return sorted(cells), perms


def representatives(perms):
    remaining = set(range(0, 32, 2))
    while remaining:
        r = min(remaining)
        orbit = set()
        for d in perms:
            if '3'.translate(d) != '3':
                continue
            q = r ^ (8 if 'A'.translate(d) == 'B' else 0)
            h = sum(1 << int(str(i).translate(d)) for i in range(5) if bit(q, i))
            orbit.add(h ^ 31 if h & 1 else h)
        print('orbit', sorted(orbit))
        assert orbit <= remaining and r in orbit
        remaining -= orbit
        yield r


def sep(r, cells):
    legal = init(r)
    stars = b.keep(legal)
    print(r, len(legal), len(stars), flush=True)
    s, active, angles = ray_solver(stars)
    # Omit the mismatch-positivity clause of ray_solver. Keep the triple.
    mismatch = z3.Or([x for st, x in active.items()
                      for pair in b.rays[st] if b.L[pair[0]] != b.L[pair[1]]
                      for _ in range(2)])
    # ray_solver groups by dart and mask, causing a different ordering.
    propped = list(s.assertions())
    verify = z3.Solver()
    verify.add(propped[-2] != mismatch)
    assert verify.check() == z3.unsat
    s = z3.Solver()
    # Delete the ten index coverage assumptions as well.
    covered = []
    for i in range(10):
        clause = z3.Or([x for (f, p), x in active.items() if i in b.budget(p)])
        assert any(z3.eq(a, clause) for a in propped)
        covered.append(clause)
    s.add(*[a for a in propped[:-2] if not any(z3.eq(a, c) for c in covered)], propped[-1])
    tile_cycles(s, active)
    for eq in cells:
        s.add(z3.Or([sum(angles[i] for i in p) != q for q, p in eq]))
    h, counts = b.model(stars, angle=False, unrestricted=True)
    swaps(h, counts)
    for st, flag in active.items():
        h.add(flag == (counts[st] > 0))
    cuts = 0
    while True:
        status = s.check()
        if status != z3.sat:
            print(r, 'cuts', cuts, 'status', status, flush=True)
            assert status == z3.unsat
            break
        m = s.model()
        terms = [y if z3.is_true(m[y]) else z3.Not(y) for y in active.values()]
        assert h.check(*terms) == z3.unsat
        s.add(z3.Or([z3.Not(u) for u in h.unsat_core()]))
        cuts += 1


def tile_cycles(s, active):
    transitions = [{} for _ in range(10)]
    for (f, p), x in active.items():
        for i, (j, d) in enumerate(p):
            first = 'T' if not f and i == 0 else b.rev(p[i-1])
            second = 'T' if not f and i == len(p)-1 else p[(i+1) % len(p)]
            # d selects the first dart. Record neighbors on -1 and +1 in order.
            prev, nxt = (first, second) if d == -1 else (second, first)

            def state(q, k):
                return q if q == 'T' or b.L[q] == b.L[j, k] else 'M'

            pair = state(prev, -1), state(nxt, 1)
            transitions[j].setdefault(pair, []).append(x)

    def join(p, q):
        if p == 'T':
            return q in ('T', 'M')
        if p == 'M':
            return q == 'T'
        return b.flip(p) == q

    test = [{pair: z3.Or(xs) for pair, xs in tr.items()} for tr in transitions]
    for j, tr in enumerate(test):
        for start in dict.fromkeys(y for x, y in tr):
            m = {start: z3.BoolVal(True)}
            for step in (1, 2, 3, 4):
                t = test[b.adj(j, step)]
                m = {v: z3.Or([z3.And(w, z3.Or([x for k, x in m.items() if join(k, p)]))
                               for (p, q), w in t.items() if q == v])
                     for v in dict.fromkeys(y for x, y in t)}
            for (p, q), w in tr.items():
                if q == start:
                    s.add(z3.Implies(w, z3.Or([x for k, x in m.items() if join(k, p)])))


if __name__ == '__main__':
    cells, perms = systems()
    for r in representatives(perms):
        sep(r, cells)
