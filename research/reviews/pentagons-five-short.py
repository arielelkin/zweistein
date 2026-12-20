"""Flag audit of the short-word five-length certificate. Run with assertions."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import gzip
import json
import runpy
import sys

import z3

here = Path(__file__).resolve().parent
prior = runpy.run_path(str(here / "pentagons-five-more.py"))
move, cycles, cell, ray = (prior[k] for k in ("move", "cycles", "cell", "ray"))
slots = range(10)
flags = range(20)


def domain():
    todo = set(prior["five"]())
    assert len(todo) == 42525
    words = set()
    while todo:
        w = min(todo)
        words.add(w)
        for a, b in product(cycles(0), cycles(5)):
            for p in (a+b, b+a):
                labels = {}
                todo.discard("".join(labels.setdefault(w[i], str(len(labels))) for i in p))
    rest = {w for w in words if prior["six"]["unresolved"](w)}
    distinct = {w for w in rest if min(len(set(w[:5])), len(set(w[5:]))) == 5}
    assert len(words) == 354 and distinct == {"0123402413"}
    rest -= distinct
    marked = {w for w in rest if prior["marks"](w)}
    assert len(rest) == 313 and len(marked) == 154
    rest -= marked
    more = {w for w in rest if min(len(set(w[:5])), len(set(w[5:]))) >= 4}
    assert len(more) == 19
    rest -= more
    selected = {w for w in rest if max(sum(w.count(j) == 1 for j in v)
                                       for v in (w[:5], w[5:])) >= 3}
    assert len(selected) == 12
    return rest - selected


# Flag 2i is the start of side i, 2i+1 its end.
def sector(i, d):
    a, b = 2*move(i, -1)+1, 2*i
    return (a, b) if d > 0 else (b, a)


def leave(x):
    return (move(x//2), -1) if x % 2 else (x//2, 1)


def enter(x):
    i, d = leave(x)
    return i, -d


def code(x, y):
    return min((leave(x), enter(y)), (leave(y), enter(x)))


def links(w, sizes):
    # Enumerate ordered closed walks on flags. Retain the minimum reading
    # under rerooting and changing direction.
    adj = {x: [leave(y) for y in flags if w[x//2] == w[y//2]] for x in flags}

    def extend(path, last):
        if len(path) in sizes and w[last//2] == w[sector(*path[0])[0]//2]:
            back = tuple((i, -d) for i, d in reversed(path))
            if all(path <= s[k:] + s[:k] for s in (path, back) for k in range(len(s))):
                yield path
        if len(path) < max(sizes):
            for i, d in adj[last]:
                v = i, -d
                if v >= path[0]:
                    yield from extend(path + (v,), sector(*v)[1])

    return sorted(t for x in flags for t in extend((leave(x),), x))


def counts(w, low):
    # Rebuild the sorted rows without reading Z3 syntax or producer code.
    rows, group = set(), defaultdict(list)
    def row(pos, neg=(), eq=True, strict=False):
        c = Counter(pos)
        c.subtract(neg)
        r = tuple(sorted((k, v) for k, v in c.items() if v))
        if r:
            rows.add((eq, strict, r))
        else:
            assert not strict

    hi = ["h%d" % i for i in slots]
    angles = defaultdict(list)
    events = defaultdict(list)
    matches = {ray(x, y): [] for x, y in combinations_with_replacement(flags, 2)
               if w[x//2] == w[y//2]}
    low_names = ["w%d" % j for j in range(len(low))]
    for v, t in zip(low_names, low):
        group[tuple(sorted(i for i, d in t))].append(v)
        ft = [sector(*s) for s in t]
        for k, (i, d) in enumerate(t):
            angles[i].append(v)
            a, b = ft[k-1][1], ft[(k+1) % len(ft)][0]
            matches[ray(a, ft[k][0])].append(v)
            x, y = (a, b) if d > 0 else (b, a)
            events[i, x, y].append(v)

    row(["q"], eq=False, strict=True)
    row(2*(["high"]+low_names), 3*["", "q"])
    row(hi, 5*["high"], eq=False)
    for i in slots:
        row(angles[i]+[hi[i]], ["" if i < 5 else "q"])

    ends = defaultdict(list)
    for j, r in enumerate(sorted(matches, key=lambda p: code(*p))):
        v = "b%d" % j
        matches[r].append(v)
        # Match the certificate's variable numbering, which lists outgoing
        # observations before incoming within a single traversal.
        (i, d), (k, e) = code(*r)
        a, b = sector(i, d)[1], sector(k, e)[0]
        assert ray(a, b) == r
        for x, y in ((a, b), (b, a)):
            ends[x].append(v)
            if x % 2 == 0:
                events[x//2, None, y].append(v)
            if y % 2:
                events[move(y//2), x, None].append(v)
    for f in flags:
        row(ends[f], [hi[leave(f)[0]]])
    different = defaultdict(list)
    for (x, y), vs in matches.items():
        row(vs, matches[ray(x^1, y^1)])
        if x//2 != y//2:
            different[x//2].extend(vs)
            different[y//2].extend(vs)

    count = 0
    for b in (0, 5):
        sides = range(b, b+5)
        for sel in combinations(sides, 3):
            row([v for i in sel for v in different[i]], eq=False, strict=True)
        cut = min(sides, key=lambda i: w.count(w[i]))
        labels = sorted((x for x in flags if w[x//2] == w[cut]), key=enter)
        starts, stops = defaultdict(list), defaultdict(list)
        for (i, x, y), vs in events.items():
            if i not in sides:
                continue
            parts = []
            for r in labels:
                if i == cut and y is not None and r != y:
                    continue
                if i == move(cut) and x is not None and x != r^1:
                    continue
                z = "co%d" % count
                count += 1
                parts.append(z)
                starts[r, i, None if x is None else x^1].append(z)
                stops[r, i if y is None else move(i), y].append(z)
            row(parts, vs)
        for key in starts.keys() | stops.keys():
            row(starts[key], stops[key])
    return sorted(rows), group


def combination(rows, group, cut):
    _, neg, pos, multipliers = cut
    absent = set(v for t in neg for v in group[tuple(t)])
    needed = set(v for t in pos for v in group[tuple(t)])
    assert all(group[tuple(t)] for t in neg+pos)
    c = defaultdict(int)
    strict = False
    for i, k in multipliers:
        assert type(i) is int and type(k) is int and 0 <= i < len(rows)
        eq, strict_row, row = rows[i]
        assert eq or k >= 0
        strict |= strict_row and k > 0
        for var, a in row:
            c[var] += a*k
    assert all(k <= 0 or v in absent for v, k in c.items())
    assert strict or c[""] < 0 or (needed and all(c[v] < 0 for v in needed))


def audit():
    # Compare flags and vertex components to producer representations.
    sys.path.insert(0, str(here.parent / "searches"))
    from pentagon_six_lengths import check, ring_set
    data = json.loads(gzip.decompress((here.parent / "certificates" /
                                     "pentagon-five-short.json.gz").read_bytes()))
    assert set(data) == domain() and len(data) == 128
    print(sys.version.split()[0], z3.get_version_string(), len(data), "words", flush=True)
    stats, maps = Counter(), Counter()
    for name, entry in sorted(data.items()):
        w = tuple(map(int, name))
        low = links(w, (3, 4))
        assert set(low) == ring_set(w, 3) | ring_set(w, 4)
        for f, m in entry["maps"]:
            maps[len(f)] += 1
            targets = {tuple(sorted(t)) for t in cell(w, f, m)}
            assert sorted(targets) == check(w, f, m)
        if "project" in entry:
            rows, group = counts(w, low)
            stats["project"] += 1
            K = 4
            for cut in entry["project"]:
                if cut[0] == "cl" and len(cut) == 4:
                    combination(rows, group, cut)
                    stats["combo"] += 1
                elif cut[0] == "sub":
                    assert cut[-1] is True and cut[2] in (5, 6)
                    K = max(K, cut[2])
                    stats["sub%d" % cut[2]] += 1
                else:
                    stats[cut[0]] += 1
            for k in range(5, K+1):
                assert set(links(w, (k,))) == ring_set(w, k)
        else:
            stats["extra" if entry.get("extra") else "base"] += 1
            stats["anchor"] += int(bool(entry.get("anchor")))
            stats.update("direct-"+t[0] for t in entry.get("cuts", []))
    print("Map sizes", sorted(maps.items()), "total", sum(maps.values()))
    print("Cases and cuts", sorted(stats.items()))


if __name__ == "__main__":
    assert __debug__
    audit()
