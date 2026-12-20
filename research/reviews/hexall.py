"""Independent checks for hexall.md. Run from repository root with assertions on."""
import json
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parents[1]
test = run_path(str(base / "searches/hexall.py"))
data = json.loads((base / "certificates/hexall.json").read_text())
D = tuple((start, hand) for start in range(6) for hand in (1, -1))


@cache
def relabel(s):
    return {tuple(sum(1 << ((i * hand + start) % 6) for i in indices)
                  for indices in s)
            for start, hand in D}


def orbit(w):
    # A name is a subset of 12 positions encoded by a bit mask.
    assert len(w) == 12 and len(set(w)) >= 4 and set(w[:6]) & set(w[6:])
    u, v = [relabel(tuple(tuple(i for i, t in enumerate(block) if t == name)
                          for name in sorted(set(w)))) for block in (w[:6], w[6:])]
    return {tuple(sorted(i | j << 6 for i, j in zip(a, b)))
            for x, y in ((u, v), (v, u)) for a in x for b in y}


@cache
def stirling(n, k):
    if n == 0 or k == 0:
        return int(n == k)
    return stirling(n-1, k-1) + k * stirling(n-1, k)


def coverage():
    pool = {}
    raw = Counter()
    for w in test["words"]():
        group = orbit(w)
        key = min(group)
        if key not in pool:
            raw[len(key)] += len(group)
            pool[key] = w
    for k in range(4, 13):
        disjoint = sum(stirling(6, a)*stirling(6, k-a) for a in range(k+1))
        assert raw[k] == stirling(12, k) - disjoint
    print(len(pool), "orbits covering", sum(raw.values()), "partitions", flush=True)
    return pool


def step(i, n):
    return i - i % 6 + (i + n) % 6


def versions(t):
    for seq in (t, tuple((i, -h) for i, h in t[::-1])):
        for j in range(3):
            yield seq[j:] + seq[:j]


def arms(t):
    # A ray is two ordered pairs of corners (near and far).
    for (i, h), (j, g) in zip(t, t[1:] + t[:1]):
        yield tuple(sorted(((i, step(i, h)), (j, step(j, -g)))))


def check_rays(t):
    def decode(edge):
        return tuple(sorted((step(i, end), step(i, 1-end)) for i, end in edge))
    for arm, ray in zip(arms(t), test["rays"](t), strict=True):
        assert decode(ray) == arm
        assert decode(test["far"](ray)) == tuple(sorted((b, a) for a, b in arm))


def stars(w):
    # Traces on the multigraph of lengths, with no ban on repeated edges.
    arcs = defaultdict(list)
    for i, end in enumerate(w):
        start = w[step(i, -1)]
        arcs[start, end].append((i, 1))
        arcs[end, start].append((i, -1))
    found = set()
    for x, y, z in product(set(w), repeat=3):
        for t in product(arcs[x, y], arcs[y, z], arcs[z, x]):
            if t == min(versions(t)):
                found.add(t)
    rows = {t: list(arms(t)) for t in found}
    while {i for t in found for i, h in t} == set(range(12)):
        supply = {e for t in found for e in rows[t]}
        bad = {t for t in found for e in rows[t]
               if tuple(sorted((b, a) for a, b in e)) not in supply}
        if not bad:
            if any(len({i//6 for i, h in t}) == 2 for t in found):
                return sorted(found)
            break
        found -= bad
    return []


def gluing(w, faces, mate):
    assert faces and set(faces) <= {-2, -1, 1, 2}
    native = []
    edges = []
    nxt = []
    for p, f in enumerate(faces):
        a = (abs(f)-1)*6
        corners = list(range(a, a+6))
        lengths = list(w[a:a+6])
        native += corners if f > 0 else [a] + corners[:0:-1]
        edges += lengths if f > 0 else lengths[::-1]
        nxt.extend(6*p + (i+1) % 6 for i in range(6))
    assert len(mate) == len(edges)
    # Merge both endpoint pairs across each seam and read the components.
    groups = [{i} for i in range(len(edges))]
    for i, j in enumerate(mate):
        assert 0 <= j < len(mate) and i != j and mate[j] == i
        assert edges[i] == edges[j]
        merged = groups[i] | groups[nxt[j]]
        for k in merged:
            groups[k] = merged
    assert {len(g) for g in groups} == {3}
    return sorted({tuple(sorted(native[i] for i in g)) for g in groups})


def patch(ll, mask, root, r):
    assert 0 < mask < 1 << len(ll) and r in (2, 3)
    disk = {(i, j) for i, j in product(range(-r, r+1), repeat=2)
            if abs(i+j) <= r}
    domains = {p: set(product(range(12), (-1, 1))) for p in disk}
    tables = {}
    for d, slot in ((1, 0), (-1, 3)):
        def labels(t):
            return tuple((step(i, -k*h), h)
                         for (i, h), k in zip(t, (slot, slot+4, slot+2)))
        table = [labels(v) for i, t in enumerate(ll) if (mask >> i) & 1
                 for v in versions(t)]
        for x, y in disk:
            tri = ((x, y), (x, y+d), (x+d, y))
            if set(tri) <= disk:
                tables[tri] = table
        if d == 1 and root >= 12:
            assert (mask >> (root-12)) & 1
            tables[(0, 0), (0, 1), (1, 0)] = [labels(ll[root-12])]
    if root < 12:
        assert root in (0, 6)
        domains[0, 0] = {(root, 1)}
    assert len(tables) == 6*r*r

    def empty(dom, constraints):
        while True:
            changed = False
            for tri, table in constraints.items():
                a, b, c = map(dom.get, tri)
                rows = [(i, j, k) for i, j, k in table if i in a and j in b and k in c]
                if not rows:
                    return True
                constraints[tri] = rows
                for p, col in zip(tri, zip(*rows)):
                    if len(set(col)) < len(dom[p]):
                        dom[p] = set(col)
                        changed = True
            if not changed:
                break
        p = min((p for p in dom if len(dom[p]) > 1), key=lambda p: len(dom[p]), default=None)
        return p is not None and all(empty(dom | {p: {v}}, constraints.copy()) for v in dom[p])

    assert empty(domains, tables)


def main():
    pool = coverage()
    surviving = {key for key, w in pool.items() if stars(w)}
    mirror = min(orbit(tuple(map(int, "001223000000"))))
    surviving.remove(mirror)
    counts = defaultdict(Counter)
    for word, (cells, cuts) in data.items():
        w = tuple(map(int, word))
        surviving.remove(min(orbit(w)))
        ll = stars(w)
        assert ll and ll == test["prune"](w)
        for t in ll:
            check_rays(t)
        for faces, mate in cells:
            assert gluing(w, faces, mate) == test["gluing"](w, faces, mate)
        for h, root, r in cuts:
            patch(ll, int(h, 16), root, r)
        counts[len(set(w))].update(words=1, gluings=len(cells), patches=len(cuts))
    assert not surviving
    for k in sorted(counts):
        print(k, dict(counts[k]))


if __name__ == "__main__":
    main()
