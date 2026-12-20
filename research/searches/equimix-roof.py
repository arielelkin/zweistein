"""Two pentagons, whole matched bases, roofs and X sides.

Use only linear equation incidences and matched length classes.
See research/lemmas/equimix-roof.md for the argument.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import gcd


# Integer row reduction of affine equations, constant last.
def add(*rows):
    return tuple(map(sum, zip(*rows)))


def neg(row):
    return tuple(-x for x in row)


def primitive(row):
    g = gcd(*row)
    if not g:
        return row
    if next(x for x in row if x) < 0:
        g = -g
    return tuple(x // g for x in row)


def eliminate(y, x, p):
    if not y[p]:
        return y
    return primitive(tuple(a*x[p] - b*y[p] for a, b in zip(y, x)))


def reduce_row(matrix, y):
    for p, x in matrix:
        y = eliminate(y, x, p)
    return y


def insert(matrix, row):
    y = primitive(reduce_row(matrix, row))
    if not any(y):
        return matrix
    p = next(i for i, t in enumerate(y) if t)
    rows = [(q, eliminate(x, y, p)) for q, x in matrix]
    return tuple(sorted(rows + [(p, y)]))


def consistent(matrix):
    # Positive pivot in each row. b is column 3.
    m = dict(matrix)
    return 4 not in m and (3 not in m or m[3][4] < 0)


def trim(edges):
    # Every edge on a bi-infinite walk survives.
    while True:
        vertices = {x for x, y in edges} & {y for x, y in edges}
        keep = tuple((x, y) for x, y in edges if x in vertices and y in vertices)
        if len(keep) == len(edges):
            return keep
        edges = keep


def graphs(name, equations):
    spaces = {()}
    for row in sorted(set(map(primitive, equations.values()))):
        for matrix in tuple(spaces):
            new = insert(matrix, row)
            if consistent(new):
                spaces.add(new)
    result = {}
    for matrix in spaces:
        arcs = trim([a for a, row in equations.items() if not any(reduce_row(matrix, row))])
        if arcs:
            bound = dict(matrix)[3]  # Every cycle determines b.
            b = (-bound[4], bound[3])
            previous = result.setdefault(arcs, b)
            assert previous == b
    print(name, "spaces", len(spaces), "graphs", len(result))
    return result


def signatures():
    zero, u, v, w, b, one = [
        tuple(int(i == j) for j in range(5)) for i in range(-1, 5)
    ]
    c = (zero, u, v, w)
    a = (u, neg(add(one, u)), v, add(b, neg(v)))
    delta = (one, one, neg(b), neg(b))
    roof = {
        ((x, y), (y, z)): add(c[x^1], c[z], delta[y], neg(c[y]), neg(c[y^1]))
        for x, y, z in product(range(4), repeat=3)
    }
    base = {
        ((x, y), (z, t)): add(a[x^1], a[y^1], a[z], a[t])
        for x, y, z, t in product(range(4), repeat=4)
    }
    return graphs("roof", roof), graphs("base", base)


def partitions():
    return [t for t in product(range(4), repeat=4)
            if all(a <= max(t[:i], default=-1) + 1 for i, a in enumerate(t))]


def supported(roof, base):
    # Every horizontal pair must occur on both kinds of seam.
    while roof and base:
        pairs = ({(x, z) for (x, y), (_, z) in roof}
                 & {(x, z) for (x, y), (z, t) in base})
        r = trim([(i, j) for i, j in roof if (i[0], j[1]) in pairs])
        a = trim([(i, j) for i, j in base
                  if (i[0], j[0]) in pairs and (i[1], j[1]) in pairs])
        if (r, a) == (roof, base):
            return r, a
        roof, base = r, a
    return None


def apply_lengths(roofs, bases):
    print("equal ratios", sum(b == c for b in roofs.values() for c in bases.values()))
    parts = partitions()
    assert len(parts) == 15
    raw = set()
    for X in parts:
        for roof, b in roofs.items():
            variants = set()
            for Y in parts:
                r = trim([(i, j) for i, j in roof
                          if X[i[0]^1] == X[j[1]] and Y[i[0]^1] == Y[i[1]]])
                if r:
                    variants.add(r)
            for base, c in bases.items():
                if b != c:
                    continue
                for same in (False, True):
                    a = trim([(i, j) for i, j in base if X[i[0]^1] == X[j[0]]
                              and X[i[1]^1] == X[j[1]] and (same or i[0]//2 == i[1]//2)])
                    if a:
                        raw.update((r, a) for r in variants)
    print("distinct nonempty graph pairs", len(raw))
    result = {pair for r, a in raw if (pair := supported(r, a))}
    print("supported pairs", len(result))
    return result


@cache
def fold(roof):
    # A two-step walk advances one tile in each row.
    return tuple((a, d) for a, b in roof for c, d in roof if b == c)


def canonical(u):
    return min(u[i:] + u[:i] for i in range(len(u)))


@cache
def walks(edges, n, cyclic):
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b)
    result = set()

    def extend(a, x, y):
        if len(x) == n:
            if not cyclic:
                result.add((x, y))
            elif (x[0], y[0]) in adj[a]:
                result.add((canonical(x), canonical(y)))
            return
        for b in adj[a]:
            extend(b, x + (b[0],), y + (b[1],))

    for a in list(adj):
        extend(a, (a[0],), (a[1],))
    return result


def period_height(r, a, n):
    roof = walks(fold(r), n, True)
    base = walks(a, n, True)
    edges = ([((0, x), (1, y)) for x, y in roof]
             + [((1, x), (0, y)) for x, y in base])
    edges = trim(edges)
    if not edges:
        return None
    # Shortest closed vertical walk. Horizontal shifts at joins are free.
    adj = defaultdict(set)
    for i, j in edges:
        adj[i].add(j)
    paths = adj
    for height in range(1, len(adj) + 1):
        if any(i in paths[i] for i in paths):
            return height
        paths = {i: {k for j in paths[i] for k in adj[j]} for i in paths}
    raise AssertionError("trimmed nonempty graph has no cycle")


def filter_factors(words, common):
    heads = {(x[:-1], y[:-1]) for x, y in words}
    tails = {(x[1:], y[1:]) for x, y in words}
    return {(x, y) for x, y in words if x in common and y in common
            and (x[:-1], y[:-1]) in tails and (x[1:], y[1:]) in heads}


def possible(r, a, n):
    roof = walks(fold(r), n, False)
    base = walks(a, n, False)
    while roof and base:
        common = ({x for x, y in roof} & {y for x, y in roof}
                  & {x for x, y in base} & {y for x, y in base})
        p = filter_factors(roof, common)
        q = filter_factors(base, common)
        if (roof, base) == (p, q):
            return True
        roof, base = p, q
    return False


def main():
    pending = apply_lengths(*signatures())
    for n in range(2, 7):
        heights = Counter()
        new = set()
        for r, a in pending:
            height = period_height(r, a, n)
            if height:
                heights[height] += 1
            elif possible(r, a, n):
                new.add((r, a))
        print("width", n, "heights", sorted(heights.items()),
              "excluded", len(pending)-len(new)-sum(heights.values()), "left", len(new))
        pending = new
    assert not pending


if __name__ == "__main__":
    main()
