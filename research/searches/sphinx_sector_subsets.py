"""One triangular signal template with arbitrary permitted vertex words.

Each directed edge carries a label. Reflection conjugates all labels.
For every template give a finite cover by positive and negative families.
See ../lemmas/sphinx-sector-subsets.md for definitions and scope.
"""

import argparse
from collections import Counter, defaultdict
from functools import cache
import json
from pathlib import Path


OUTPUT = Path("research/certificates/sphinx-sector-subsets.json")
DIRECTIONS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def conjugate(x):
    return -x if x % 2 else x


def words(w=(), letters=()):
    if len(w) == 6:
        yield w
        return
    for a in letters:
        yield from words(w + (a,), letters)
    i = max(letters, default=0) // 2 + 1
    yield from words(w + (2*i,), letters + (2*i,))
    yield from words(w + (2*i+1,), letters + (2*i+1, -2*i-1))


def rename(w):
    names = {}
    i = 0
    for a in w:
        if a not in names:
            i += 1
            names[a] = 2*i + a % 2
            names[conjugate(a)] = conjugate(names[a])
    return tuple(names[a] for a in w)


def rotate(w, d):
    return w[d:] + w[:d]


def orbit(w, step):
    return sorted({rotate(r, i)
                   for r in (w, tuple(map(conjugate, w[::-1])))
                   for i in range(0, 6, step)})


def allstars(template):
    # A sector at a chosen center v is written with v first. The next
    # sector must agree on both labels of their common edge.
    poses = orbit(template, 2)
    adj = {s: [u for u in poses if (s[1], s[4]) == (u[0], u[3])] for s in poses}
    found = defaultdict(list)

    def grow(w):
        if len(w) == 6:
            if w[0] in adj[w[-1]]:
                q = tuple(s[0] for s in w)
                found[orbit(q, 1)[0]].append(tuple(w))
            return
        for s in (poses if not w else adj[w[-1]]):
            grow(w+[s])

    grow([])
    return found


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length()-1
        m -= b


@cache
def torus(w, h, s):
    def residue(a, b):
        return (a-s*(b//h)) % w + w*(b % h)
    return [[residue(i % w+x, i//w+y) for x, y in DIRECTIONS] for i in range(w*h)]


@cache
def ball(r):
    pts = [(x, y) for x in range(-r, r+1) for y in range(-r, r+1) if abs(x+y) <= r]
    idx = {v: i for i, v in enumerate(pts)}
    return [[idx.get((a+x, b+y), -1) for x, y in DIRECTIONS] for a, b in pts]


def explore(t, stars):
    keys = sorted(stars)
    st = [s for k in keys for s in stars[k]]
    types = [i for i, k in enumerate(keys) for _ in stars[k]]
    masks = [sum(1 << j for j, v in enumerate(types) if v == i) for i in range(len(keys))]
    neigh = []
    for d in range(6):
        # The two faces at an edge of direction d have indices d and d-1.
        # At the other endpoint they have indices d+2 and d+3.
        lookup = defaultdict(int)
        for i, s in enumerate(st):
            lookup[s[(d+2) % 6], s[(d+3) % 6]] |= 1 << i
        neigh.append([lookup[rotate(a[d], 2), rotate(a[d-1], 4)] for a in st])

    @cache
    def support(d, m):
        u = 0
        for i in bits(m):
            u |= neigh[d][i]
        return u

    def prune(m):
        while m:
            a = m
            for d in range(6):
                m &= support(d, m)
            if a == m:
                break
        return m

    def solve(m, graph):
        n = len(graph)

        def search(domains, pending):
            while pending:
                a = pending.pop()
                for d, b in enumerate(graph[a]):
                    if b == -1:
                        continue
                    nxt = domains[b] & support(d, domains[a])
                    if not nxt:
                        return
                    if nxt != domains[b]:
                        domains[b] = nxt
                        pending.add(b)
            if all(x.bit_count() == 1 for x in domains):
                return [v.bit_length()-1 for v in domains]
            a = min((i for i in range(n) if domains[i].bit_count() > 1),
                    key=lambda j: domains[j].bit_count())
            for b in bits(domains[a]):
                copy = domains.copy()
                copy[a] = 1 << b
                x = search(copy, {a})
                if x:
                    return x
        return search([m]*n, set(range(n)))

    seen = set()
    yes = {}
    no = {}

    def visit(u):
        if not u or u in seen:
            return
        seen.add(u)
        for a in yes:
            if a & u == a:
                for i in bits(a):
                    visit(u ^ (1 << i))
                return
        if any(u & v == u for v in no):
            return
        m = prune(sum(masks[i] for i in bits(u)))
        if not m:
            no[u] = 0
            return
        tests = {2: [1], 4: [2], 8: [3], 12: [4, 5, 6, 7]}
        for n in range(1, 19):
            for w in range(1, n+1):
                if n % w:
                    continue
                for s in range(w):
                    form = (w, n//w, s)
                    y = solve(m, torus(*form))
                    if y:
                        k = sum(1 << i for i in {types[j] for j in y})
                        yes[k] = (form, [tuple(face[0] for face in st[j]) for j in y])
                        for i in bits(k):
                            visit(u ^ (1 << i))
                        return
            for r in tests.get(n, []):
                if not solve(m, ball(r)):
                    no[u] = r
                    return
        raise AssertionError(("unresolved", t, u))

    visit((1 << len(keys))-1)
    support.cache_clear()
    # Minimal positive and maximal negative masks suffice.
    return {"template": t, "hubs": keys,
            "yes": [[u, *yes[u]] for u in sorted(yes) if not any(v != u and u & v == v for v in yes)],
            "no": [[u, no[u]] for u in sorted(no) if not any(v != u and u & v == u for v in no)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    counts = Counter()
    cases = []
    for t in words():
        counts["label_words"] += 1
        if t != min(map(rename, orbit(t, 2))):
            continue
        counts["representatives"] += 1
        stars = allstars(t)
        if not stars:
            continue
        counts["with_star"] += 1
        counts["subsets"] += (1 << len(stars))-1
        record = explore(t, stars)
        counts["positive_masks"] += len(record["yes"])
        counts["negative_masks"] += len(record["no"])
        for u, form, y in record["yes"]:
            counts[f"index_{len(y)}"] += 1
        for u, r in record["no"]:
            counts[f"radius_{r}"] += 1
        cases.append(record)
    answer = json.dumps({"counts": counts, "cases": cases}, sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        assert OUTPUT.read_text() == answer
    else:
        OUTPUT.write_text(answer)
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
