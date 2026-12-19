"""Finite sign obstruction. See ../lemmas/pentagon-extra-metric.md."""
from itertools import product
from collections import Counter


def tests(cycle):
    for i in range(5):
        yield dict(zip(cycle[i:] + cycle[:i], (1, 1, -1, 1, -1)))


def signatures(a, b):
    for A, B in product(tests(a), tests(b)):
        for k in [-1, 1]:
            if all(A[x] == k * B[x] for x in 'UV'):
                yield A | {x: k*y for x, y in B.items()}


def scan(a, b):
    ts = list(signatures(a, b))
    assert len(ts) <= 17
    for s in product([-1, 0, 1], repeat=8):
        if min(s) != -1 or max(s) != 1 or s >= tuple(-x for x in s):
            continue
        r = {x: y for x, y in zip('UVabcdef', s) if y}
        if set(r) & set('abc') and set(r) & set('def'):
            T = [t for t in ts if len({t[x]*y for x, y in r.items()}) > 1]
            assert T
            yield r, T


def audit(a, b, r, T):
    S = []
    C = []
    for c in (a, b):
        for i in range(5):
            v, y, x, z, w = [c[j % 5] for j in range(i-2, i+3)]
            C.extend([(x, z), (z, x)])
            if all(t[y] != t[x] != t[z] for t in T):
                S.extend([(v, y, x, z, w), (w, z, x, y, v)])

    def possible(x, y, z, w):
        # Starting transverse sides y,z and their opposite-end neighbors x,w.
        if y == z:
            return not any(t[x] == t[y] and t[z] == t[w] for t in T)
        if all(all(t[p] != t[q] for t in T) for p, q in [(x, y), (w, z)]):
            return True
        masks = {q: {i for i, t in enumerate(T) if t[q] != t[y]} for q in r}
        for i, j in product(r, repeat=2):
            if r[i] != r[j] and masks[i] & masks[j]:
                return False
            if r[i] == r[j] and not (masks[i] <= masks[j] or masks[j] <= masks[i]):
                return False
        return any(all(t[p] != t[q] or t[m] != t[q] for t in T)
                   for p, q in [(x, y), (w, z)] for m in r)

    edges = {(i, j) for i, j in product(S, repeat=2)
             if all(t[i[2]] == t[j[2]] for t in T)
             and (i[2] != j[2] or i[3] == j[1])
             and possible(i[4], i[3], j[1], j[0])}
    # Edges admitting 20 further transitions.
    for _ in range(20):
        edges = {(i, j) for i, j in edges if any(k == j for k, l in edges)}
    if not edges:
        return 'short'
    if a != 'UaVbc' or b != 'UdVef' or not all(
            {i[2], j[2]} == {'a', 'd'} and i[3] == j[1] for i, j in edges):
        return 'open'

    half = False
    for h, x, y in [('U', 'c', 'f'), ('V', 'b', 'e')]:
        assert any(t[h] == t[x] or t[h] == t[y] for t in T)
        thirds = [(z, w) for z, w in C if all(
            sum((t[h] == t[x], t[h] == t[y], t[x] != t[z],
                 t[y] != t[w], t[z] == t[w])) == 1 for t in T)]
        assert all({z, w} in [{'b', 'c'}, {'e', 'f'}] for z, w in thirds)
        if set(r) in [{'b', 'f'}, {'c', 'e'}]:
            assert all(set(r) in [{x, z}, {y, w}] for z, w in thirds)
            for i, j in C:
                if i in r:
                    assert any(t[i] == t[j] for t in T)
        if not thirds:
            half = True
    if half:
        return 'half'
    assert set(r) in [{'b', 'f'}, {'c', 'e'}]
    assert all(len({t[x] for x in r}) == 1 for t in T)
    return 'proportional'


if __name__ == '__main__':
    for a, b in [('UVabc', 'UVdef'), ('UVabc', 'UdVef'), ('UaVbc', 'UdVef')]:
        counts = Counter()
        for r, T in scan(a, b):
            result = audit(a, b, r, T)
            counts[result] += 1
            if result == 'open':
                print('open', r)
        print(a, b, counts)
