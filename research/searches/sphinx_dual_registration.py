"""Two triangle registrations and one hub pattern with reflection-fixed labels."""
from collections import Counter
from itertools import permutations
from math import gcd
from pathlib import Path
import argparse
import json
OUTPUT = Path('research/certificates/sphinx-dual-registration.json')


def words(w=(), k=0):
    if len(w) == 6:
        yield w
        return
    for a in range(min(k + 1, 6)):
        yield from words(w + (a,), max(k, a + 1))


def normalize(t):
    m = {}
    return tuple((m.setdefault(a, len(m)) for a in t))


def canon(t):
    return min((normalize(u) for u in poses(t)))


def pair(i, j):
    return (min(i, j), max(i, j))


def vectors(t):
    return [t.count(i) for i in range(6)]


def divisor(a, b):
    return gcd(*(x - y for x, y in zip(a, b)))


def chords(t):
    return Counter((pair(t[i], t[i + 1]) for i in (0, 2, 4)))


def orbit(q):
    return {r[i:] + r[:i] for r in [q, q[::-1]] for i in range(6)}


def necklaces(c):
    return [q for q in sorted(set(permutations(tuple((i for i, v in enumerate(c) for _ in range(v)))))) if min(orbit(q)) == q]


def gen_hubs(t, s):
    a, b = (vectors(t), vectors(s))
    g = divisor(a, b)
    if g == 1:
        return
    A, B = (chords(t), chords(s))
    if not g:
        g = gcd(*(2 * (A[e] - B[e]) for e in A.keys() | B.keys()))
    if g == 1:
        return
    # An interior proportion h/g is necessary unless both counts agree.
    for h in range(1, g or 2):
        k = g or 2
        c = [x + (y - x) * h // k for x, y in zip(a, b)]
        edges = {e: 2 * (A[e] * (k - h) + B[e] * h) for e in A.keys() | B.keys()}
        if any((n % k for n in edges.values())):
            continue
        need = {e: n // k for e, n in edges.items()}
        for q in necklaces(c):
            if Counter((pair(q[i - 1], q[i]) for i in range(6))) == need:
                yield q


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    counts = Counter()
    records = {}
    for t in words():
        if canon(t) != t:
            continue
        counts['t'] += 1
        a = vectors(t)
        for s in words((), 1 + max(t)):
            if s in poses(t):
                continue
            if divisor(a, vectors(s)) == 1:
                continue
            if t > canon(s):
                continue
            # Joint normalization retains coincidences between the two words.
            variants = [x + y for a, b in [(t, s), (s, t)] for x in poses(a) if normalize(x) == t for y in poses(b)]
            if t + s != min(map(normalize, variants)):
                continue
            counts['balanced_spokes'] += 1
            keep = [r for r in variants if normalize(r) == t + s]
            for k in sorted(set(gen_hubs(t, s))):
                counts['before_stabilizer'] += 1
                if t + s + k != min((normalize(r + u) for r in keep for u in orbit(k))):
                    continue
                key = ''.join(map(str, t + s + k))
                assert key not in records
                if not star(t, s, k):
                    records[key] = 0
                    counts['no_spoke_cycle'] += 1
                    continue
                n, pattern = assignments(t, s, k)
                assert n, ('unresolved', t, s, k)
                if n < 0:
                    records[key] = -n
                    counts[f'radius_{-n}'] += 1
                else:
                    records[key] = pattern
                    counts[f'index_{n}'] += 1
    answer = json.dumps(records, sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        assert answer == OUTPUT.read_text()
    else:
        OUTPUT.write_text(answer)
    print(dict(sorted(counts.items())), len(records))


def poses(t):
    return {r[i:] + r[:i] for r in (t, t[::-1]) for i in [0, 2, 4]}


def star(t, s, q):
    S = poses(t) | poses(s)
    links = [[(row[3], row[4]) for row in S if row[:2] == (q[i], q[(i + 1) % 6])] for i in range(6)]
    pairs = links[0]
    for e in links[1:]:
        pairs = {(u, w) for u, v in pairs for x, w in e if v == x}
    return any((u == v for u, v in pairs))


def assignments(t, s, q):
    S = poses(t) | poses(s)
    st = sorted(orbit(q))
    pairs = []
    for d in range(6):
        options = {}
        for i, k in enumerate(st):
            options.setdefault((k[d], k[(d + 1) % 6]), []).append(i)
        pairs.append(options)
    from itertools import product
    rows = [[(a, b, c) for x, y, z, j, k, w in sorted(S) for a, b, c in product(pairs[d].get((x, y), ()), pairs[d + 2].get((z, j), ()), pairs[d + 4].get((k, w), ()))] for d in (0, 1)]
    # Reindex triangles based at direction 1 to direction 3.
    rows[1] = [(b, c, a) for a, b, c in rows[1]]
    ns = len(st)

    def solve(P, R):

        def search(M):
            changed = True
            while changed:
                changed = False
                for a, b, c, d in R:
                    x = y = z = 0
                    for i, j, k in rows[d]:
                        if not M[a] >> i & M[b] >> j & M[c] >> k & 1:
                            continue
                        if a == b and i != j or (b == c and j != k) or (a == c and i != k):
                            continue
                        x |= 1 << i
                        y |= 1 << j
                        z |= 1 << k
                    if not x:
                        return
                    if (x, y, z) != (M[a], M[b], M[c]):
                        M[a], M[b], M[c] = (x, y, z)
                        changed = True
            if all((x.bit_count() == 1 for x in M)):
                return [st[x.bit_length() - 1] for x in M]
            a = min((i for i in range(P) if M[i].bit_count() > 1), key=lambda j: M[j].bit_count())
            for i in range(ns):
                if M[a] & 1 << i:
                    r = M.copy()
                    r[a] = 1 << i
                    z = search(r)
                    if z:
                        return z
        return search([(1 << ns) - 1] * P)
    for n in range(1, 5):
        for w in range(1, n + 1):
            if n % w:
                continue
            h = n // w
            for b in range(w):

                def f(x, y):
                    return (x - b * (y // h)) % w + w * (y % h)
                R = [(f(x, y), f(x + sg, y), f(x, y + sg), d) for x in range(w) for y in range(h) for d, sg in enumerate((1, -1))]
                y = solve(n, R)
                if y:
                    return (n, (w, h, b, y))
        if n in [2, 3]:
            r = [2, 3].index(n) + 1
            A = {(x, y): 0 for x in range(-r, r + 1) for y in range(-r, r + 1) if abs(x + y) <= r}
            A = {v: j for j, v in enumerate(A)}
            R = [(i, A[x + sg, y], A[x, y + sg], d) for (x, y), i in A.items() for d, sg in enumerate((1, -1)) if (x + sg, y) in A and (x, y + sg) in A]
            if not solve(len(A), R):
                return (-r, False)
    return (0, None)
if __name__ == '__main__':
    run()
