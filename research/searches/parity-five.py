"""Complementary pentagon coverage for all 16 potentials with discrepancy {1,2}."""

from collections import Counter
from itertools import product, permutations
import json

import z3

from pentagon_bank_more import b, check, here, swaps

words = '01234', '02413'


def bit(r, j):
    return r >> int(j) & 1


def init(r):
    # Corner potentials r on P, r XOR 6 on Q. Effective signs on P are t.
    tests = [t for t in range(0, 32, 2)
             if all(sum(bit(t ^ (6*i), j) ^ bit(t ^ (6*i), k)
                        for j, k in zip(w, w[1:] + w[:1])) == 4
                    for i, w in enumerate(words))]
    assert tests == [10, 26]
    b.tests = tests

    def sign(i, x):
        return sum(bit(t ^ i, x) << j for j, t in enumerate(tests))

    # C = corner agreements of effective signs. H and G compare labels
    # within a block, using u = r XOR t on both species.
    b.L = {a: ''.join(words)[a[0] if a[1] == 1 else b.adj(a[0], -1)] for a in b.darts}
    b.C = {a: 3 ^ sign((a[0] // 5)*6, b.L[a]) ^ sign((a[0] // 5)*6, b.L[b.rev(a)])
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
                last = g if f else 3 ^ g
                if k == 2 + f and mask != 3 ^ last:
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


def relabelings():
    for sig in permutations(words[0]):
        for t in ('AB', 'BA'):
            # Merge the old label 5 with 3 before permuting.
            d = str.maketrans('012345AB', ''.join(sig) + sig[3] + t)
            if all(w.translate(d) in v*2 + ' ' + v[::-1]*2
                   for w, v in zip(words, words if t == 'AB' else words[::-1])):
                yield d


def maps():
    cells = {}
    perms = list(relabelings())
    assert len(perms) == 20
    data = json.loads((here.parent/'certificates/pentagon-bank-one.json').read_text())[1]
    for row in data:
        for d in perms:
            m = [[f.translate(d), c] for f, c in row]
            try:
                eq, _, _ = check(words, m)
            except AssertionError:
                continue
            cells[tuple(sorted(eq))] = m
    assert len(cells) == 85
    counts = Counter()
    banks = Counter()
    for key, row in cells.items():
        eq, n, sizes = check(words, row)
        assert tuple(sorted(eq)) == key
        counts[n] += 1
        banks.update(sizes)
    print('cells', len(cells), 'sizes', counts, 'banks', banks, flush=True)
    return cells


def search(r, cells):
    legal = init(r)
    stars = b.keep(legal)
    s, v = b.model(stars)
    swaps(s, v)
    for eq in cells:
        s.add(z3.Or([sum(b.a[i] for i in p) != q for q, p in eq]))
    status = s.check()
    print(r, 'stars', len(legal), 'local', len(stars), 'uncovered', status, flush=True)
    assert status == z3.unsat


if __name__ == '__main__':
    assert __debug__
    cells = maps()
    for r in range(0, 32, 2):
        search(r, cells)
