"""Exact second check by enumerating intersections of angle hyperplanes.
See regular-needle.md here for the argument. Requires pplpy from arisearch.
"""
from itertools import combinations, permutations, product
from collections import Counter
import ppl as p

a = list(map(p.Variable, range(5)))
order = [0, 3, 2, 1, 4]
inside = p.Poly_Con_Relation.is_included()
outside = p.Poly_Con_Relation.is_disjoint()
stats = Counter()

def base(sharp, mask):
    q = p.NNC_Polyhedron(5, "universe")
    add = q.add_constraint
    add(sum(a) == 540)
    rank = dict(zip(order, [sum(mask[:i]) for i in range(5)]))
    for j in range(4):
        x, y = a[order[j]], a[order[j+1]]
        add(x < y if mask[j] else x == y)
    for i, x in enumerate(a):
        if sharp and i == 0:
            add(x > 28)
            add(x < 60)
            add(a[2]+a[3] < 180)
        else:
            add(x > (120 if sharp and i in (1, 4) else 60))
            add(a[(i+2)%5]+a[(i+3)%5] > 180)
        add(x < 180)
        for h in (-1, 1):
            add(x+2*a[(i+h)%5] > 180)
        j, k, l = (i+2)%5, (i+3)%5, (i+4)%5
        if (rank[i] > rank[j]) != (rank[k] > rank[l]): return
        if (rank[i] < rank[j]) != (rank[k] < rank[l]): return
        if rank[i] != rank[j]:
            d = a[i] - a[j] if rank[i] > rank[j] else a[j] - a[i]
            f = a[k] - a[l] if rank[k] > rank[l] else a[l] - a[k]
            add(d > f if sharp and i == 4 else d < f)
    return q

def exclusions(equal):
    for x, y in combinations(a, 2):
        yield (x+y == 180,)
    for h in (-1, 1):
        for i in range(5):
            A, B, C, D, E = [a[(i+h*j)%5] for j in range(5)]
            yield E == 144, B+C == 252
            yield B == 144, A+D == 144, C+E == 252
            for t in (48, 78):
                yield D == 84, A+B == 204, A == t
    if equal:
        yield a[0] == 36, a[1]+a[2] == 252, a[3]+a[4] == 252

def signatures(sharp, target):
    lower = [28, 120, 60, 60, 120, 108] if sharp else [60]*5+[108]
    def fill(counts, room):
        if len(counts) < 6:
            b = lower[len(counts)]
            for n in range(1+room//b):
                yield from fill(counts+(n,), room-b*n)
        elif sum(counts) >= 1+target//180:
            yield counts
    for m in fill((), target-1):
        c = sum(m[i]*a[i] for i in range(5)) == target-108*m[5]
        yield c, m, target

def endpoints(rows):
    # Candidate contacts are unordered pairs. Test all assignments
    # of the other sectors to the two neighbors at the first corner.
    while True:
        tuples = [tuple(i for i, n in enumerate(m) for _ in range(n)) for m,t in rows]
        pairs = set(pair for seq in tuples for pair in permutations(seq, 2))
        def step(i, h):
            return 5 if i == 5 else (i+h)%5
        def good(i, j, h):
            return any((step(i,h),step(j,k)) in pairs for k in (-1, 1))
        def passes(seq, r):
            rest = seq[:r]+seq[r+1:]
            return any(good(seq[r], j, 1) and good(seq[r], k, -1)
                       for j,k in permutations(rest, 2))
        keep = [r for seq,r in zip(tuples, rows)
                if all(passes(seq, j) for j in range(len(seq)))]
        if len(keep) == len(rows): return rows
        rows = keep

def test(rows, equal):
    if any(not any(m[i] for m,t in rows) for i in range(6)): return
    stats["all labels"] += 1
    if equal: rows = endpoints(rows)
    if any(not any(m[i] for m,t in rows) for i in range(6)): return
    stats["frequency LP"] += 1
    poly = p.NNC_Polyhedron(len(rows), "universe")
    totals = [p.Linear_Expression(0) for _ in range(6)]
    charge = p.Linear_Expression(0)
    for j,(m,t) in enumerate(rows):
        w = p.Variable(j)
        poly.add_constraint(w >= 0)
        for i in range(6): totals[i] += m[i]*w
        if t == 180: charge += (1 if m[5] else 2)*w
        if t == 360 and m[5]: charge -= 2*w
    for x in totals[:5]: poly.add_constraint(x == 1)
    poly.add_constraint(totals[5] > 0)
    if not equal: poly.add_constraint(charge >= 0)
    assert poly.is_empty(), (rows, poly.minimized_generators())

def visit(q, forced, choices, forbidden, equal):
    if q is None or q.is_empty() or q.affine_dimension() == 0: return
    stats["regions"] += 1
    def included(c):
        return q.relation_with(c).implies(inside)
    if any(all(included(c) for c in group) for group in forbidden): return
    current = forced.copy()
    choices2 = []
    for c,m,t in choices:
        relation = q.relation_with(c)
        if relation.implies(inside):
            current.append((m,t))
        elif not relation.implies(outside):
            choices2.append((c,m,t))
    test(current, equal)
    if q.affine_dimension() == 1: return
    # Branch on the first optional row of the sought positive support.
    # Earlier rows have weight zero in that branch even if later implied.
    for j,(c,m,t) in enumerate(choices2):
        sub = p.NNC_Polyhedron(q)
        sub.add_constraint(c)
        visit(sub, current+[(m,t)], choices2[j+1:], forbidden, equal)

for sharp, equal in product((False, True), repeat=2):
    stats.clear()
    rows = list(signatures(sharp,360))
    assert len(rows) == (343 if sharp else 372)
    if not equal:
        half = list(signatures(sharp,180))
        assert len(half) == (30 if sharp else 20)
        rows += half
    for mask in product((0,1), repeat=4):
        visit(base(sharp,mask), [], rows, list(exclusions(equal)), equal)
    print("sharp", sharp, "equal", equal, dict(stats))
