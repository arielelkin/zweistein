"""Independent audit of rotating-fit, using full cyclic readings as states."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "certificates"
sys.path.insert(0, str(ROOT / "searches"))
source = runpy.run_path(str(ROOT / "searches" / "rotating-dual-check.py"))
indices = bytes.fromhex((CERT / "rotating-dual.txt").read_text().splitlines()[1].split()[1])
sectors = defaultdict(dict)
faces = []
for c, ix in zip(source["B"].cells, indices, strict=True):
    for f in source["patterns"](len(c))[ix]:
        triangle = tuple(c[i] for i in f)
        assert len(triangle) == 3 and source["area2"](triangle) > 0
        faces.append(triangle)
        for i, p in enumerate(triangle):
            q, r = triangle[(i+1)%3], triangle[i-1]
            assert q not in sectors[p]
            sectors[p][q] = r

around = {}
for p, turns in sectors.items():
    if set(turns) == set(turns.values()):
        n = [min(turns)]
        while turns[n[-1]] != n[0]:
            n.append(turns[n[-1]])
        assert len(n) == len(turns)
        around[p] = n
points = sorted(around)
degree = {p: len(around[p]) for p in points}
assert Counter(degree.values()) == {5: 197, 7: 175}
faces = [f for f in faces if all(p in degree for p in f)]
types = [tuple(map(degree.get, f)) for f in faces]
assert Counter(t.count(7) for t in types) == {0: 10, 1: 232, 2: 348, 3: 51}
edge = {(f[i-1], p): (j, i-1) for j, f in enumerate(faces) for i, p in enumerate(f)}
assert len(edge) == 3*len(faces)
near = [[edge.get((f[(i+1)%3], p)) for i, p in enumerate(f)] for f in faces]

# Check the actual exceptional sides and angle sums, including the boundary.
special = {}
for row in (CERT / "rotating-fit-matching.txt").read_text().splitlines():
    p, q = (points[int(i)] for i in row.split())
    assert degree[p] == 5 and degree[q] == 7
    assert p not in special and q not in special
    special[p], special[q] = q, p
assert len(special) == 318
for p in points:
    if p not in special:
        special[p] = next(q for q in around[p] if q not in degree)
    assert special[p] in around[p]
for f in faces:
    assert sum(120+30*(degree[p]-6)*(special[p] in f) for p in f) == 360


def shifts(t):
    return {t[i:]+t[:i] for i in range(len(t))}


def orbit(t):
    return shifts(t) | shifts(t[::-1])


rings = sorted({min(orbit(tuple(map(degree.get, v)))) for v in around.values()
                if all(q in degree for q in v)})
assert (7,)*5 in rings and any(len(r) == 7 for r in rings)
groups = [(len(r), sorted(orbit(r))) for r in rings]


def valid(x, y, z, rainbow):
    return len({x, y, z}) == 3 if rainbow else x+y+z == 0


@cache
def words(alphabet, d):
    return sorted({min(orbit(w)) for w in product(alphabet, repeat=d)
                   if any(sum(row) == 0 for row in combinations_with_replacement(set(w), 3))})


def inputs():
    # Bound on primitive coordinates follows from the 2-by-2 minors.
    for d in (2, 3):
        for r in combinations(range(-9, 10), d):
            if gcd(*r) != 1 or sum(sum(t) == 0 for t in combinations_with_replacement(r, 3)) < d-1:
                continue
            for a in words(r, 5):
                if not 2*sum(a) < min(r) < max(r) < -sum(a):
                    continue
                for b in words(r, 7):
                    if sum(a+b) == 0 and set(a+b) == set(r):
                        yield a, b, False
    r = (-1, 0, 1)
    for a in words(r, 5):
        if sorted(a) == [-1, -1, -1, 0, 1]:
            for b in words(r, 7):
                if sorted(b) == [-1, 0, 0, 0, 1, 1, 1]:
                    yield a, b, True


@cache
def readings(w, mask):
    # Alternate side, corner, side, corner, ... and reflect the entire string.
    t = sum(zip(mask, w), ())
    out = set()
    for seq in (t, t[::-1][1:]+t[-1:]):
        for i in range(0, len(t), 2):
            out.add(seq[i:]+seq[:i])
    return out


@cache
def masks(w):
    out = set()
    for m in product((0, 1), repeat=len(w)):
        if 0 < sum(m) < len(w) and (len(w) == 7 or sum(m) < 3):
            out.add(min(t[::2] for t in readings(w, m) if t[1::2] == w))
    return sorted(out)


def host_check(a, b, rainbow, left, right):
    # At each host side use the two ends of the adjacent reading, each
    # decorated by the label of the edge continuing away from the host.
    sides = defaultdict(set)
    for w, m in ((a, left), (b, right)):
        for t in readings(w, m):
            sides[len(w), t[0]].add(((t[-2], t[-1]), (t[2], t[1])))

    @cache
    def follow(d, color, y, end):
        return {v for u, v in sides[d, color] if u[0] == end[0]
                and valid(end[1], u[1], y, rainbow)}

    def cycle(r, w, m):
        for first, last in sides[r[0], m[0]]:
            ends = {last}
            for i in range(1, len(r)):
                ends = {v for x in ends for v in follow(r[i], m[i], w[i-1], x)}
                if not ends:
                    break
            if any(x[0] == first[0] and valid(x[1], first[1], w[-1], rainbow) for x in ends):
                return True
        return False

    for d, group in groups:
        w, mask = (a, left) if d == 5 else (b, right)
        if not any(cycle(r, w, mask) for r in group):
            return False
    return True


def triangle_check(a, b, rainbow, left, right):
    # Read each polygon starting with the side to the next fan, followed
    # by its corner at this face. Across an edge each polygon advances
    # or retreats one whole side and the roles swap.
    poses = {5: readings(a, left), 7: readings(b, right)}
    back = {t: t[-2:]+t[:-2] for d in poses for t in poses[d]}
    front = {t: t[2:]+t[:2] for t in back}

    @cache
    def table(degrees):
        return frozenset((x, y, z) for x, y, z in product(*(poses[d] for d in degrees))
                         if x[0] == y[2] and y[0] == z[2] and z[0] == x[2]
                         and valid(x[1], y[1], z[1], rainbow))

    @cache
    def across(rows, i):
        return {(front[r[(i+1)%3]], back[r[i]]) for r in rows}

    @cache
    def supported(rows, i, other, j):
        possible = across(other, j)
        return frozenset(t for t in rows if (t[i], t[(i+1)%3]) in possible)

    domains = list(map(table, types))
    todo = list(range(len(faces)))
    while todo:
        k = todo.pop()
        current = domains[k]
        for i, pair in enumerate(near[k]):
            if pair:
                h, j = pair
                current = supported(current, i, domains[h], j)
        if not current:
            return False
        if current != domains[k]:
            domains[k] = current
            todo.extend(pair[0] for pair in near[k] if pair)
    return True


total = Counter()
report = []
for a, b, rainbow in sorted(inputs()):
    total["inputs"] += 1
    args = a, b, rainbow
    if not host_check(*args, (0,)*5, (0,)*7):
        continue
    total["host"] += 1
    if not triangle_check(*args, (0,)*5, (0,)*7):
        continue
    total["angles"] += 1
    cases = list(product(masks(a), masks(b)))
    local = [c for c in cases if host_check(*args, *c)]
    final = [c for c in local if triangle_check(*args, *c)]
    total.update(masks=len(cases), rings=len(local), final=len(final))
    report.append(f"{a} {b} {rainbow} {len(cases)} {len(local)} {len(final)}")
    print(report[-1], flush=True)
    for pair in final:
        report.append(f"  surviving pair {pair}")
assert total == dict(inputs=413, host=162, angles=23, masks=34734, rings=1386, final=1), total
assert sorted(report) == sorted((CERT / "rotating-fit.txt").read_text().splitlines()[4:-1])
print(total)
