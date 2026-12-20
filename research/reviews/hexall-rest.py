"""Audit the combinatorial evidence for three pooled lengths, at most two on one face."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import json

import hexall as audit  # research/reviews/hexall.py
from hexall import stars, check_rays, gluing, versions, step


def renaming(w):
    names = {x: j for j, x in enumerate(dict.fromkeys(w))}
    return tuple(names[x] for x in w)


def orbit(w):
    def variants(u):
        return {tuple(u[(i + h * j) % 6] for j in range(6))
                for i, h in audit.D}
    return {renaming(a + b) for u in variants(w[:6]) for v in variants(w[6:])
            for a, b in ((u, v), (v, u))}


def coverage():
    pool = {w for w in product(range(3), repeat=12)
            if set(w) == {0, 1, 2} and min(len(set(w[:6])), len(set(w[6:]))) <= 2
            and w == renaming(w)}
    print(len(pool), 'partitions', flush=True)
    good = set()
    count = 0
    while pool:
        w = pool.pop()
        group = orbit(w)
        pool.difference_update(group)
        count += 1
        if stars(w):
            good.add(min(group))
    print(count, 'orbits,', len(good), 'surviving', flush=True)
    return good


@cache
def disk(radius, exterior):
    assert 1 <= radius <= 4
    pts = [(0, 0)] + [(x, y) for x, y in product(range(-radius, radius+1), repeat=2)
                      if abs(x + y) <= radius and (x or y)]
    assert len(pts) == 1 + 3*radius*(radius+1)
    incident = [[] for _ in pts]
    pos = {p: j for j, p in enumerate(pts)}
    count = Counter()
    for x, y in product(range(-radius-1, radius+2), repeat=2):
        for d in (1, -1):
            t = ((x, y), (x, y+d), (x+d, y))
            row = [(col, pos[p]) for col, p in enumerate(t) if p in pos]
            if len(row) == 3 or exterior and len(row) == 2:
                count[len(row)] += 1
                for _, point in row:
                    incident[point].append((d, row))
    assert count[3] == 6*radius*radius and count[2] == 6*radius*exterior
    return incident


def bit_list(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1
        mask &= mask - 1


def labels(link, d):
    # At (0,0), (0,d), (d,0), in that order around the shared vertex.
    start = 0 if d > 0 else 3
    return tuple(2 * step(i, -h * k) + (h == -1)
                 for (i, h), k in zip(link, (start, start+4, start+2), strict=True))


def tables(links):
    # A row number denotes the same directed link in both triangle orientations.
    row_masks = {d: [[0]*24 for _ in range(3)] for d in (1, -1)}
    by_link = []
    row = 1
    for link in links:
        mask = 0
        for seq in set(versions(link)):
            for d in row_masks:
                for col, value in enumerate(labels(seq, d)):
                    row_masks[d][col][value] |= row
            mask |= row
            row <<= 1
        by_link.append(mask)
    return by_link, row_masks


def failed(incident, rows, allowed, root):
    full = (1 << 24) - 1
    domains = [full]*len(incident)
    if type(root) is int:
        assert root in (0, 6)
        domains[0] = 1 << (2*root)
    else:
        center = next(tri for d, tri in incident[0] if d == 1 and tri[0] == (0, 0))
        for (_, index), value in zip(center, labels(root, 1), strict=True):
            domains[index] = 1 << value

    @cache
    def support(d, col, mask):
        result = 0
        for v in bit_list(mask):
            result |= rows[d][col][v]
        return result

    @cache
    def project(d, col, mask):
        return sum(1 << v for v, bits in enumerate(rows[d][col]) if bits & mask)

    def dead(dom, changed):
        while changed:
            for d, tri in incident[changed.pop()]:
                mask = allowed
                for col, index in tri:
                    mask &= support(d, col, dom[index])
                if not mask:
                    return True
                for col, index in tri:
                    narrowed = project(d, col, mask)
                    if narrowed != dom[index]:
                        dom[index] = narrowed
                        changed.add(index)
        choices = [(bits.bit_count(), j) for j, bits in enumerate(dom) if bits.bit_count() > 1]
        if not choices:
            return False
        _, j = min(choices)
        for value in bit_list(dom[j]):
            copy = dom.copy()
            copy[j] = 1 << value
            if not dead(copy, {j}):
                return False
        return True
    result = dead(domains, set(range(len(domains))))
    support.cache_clear()
    project.cache_clear()
    return result


def native(t):
    return tuple(sorted(i for i, _ in t))


def check_word(w, kind, cells, cuts, counts):
    links = stars(w)
    assert links and links == audit.test["prune"](w)
    for t in links:
        check_rays(t)
    for faces, mate in cells:
        assert gluing(w, faces, mate) == audit.test["gluing"](w, faces, mate)
    counts[kind].update(words=1, gluings=len(cells), disks=len(cuts))
    if not cuts:
        return
    unsigned = sorted(set(map(native, links)))
    if kind == 'pe' and len(set(w[6:])) == 1:
        links = [t for t in links if len(set(native(t))) != 3 or min(native(t)) < 6]
    by_link, rows = tables(links)
    for cut in cuts:
        if kind == "F":
            h, root, r = cut
            mask = int(h, 16)
            assert 0 < mask < 1 << len(links)
            allowed = sum(by_link[j] for j in bit_list(mask))
            if root >= 12:
                assert mask & (1 << (root-12))
                root = links[root-12]
        else:
            root, r, h = cut
            absent = {unsigned[j] for j in bit_list(int(h, 16))}
            allowed = sum(mask for t, mask in zip(links, by_link) if native(t) not in absent)
        assert failed(disk(r, kind != "F"), rows, allowed, root), (w, cut)


def special():
    # Keep four separate lengths to detect unlicensed pairs in the ps escape.
    w = (0, 1, 2, 1, 3, 2)
    mate = [6,14,18,16,10,21,0,20,12,22,4,15,8,19,1,11,3,23,2,13,7,5,9,17]
    assert gluing(w, [1,1,-1,-1], mate) == [(0,1,3), (2,4,5)]


if __name__ == "__main__":
    special()
    data = json.loads((audit.base / 'certificates/hexall-rest.json').read_text())
    pool = coverage()
    counts = defaultdict(Counter)
    for j, (word, args) in enumerate(data.items(), 1):
        w = tuple(map(int, word))
        pool.remove(min(orbit(w)))
        check_word(w, *args, counts)
        if j % 25 == 0 or len(args[-1]) >= 300:
            print(j, word, flush=True)
    assert not pool
    for mode, detail in sorted(counts.items()):
        print(mode, dict(detail))
    print('Totals', sum(counts.values(), Counter()))
