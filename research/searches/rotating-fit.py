"""Direct finite three-angle tests for the straight rotating-dual witness."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
import runpy

root = Path(__file__).parent
src = runpy.run_path(str(root / 'rotating-dual-check.py'))
B, patterns, corners, rotations = map(src.get, ['B', 'patterns', 'corners', 'rotations'])
codes = bytes.fromhex((root.parent / 'certificates' / 'rotating-dual.txt').read_text().split()[3])
tri = [patterns(len(c))[w] for c, w in zip(B.cells, codes)]
fans = {p: tuple((i, t) for i, j in arcs for t in corners(tri[i])[j])
        for p, arcs in B.fans.items()}
faces = [(i, f) for i, row in enumerate(tri) for f in row
         if all(B.cells[i][j] in fans for j in f)]
V = [tuple(B.cells[i][j] for j in f) for i, f in faces]
adj = {p: [B.cells[i][t[(t.index(B.cells[i].index(p))+1)%3]] for i, t in fan]
       for p, fan in fans.items()}
degrees = [tuple(len(fans[p]) for p in vs) for vs in V]
mates = {(p, vs[(j+1)%3]): (i, j) for i, vs in enumerate(V) for j, p in enumerate(vs)}
assert len(mates) == 3*len(faces)
near = [[mates.get((vs[(j+1)%3], p)) for j, p in enumerate(vs)] for vs in V]
groups = {d: sorted({min(rotations(tuple(len(fans[q]) for q in adj[p])))
                     for p in fans if len(fans[p]) == d and all(q in fans for q in adj[p])})
          for d in (5, 7)}
assert Counter(len(f) for f in fans.values()) == {5: 197, 7: 175}
assert Counter(w.count(7) for w in degrees) == {0: 10, 1: 232, 2: 348, 3: 51}
assert (7,)*5 in groups[5] and groups[7]
groups = {d: [tuple(sorted(set(rotations(w)))) for w in rows] for d, rows in groups.items()}


def modes(d, r):
    return [w for w in product(r, repeat=d) if min(rotations(w)) == w]


def ratios():
    rows = [tuple(w.count(i) for i in range(3)) for w in combinations_with_replacement(range(3), 3)]
    for a, b in combinations(rows, 2):
        r = tuple(a[i-2]*b[i-1] - b[i-2]*a[i-1] for i in range(3))
        if len(set(r)) == 3:
            for sign in (-1, 1):
                yield tuple(sorted(sign*x//gcd(*r) for x in r))


def inputs():
    # Integer deviations. Interior angles are 120 + 60*x/k degrees.
    for r in sorted(set(ratios()) | {(-2, 1), (-1, 2)}):
        for a in modes(5, r):
            k = -sum(a)
            if k <= 0 or max(r) >= k or min(r) <= -2*k:
                continue
            for b in modes(7, r):
                if sum(b) == k and set(r) == set(a+b) and all(
                    any(sum(e) == 0 for e in product(set(w), repeat=3)) for w in (a, b)
                ):
                    yield a, b, False
    # If only the all-distinct triples occur, label the right angle -1.
    # Of the two labels occurring once on A, keep both possible orders.
    for a in modes(5, (-1, 0, 1)):
        if a.count(-1) != 3 or len(set(a)) != 3:
            continue
        for b in modes(7, (-1, 0, 1)):
            if all((a+b).count(i) == 4 for i in (-1, 0, 1)):
                yield a, b, True


def rings(a, b, L, R, distinct):
    sizes = {5: a, 7: b}
    colors = {5: L, 7: R}
    alphabet = set(a+b)

    @cache
    def transition(d, x, y):
        # Neighbor of degree d, shared color x, far host angle y.
        out = defaultdict(set)
        w, r = sizes[d], colors[d]
        for j, t in enumerate(r):
            if t != x:
                continue
            lo, hi = (w[j-1], r[j-1]), (w[j], r[(j+1)%d])
            for start, (v, z) in [(lo, hi), (hi, lo)]:
                if distinct and v == y:
                    continue
                u = -y-v
                if u in alphabet:
                    out[start].add((u, z))
        return out

    for d in (5, 7):
        tables = [{k: transition(k, x, y) for k in (5, 7)}
                  for x, y in zip(colors[d], sizes[d])]

        def good(w):
            src = [t[k] for k, t in zip(w, tables)]
            first = min(range(d), key=lambda j: len(src[j]))
            chain = src[first:] + src[:first]
            for state in chain[0]:
                act = {state}
                for t in chain:
                    act = {z for x in act for z in t.get(x, ())}
                    if not act:
                        break
                if state in act:
                    return True
            return False

        if any(not any(map(good, words)) for words in groups[d]):
            return False
    return True


def masks(w):
    # Side j is between corners j-1 and j, complement the short word if needed.
    n = len(w)
    for u in product(range(2), repeat=n):
        if sum(u) in (0, n) or (n == 5 and sum(u) > 2):
            continue
        if all(u <= tuple(u[(j+s*i+(s<0))%n] for i in range(n))
               for s in [-1, 1] for j in range(n)
               if all(w[i] == w[(j+s*i)%n] for i in range(n))):
            yield u


def propagate(a, b, L, R, distinct):
    sizes = {5: a, 7: b}
    colors = {5: L, 7: R}

    @cache
    def options(d):
        w, r = sizes[d], colors[d]
        # At corner i, give the two side labels in fan order.
        return [(i, s, w[i], r[(i+u)%d], r[(i+1-u)%d])
                for i in range(d) for s, u in ((1, 0), (-1, 1))]

    @cache
    def states(deg):
        triples = []
        for x, y, z in product(*(options(d) for d in deg)):
            if x[3] != y[4] or y[3] != z[4] or z[3] != x[4]:
                continue
            if x[2]+y[2]+z[2] != 0 or (distinct and x[2] == y[2] == 0):
                continue
            codes = []
            for d, (i, s, *_) in zip(deg, (x, y, z)):
                codes.append(tuple((k%d)*2 + (s>0) for k in (i-s, i, i+s)))
            # The next face sees the reversed pair after one fan step each.
            triples.append(tuple((codes[j][1]*16+codes[(j+1)%3][1],
                                  codes[(j+1)%3][2]*16+codes[j][0]) for j in range(3)))
        return triples, [frozenset(t[j][0] for t in triples) for j in range(3)]

    dom, proj = [], []
    for deg in degrees:
        rows, sets = states(deg)
        if not rows:
            return False
        dom.append(rows)
        proj.append(sets.copy())
    queue = set(range(len(faces)))
    while queue:
        i = queue.pop()
        rows = dom[i]
        for j, pair in enumerate(near[i]):
            if pair is None:
                continue
            k, l = pair
            allowed = proj[k][l]
            rows = [t for t in rows if t[j][1] in allowed]
            if not rows:
                return False
        if len(rows) < len(dom[i]):
            dom[i] = rows
            for j, pair in enumerate(near[i]):
                if pair is None:
                    continue
                k, l = pair
                available = frozenset(t[j][0] for t in rows)
                if available != proj[i][j]:
                    proj[i][j] = available
                    queue.add(k)
    return True


def check_assignment():
    # An unlike matching covering the interior suffices to fit the
    # two consecutive special corners and their shared side label.
    data = root.parent / 'certificates' / 'rotating-fit-matching.txt'
    points = sorted(fans)
    covered = set()
    for line in data.read_text().splitlines():
        p, q = (points[int(i)] for i in line.split())
        assert len(fans[p]) == 5 and len(fans[q]) == 7
        assert p not in covered and q not in covered
        assert q in adj[p] and p in adj[q]
        covered.update((p, q))
    # Unmatched positions must have a free boundary side with no
    # complete triple at either end.
    assert all(p in covered or any(q not in fans for q in adj[p]) for p in points)
    print("matched complete pairs", len(covered)//2, "boundary singles", len(points)-len(covered))


def sweep():
    totals = Counter()
    print('angles on P, angles on H, all-distinct rule, masks, ring passes, propagation passes')
    for a, b, distinct in inputs():
        totals['inputs'] += 1
        if not rings(a, b, (0,)*5, (0,)*7, distinct):
            continue
        totals['ring'] += 1
        if not propagate(a, b, (0,)*5, (0,)*7, distinct):
            continue
        totals['local'] += 1
        tests = list(product(masks(a), masks(b)))
        check = [(L, R) for L, R in tests if rings(a, b, L, R, distinct)]
        live = [(L, R) for L, R in check if propagate(a, b, L, R, distinct)]
        print(a, b, distinct, len(tests), len(check), len(live), flush=True)
        for mask in live:
            print("  surviving pair", mask)
        totals.update(masks=len(tests), mask_rings=len(check), final=len(live))
    print(totals)


if __name__ == '__main__':
    check_assignment()
    sweep()
