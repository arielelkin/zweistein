"""Find simultaneous gap registrations. Coordinates are in basis (1, exp(i pi/3))."""
from collections import Counter
from functools import cache
from itertools import combinations as choose, permutations, product
import sys
import z3


def plus(u, v):
    return u[0]+v[0], u[1]+v[1]


def minus(u, v):
    return u[0]-v[0], u[1]-v[1]


def cross(u, v):
    return u[0]*v[1]-u[1]*v[0]


def dist(u, v):
    x, y = minus(u, v)
    return z3.simplify(x*x+x*y+y*y, som=True)


def rotate(u, k):
    x, y = u
    for _ in range(k):
        x, y = -y, x+y
    return x, y


def signed_area(u):
    return z3.simplify(sum(cross(u[i-1], v) for i, v in enumerate(u)), som=True)


def same(p, q):
    n = len(p)
    pairs = list(choose(range(n), 2))
    a = {ij: dist(p[ij[0]], p[ij[1]]) for ij in pairs}
    b = {ij: dist(q[ij[0]], q[ij[1]]) for ij in pairs}
    def mapped(i, j, k, h):
        return tuple(sorted(((k+h*i) % n, (k+h*j) % n)))
    return z3.And(sum(a.values()) == sum(b.values()),
                  z3.Or([z3.And([a[i, j] == b[mapped(i, j, k, h)] for i, j in pairs])
                         for k, h in product(range(n), (1, -1))]))


def possible(conditions, show=False):
    s = z3.SolverFor('QF_NRA')
    s.add([z3.simplify(c, som=True) for c in conditions])
    r = s.check()
    assert r in (z3.sat, z3.unsat)
    if show and r == z3.sat:
        print(s.model(), flush=True)
    return r == z3.sat


def convex(p):
    # All lines strictly supporting.
    n = len(p)
    return [z3.simplify(cross(minus(p[i-1], v), minus(p[i-1], p[j])) > 0, som=True)
            for i, v in enumerate(p) for j in range(n) if j not in ((i-1) % n, i)]


def bar(u):
    return tuple(i if i % 2 == 0 else -i for i in u)


def mirror(u):
    return bar(u[1::-1]+u[:1:-1])


def normface(u):
    return min(u, mirror(u))


def rotations(u):
    for i in range(6):
        w = u[i:]+u[:i]
        yield w
        yield bar(w[::-1])


def supported(t, s, hs):
    def edges(u):
        return {v[i:i+2] for v in (u,mirror(u)) for i in (0,2,4)}
    if not any((d,a) in edges(s) for a,d in edges(t)):
        return False
    need = {(v[i],v[i-1]) for u in (t,s) for v in (u,mirror(u)) for i in (0,2,4)}
    have = {v[:2] for u in hs for v in rotations(u)}
    return need <= have


def stars(group):
    # Boundary traversal a,d,c,f,e,b. Rotate by steps of two.
    arcs = {(p[:2], p[-1:-3:-1]) for u in group for v in (u, mirror(u))
            for i in range(0, 6, 2) for p in (v[i:]+v[:i],)}
    if any((y, x) not in {a for a, _ in arcs} for (x, y), _ in arcs):
        return ()
    paths = [(a, b) for a, b in arcs]
    for _ in range(5):
        paths = [p+(b,) for p in paths for a, b in arcs if p[-1] == a]
    return sorted({min(rotations(tuple(a for a, _ in p[1:]))) for p in paths if p[0] == p[-1]})


def run(A, comp, test_triples):
    X, Y, Z, W, L = z3.Reals('X Y Z W L')
    X, Y, Z, W = X-Y, 2*Y, Z-W, 2*W
    half = z3.RealVal('1/2')
    if 2 in comp:
        L = half
    if 3 in comp:
        X = half-Y/2
    if 5 in comp:
        Z = half-W/2
    if comp == [1]:
        Z, W = 1-X, -Y
    if comp == [-1]:
        Z, W = 1-X-Y, Y
    M = 1-L if 4 in comp else z3.Real('M')
    labels = {2: (L, 0), 4: (M, 0), 3: (X, Y), -3: (X+Y, -Y), 5: (Z, W), -5: (Z+W, -W)}
    one, omega = (1, 0), (0, 1)
    def nonzero(p):
        return z3.Or(p[0] != 0, p[1] != 0)
    constraints = [nonzero(minus(labels[a], labels[b])) for a, b in choose(A, 2)]
    collapse = set()
    for a, b in product(A, repeat=2):
        u = dist(plus(labels[a], labels[b]), one)
        if z3.is_true(z3.simplify(u == 0)):
            collapse.add((a, b))
        else:
            constraints.append(nonzero(minus(plus(labels[a], labels[b]), one)))
    assert possible(constraints)
    maps = []
    for image in permutations(A):
        m = dict(zip(A, image))
        if tuple(map(m.get, bar(A))) != bar(image):
            continue
        if {(m[a],m[b]) for a,b in collapse} == collapse:
            maps.append(m)
    stats = Counter()
    print('start', A, comp, sorted(collapse), flush=True)
    words = sorted({normface(i+j+k) for i in collapse
                    for j, k in product(set(product(A, repeat=2))-collapse, repeat=2)})
    @cache
    def face(w):
        a, d, c, f, e, b = [labels[i] for i in w]
        pts = [a, plus(one, rotate(c, 2)), minus(omega, rotate(f, 2)),
               minus(omega, rotate(e, 1)), rotate(b, 1)]
        return pts, signed_area(pts), convex(pts)

    @cache
    def ok(w):
        u, a, g = face(w)
        return possible(constraints+g+[a < 1])

    # Lift the common quadratic monomials to free variables.
    @cache
    def linear(c):
        if z3.is_mul(c):
            vars_ = [u for u in c.children() if not z3.is_rational_value(u)]
            if len(vars_) >= 2:
                if len(vars_) != 2 or not all(z3.is_const(u) for u in vars_):
                    return z3.FreshReal('remainder')
                prod = z3.Real('m' + ''.join(sorted(map(str, vars_))))
                for u in c.children():
                    if z3.is_rational_value(u):
                        prod = prod*u
                return prod
        return c.decl()(*[linear(u) for u in c.children()]) if c.num_args() else c

    def relaxation(cs):
        m = z3.SolverFor('QF_LRA')
        m.add([linear(z3.simplify(c, som=True, flat=True, som_blowup=100000)) for c in cs])
        res = m.check()
        assert res in (z3.sat,z3.unsat)
        return res == z3.sat

    @cache
    def matching(t, s):
        u, a, g = face(t)
        v, b, j = face(s)
        return constraints+g+j+[a < 1, a == b, same(u, v)]

    @cache
    def hub(q):
        p = [rotate(labels[a], i) for i, a in enumerate(q)]
        turns = [cross(minus(p[i-1], v), minus(p[i-1], p[(i+1) % 6]))
                 for i, v in enumerate(p)]
        cc = [u >= 0 for u in turns]+[u+v > 0 for u, v in choose(turns, 2)]
        return p, signed_area(p), cc, z3.Or([u == 0 for u in turns])

    def joint(group, rules, hs):
        n = len(group)
        ca = face(group[0])[1]
        cand = {}
        for q in hs:
            u, a, cc, flat = hub(q)
            req = cc+[a+2*ca == 2]
            if possible(rules+req):
                cand[q] = req
        if not cand:
            return
        stats[n, 'one candidate'] += 1
        if n == 3:
            print('triple', group, sorted(cand), flush=True)
        for q, p in choose(cand, 2):
            u, _, _, f = hub(q)
            v, _, _, g = hub(p)
            if possible(rules+cand[q]+cand[p]+[z3.Or(z3.And(f, g), same(u, v))]):
                stats[n, 'mixed'] += 1
                print('possible', group, q, p, flush=True)

    def extended(hs, t, s):
        # Require two hubs before nonlinear tests on the enlarged alphabet.
        rules = matching(t,s)
        a = face(t)[1]
        cand = {}
        for q in hs:
            u, b, cc, flat = hub(q)
            req = cc+[b+2*a == 2]
            if relaxation(rules+req):
                cand[q] = req
        if len(cand) < 2 or not supported(t, s, cand):
            return
        stats['two possible hubs'] += 1
        for q, p in choose(cand, 2):
            u, _, _, f = hub(q)
            v, _, _, g = hub(p)
            full = rules+cand[q]+cand[p]+[z3.Or(z3.And(f, g), same(u, v))]
            if not relaxation(full):
                continue
            stats['lifted pair'] += 1
            if possible(full, show=True):
                stats[2, 'mixed'] += 1
                print('possible', t, s, q, p, flush=True)

    stats['words'] = len(words)
    graph = {t: set() for t in words}
    for t, s in choose(words, 2):
        if not test_triples and any(tuple(sorted(normface(tuple(map(m.get, u))) for u in (t, s))) < (t,s)
                                    for m in maps):
            continue
        hs = stars((t, s))
        if not test_triples and (len(hs) < 2 or not supported(t, s, hs)):
            continue
        stats['tested pairs'] += 1
        if stats['tested pairs'] % 250 == 0:
            print(stats, flush=True)
        if test_triples and (not ok(t) or not ok(s)):
            continue
        if test_triples:
            stats['both convex'] += 1
        if not test_triples and not relaxation(matching(t,s)):
            continue
        if not test_triples:
            stats['lifted'] += 1
            if 4 in A:
                extended(hs, t, s)
                continue
        if not possible(matching(t, s)):
            continue
        graph[t].add(s)
        stats['congruent'] += 1
        if len(hs) >= 2:
            joint((t, s), matching(t, s), hs)
    if test_triples:
        for t, nb in graph.items():
            for s in sorted(nb):
                for v in sorted(nb & graph[s]):
                    stats['clique'] += 1
                    assert not nb & graph[s] & graph[v]
                    print('clique', t, s, v, len(stars((t,s,v))), flush=True)
                    rules = matching(t, s)+matching(t, v)
                    if possible(rules, show=True):
                        stats['simultaneous'] += 1
                        joint((t, s, v), rules, stars((t, s, v)))
    print('done', comp, stats, flush=True)
    if test_triples:
        assert not stats[3, 'one candidate']
    assert not stats[2, 'mixed']


if __name__ == '__main__':
    if sys.argv[1] == 'three':
        for c in ([2], [3], [2, 3]):
            run((2, 3, -3), c, True)
    elif sys.argv[1] == 'extra':
        for c in ([2, 3], [3, 4], [4], [2], [3]):
            run((2, 4, 3, -3), c, False)
    elif sys.argv[1] == 'four':
        for c in ([3], [3, 5], [1]):
            run((3, -3, 5, -5), c, False)
    else:
        raise ValueError(sys.argv)
