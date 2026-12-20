"""Independent endpoint-flag check. Only the differential tests import the producer."""
import json
import runpy
import sys
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path

root = Path(__file__).resolve().parents[1]
word = '0001203044'
rows = [
    ('0011200314', '0055 166 278 399 4488 5577'),
    (word, '0066 0088 155 177 258 267 3366 3388 4444 999'),
    (word, '0055 0077 166 188 258 267 3355 3377 4444 999'),
]


def shift(i, n=1):
    return i // 5 * 5 + (i + n) % 5


# The two flags at native corner i. Even flags begin a side and odd flags end one.
def sector(i):
    return 2 * shift(i, -1) + 1, 2 * i


def canonical(p):
    back = tuple(t[::-1] for t in reversed(p))
    return min(r[k:] + r[:k] for r in (p, back) for k in range(len(r)))


def links(w, totals):
    for s in totals.split():
        for p in set(permutations(map(int, s))):
            for r in product(*[(sector(i), sector(i)[::-1]) for i in p]):
                if all(w[r[k-1][1]//2] == w[a//2] for k, (a, b) in enumerate(r)):
                    yield canonical(r)


def rays(terms):
    # A dart is a ray marked with an ordered choice of incident tiles.
    for t in terms:
        if len(t) == 2:
            yield t, None, None, *t
        else:
            for j, (a, b) in enumerate(t):
                i = (j-1) % len(t)
                yield t, i, j, t[i][1], a


def swap(d):
    t, i, j, a, b = d
    return t, j, i, b, a


def node(d):
    t, i, j, a, b = d
    return (t, i) if i is not None else shift(a//2, a%2)


def opposite(e):
    d, f = e
    return (swap(f), swap(d)) if d[-1] % 2 else (swap(d), swap(f))


def survive(terms):
    by_flags = defaultdict(set)
    for d in rays(terms):
        for r in (d, swap(d)):
            by_flags[r[-2:]].add(r)
    edges = {(d, f) for (a, b), ds in list(by_flags.items()) if a % 2 == 0
             for d in ds for f in by_flags[a ^ 1, b ^ 1]}
    while edges:
        adj = defaultdict(list)
        for e in edges:
            adj[node(e[0])].append(e)

        @cache
        def reachable(v, end, steps):
            if not steps:
                return v == end
            return any(reachable(node(e[1]), end, steps-1) for e in adj.get(v, ()))

        used = {e for e in edges if reachable(node(e[1]), node(e[0]), 4)}
        paired = {e for e in used if opposite(e) in used}
        seen = defaultdict(set)
        for e in paired:
            for t, i, j, a, b in e:
                seen[t].add(i)
        ok = {t for t, marks in seen.items() if len(t) == 2 or len(marks) == len(t)}
        new = {e for e in paired if all(d[0] in ok for d in e)}
        if new == edges:
            return ok
        edges = new
    return set()


def totals(ts):
    return {''.join(sorted(str((a if a%2 == 0 else b)//2)
                           for a, b in t)) for t in ts}


def main():
    union = set()
    for (w, sig), n in zip(rows, (9, 13, 13), strict=True):
        ts = set(links(w, sig))
        assert len(ts) == n and not survive(ts)
        if w == word:
            union |= ts
    forced = survive(union)
    assert (len(union), len(forced)) == (19, 11)
    assert totals(forced) == set('0055 0088 166 177 258 3366 3377 4444 999'.split())
    assert all(not survive(forced - {t}) for t in forced)
    print('empty: 9, 13, 13. union: 19 -> 11, every deletion empties')
    cell = runpy.run_path(str(Path(__file__).with_name('pentagons-six-lengths.py')))['cell']
    certificate = json.loads((root / 'certificates/sparse-tori.json').read_text())
    counts = Counter(''.join(map(str, sorted(r))) for r in cell(word, *certificate[word]))
    assert set(counts) == set('0058 167 258 3367 4444 999'.split())
    print('cell', sorted(counts.items()))
    compare(union)


def signed(t):
    if len(t) == 2:
        def mark(x, s):
            return shift(x//2, x%2), s if x%2 == 0 else -s
        return min((mark(a, 1), mark(b, -1)) for a, b in (t, t[::-1]))
    p = tuple((b//2, 1) if b%2 == 0 else (a//2, -1) for a, b in t)
    q = tuple((i, -s) for i, s in reversed(p))
    return min(r[k:] + r[:k] for r in (p, q) for k in range(len(r)))


def compare(union):
    sys.path.insert(0, str(root / 'searches'))
    source = runpy.run_path(str(root / 'searches/sparse-tori.py'))
    high = {(x, y) for x, y in combinations_with_replacement(range(20), 2)
            if word[x//2] == word[y//2]}
    low = set(map(signed, union))
    rays = set(map(signed, high))
    decode = {signed(t): t for t in union | high}
    assert len(decode) == len(union) + len(high)
    f = source['Filter'](low, rays)

    def test(s):
        actual = survive({decode[t] for t in s})
        result = set(map(signed, actual))
        assert result == f.surviving(s)
        return s - result

    test(f.terms)
    assert not test(rays)
    for t in f.terms:
        test(f.terms - {t})
    for seed in (low, {min(rays)}):
        target = min(test(seed))
        cut = f.cut(seed, target)
        assert cut and not cut & seed and target in test(f.terms - cut)
        assert all(target not in test((f.terms - cut) | {t}) for t in cut)
        print('target', target, 'cut', len(cut))
    print('mixed comparison', len(low), len(rays))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
