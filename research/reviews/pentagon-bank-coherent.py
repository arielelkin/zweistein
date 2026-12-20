"""Brute-force sign tests and subdivided oriented surface check, no producer imports."""
from ast import literal_eval
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

W = "0145601234"
slots = range(10)
tests = range(7)


def step(i, n=1):
    return i - i % 5 + (i + n) % 5


def pairs(t):
    return zip(t, t[1:] + t[:1])


def signs(k):
    z = [1]
    for j in range(6):
        z.append(z[-1] if j == k else -z[-1])
    assert [i for i in tests if z[i] == z[(i+1)%7]] == [k]
    return [z[int(x)] for x in W]


def spoke(x, y):
    return step(x), step(y, -1)


def join(x, y):
    i, j = spoke(x, y)
    return i != j and all(
        (s[x] == s[i]) + (s[j] == s[y]) + (s[i] != s[j]) + (s[x] == s[y]) == 1
        for s in patterns)


def triple(t):
    if any(set(t) == {x, step(x), step(x, 2)} for x in t):
        return False
    return all(sum((s[x] == s[step(x)]) + (s[step(x)] != s[y]) for x, y in pairs(t)) == 1
               for s in patterns)


def banks():
    # A join has >=2 changes across tests and internal changes never
    # repeat a test. Directly test all lists up to 1 + floor(7/2).
    allowed = {(x, y) for x, y in product(slots, repeat=2) if join(x, y)}
    assert all(sum(s[x] != s[y] for s in patterns) >= 2 for x, y in allowed)
    for n in range(1, 5):
        good = [u for u in product(slots, repeat=n) if set(zip(u, u[1:])) <= allowed]
        for u, v in combinations_with_replacement(good, 2):
            if sorted(W[i] for i in u) != sorted(W[i] for i in v):
                continue
            if all(sum(a != b for a, b in pairs([s[i] for i in u] + [-s[i] for i in v])) == 2
                   for s in patterns):
                assert [W[i] for i in u] == [W[i] for i in v]
                yield u, v


def ends(b):
    u, v = b
    return {(u[0], v[-1]), (v[0], u[-1])}


def needs(a):
    if len(a) == 3:
        return {(step(x), y) for x, y in pairs(a)}
    return {spoke(x, y) for u in a for x, y in zip(u, u[1:])}


def supports():
    blocks = set(banks())
    stars = {t for t in product(slots, repeat=3) if t[0] == min(t) and triple(t)}
    assert (len(blocks), len(stars)) == (63, 22)
    while True:
        r = set.union(*(ends(b) for b in blocks))
        q = set.union(*(needs(a) for a in blocks | stars))
        dead = {a for a in blocks | stars if needs(a) - r or (len(a) == 2 and ends(a) - q)}
        if not dead:
            break
        blocks -= dead
        stars -= dead
    assert (len(blocks), len(stars)) == (17, 8)
    assert all(len({i//5 for i in t}) == 2 for t in stars)
    whole = {b for b in blocks if len(b[0]) == 1}
    options = sorted(stars) + sorted(blocks - whole)
    assert len(options) == 14
    valid = set()
    for mask in product((False, True), repeat=14):
        used = frozenset(a for a, flag in zip(options, mask) if flag)
        demand = {e for a in used for e in needs(a)}
        matches = (blocks & used) | {b for b in whole if ends(b) <= demand}
        if demand != {e for b in matches for e in ends(b)}:
            continue
        if {i for b in matches for u in b for i in u} == set(slots):
            valid.add(used)
    return {u for u in valid if not any(v < u for v in valid)}


def cyclic(t):
    return min(t[i:] + t[:i] for i in range(len(t)))


def check(ts, banks, switches):
    assert len(ts) == len(banks) == 2
    ports = [e for t in ts for e in needs(t)] + [spoke(*b) for b in banks]
    assert len(set(ports)) == len(ports) == 8
    whole = set(ports) - set(banks)
    assert len(whole) == 6 and switches <= set(ports)
    assert sorted([i for i, j in whole] + [i for b in banks for i in b]) == list(slots)
    for i, j in whole:
        assert (j, i) in whole and W[i] == W[j]
        assert ((i, j) in switches) == (i == j or {i, j} == {2, 9})
    for b in banks:
        assert W[b[0]] != W[b[1]]
        e = spoke(*b)
        assert e in whole or (e != b and e in banks and spoke(*e) in whole)
        assert (b in switches) != (e in switches)
    # Check all strict relative orders. Subdivide the longer side, so
    # each two-side path contains three segments in positive traversal.
    for long in product(*banks):
        def pieces(i, h):
            return [(i, h, k) for k in range(1 + (i in long))]

        mate = {}
        for e in whole:
            i, j = e
            for h in range(2):
                mate[i, h, 0] = (j, h ^ (e in switches), 0)
        for x, y in banks:
            p, q = (pieces(x, h) + pieces(y, h ^ (spoke(x, y) in switches))
                    for h in range(2))
            assert len(p) == len(q) == 3
            # The pieces are min(x,y), |x-y|, min(x,y).
            mate.update(zip(p, q[::-1]))
            mate.update(zip(q, p[::-1]))
        left = {p for i in slots for h in (0, 1) for p in pieces(i, h)}
        assert mate.keys() == left and all(mate[mate[p]] == p != mate[p] for p in left)
        for i, j in ports:
            for h in range(2):
                assert mate[i, h, 0] == pieces(j, h ^ ((i, j) in switches))[-1]
        # At a segment's terminal corner advance, then cross to its mate.
        links = Counter()
        while left:
            start = p = min(left)
            seq = []
            while p in left:
                left.remove(p)
                i, h, k = p
                if k == 0 and i in long:
                    seq.append(-1)  # straight
                    p = mate[i, h, 1]
                else:
                    seq.append(i)
                    p = mate[step(i), h, 0]
            assert p == start
            links[cyclic(tuple(seq))] += 1
        wanted = [cyclic(t) for t in ts] + [(-1, x, step(y, -1)) for x, y in banks]
        assert links == Counter(wanted * 2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    patterns = [signs(k) for k in tests]
    result = supports()
    assert len(result) == 6
    src = Path(__file__).resolve().parents[1] / "certificates" / "pentagon-bank-coherent.txt"
    lines = src.read_text().splitlines()
    assert lines[:3] == ["Initial blocks and triples 63 22", "Remaining blocks and triples 17 8",
                         "Minimal supports 6"]
    for row in lines[3:]:
        ts, banks, switches = literal_eval(row.replace("] [", "], ["))
        result.remove(frozenset(ts + [(b, b) for b in banks]))
        check(ts, banks, set(switches))
    assert not result
    print(sys.version.split()[0], "passed counts, mixed triples, 6 supports and 24 split maps")
