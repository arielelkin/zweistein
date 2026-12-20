"""Directed bank and vertex supports for 01456 and 01234."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations

W = (0, 1, 4, 5, 6, 0, 1, 2, 3, 4)
ALL = set(range(7))
SIDES = set(range(10))


def shift(i, step=1):
    return i - i % 5 + (i + step) % 5


def sign(x, k):
    # Agree across the link from k to k+1, alternate on the other six.
    return (x - k - 1) % 7 % 2


def change(i, j):
    return {k for k in ALL if sign(W[i], k) != sign(W[j], k)}


def corner(i):
    return ALL - change(i, shift(i))


def spoke(x, y):
    return shift(x), shift(y, -1)


def ends(block):
    u, v = block
    return {(u[0], v[-1]), (v[0], u[-1])}


def joins(block):
    return {spoke(x, y) for bank in block for x, y in zip(bank, bank[1:])}


def rays(triple):
    return {(shift(x), y) for x, y in zip(triple, triple[1:] + triple[:1])}


def disjoint(parts):
    return all(not p & q for p, q in combinations(parts, 2))


def banks(v, used):
    yield v
    x = v[-1]
    for y in range(10):
        delta = change(x, y)
        if not delta or delta & used:
            continue
        i, j = spoke(x, y)
        if i == j:  # consecutive supplementary angles
            continue
        parts = [corner(x), corner(j), change(i, j)]
        if disjoint(parts) and set.union(*parts) == delta:
            yield from banks(v + (y,), used | delta)


def inventory():
    by = defaultdict(list)
    for x in range(10):
        for v in banks((x,), set()):
            by[tuple(W[j] for j in v)].append(v)
    blocks = {b for vs in by.values() for b in combinations_with_replacement(vs, 2)}
    triples = set()
    for t in permutations(range(10), 3):
        if t[0] != min(t) or any(set(t) == {x, shift(x), shift(x, 2)} for x in t):
            continue
        parts = [corner(x) for x in t] + [change(*e) for e in rays(t)]
        if disjoint(parts) and set.union(*parts) == ALL:
            triples.add(t)
    return blocks, triples


def prune(blocks, triples):
    while True:
        r = set().union(*(ends(b) for b in blocks))
        f = set().union(*(rays(t) for t in triples), *(joins(b) for b in blocks))
        keep_b = {b for b in blocks if ends(b) <= f and joins(b) <= r}
        keep_t = {t for t in triples if rays(t) <= r}
        if keep_b == blocks and keep_t == triples:
            return blocks, triples
        blocks, triples = keep_b, keep_t


def minimal(blocks, triples):
    # Only the triples and nontrivial banks impose angle equations.
    items = sorted(triples) + sorted(b for b in blocks if len(b[0]) > 1)
    found = []
    for r in range(1, len(items) + 1):
        for sub in combinations(items, r):
            if any(g <= set(sub) for g in found):
                continue
            need = set().union(*(rays(t) if t in triples else joins(t) for t in sub))
            if any(not ends(b) <= need for b in sub if b in blocks):
                continue
            valid = [b for b in blocks if (b in sub or len(b[0]) == 1) and ends(b) <= need]
            if need != set().union(*(ends(b) for b in valid)):
                continue
            if {i for b in valid for v in b for i in v} != SIDES:
                continue
            found.append(set(sub))
            yield sub


def check_cell(sub, triples):
    ts = [t for t in sub if t in triples]
    ss = [b[0] for b in sub if b not in triples]
    assert len(ts) == len(ss) == 2
    for b in sub:
        if b not in triples:
            v, u = b
            assert v == u and len(v) == 2 and W[v[0]] != W[v[1]]
    # Each corner occurs once, either in one triple or in a half-fan.
    flat = [i for x, y in ss for i in (x, shift(y, -1))]
    assert sorted(flat + [i for t in ts for i in t]) == list(range(10))
    ports = {spoke(*e) for e in ss} | set().union(*(rays(t) for t in ts))
    assert len(ports) == 8 and set(ss) <= ports
    whole = ports - set(ss)
    assert all(W[i] == W[j] and (j, i) in whole for i, j in whole)
    assert sorted([i for i, j in whole] + [i for e in ss for i in e]) == list(range(10))
    bit = {(i, j): int(i == j or {i, j} == {2, 9}) for i, j in whole}
    for _ in ss:
        for e in ss:
            if spoke(*e) in bit:
                bit[e] = 1 - bit[spoke(*e)]
    assert set(bit) == ports
    assert all(sum(bit[e] for e in rays(t)) % 2 == 0 for t in ts)
    print(ts, ss, sorted(e for e, v in bit.items() if v))


if __name__ == '__main__':
    b, t = inventory()
    print('Initial blocks and triples', len(b), len(t))
    b, t = prune(b, t)
    print('Remaining blocks and triples', len(b), len(t))
    cells = list(minimal(b, t))
    print('Minimal supports', len(cells))
    assert len(cells) == 6
    for cell in cells:
        check_cell(cell, t)
