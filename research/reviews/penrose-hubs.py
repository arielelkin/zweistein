"""Reconstruct the five rounds, then test direct signed profiles in Z3."""
from collections import Counter, defaultdict

import z3 as z


def source():
    from sage.all import CyclotomicField

    w = CyclotomicField(10).gen()
    g = w + 1 / w
    triangles = []
    for i in range(10):
        ends = (g**5 * w**i, g**5 * w**(i+1))
        triangles.append((0, 0, *(ends if i % 2 else ends[::-1])))
    for _ in range(5):
        new = []
        for color, a, b, c in triangles:
            if color:
                q = b + (a-b)/g
                r = b + (c-b)/g
                new.extend([(1, r, c, a), (1, q, r, b), (0, r, q, a)])
            else:
                p = a + (b-a)/g
                new.extend([(0, c, p, b), (1, p, c, a)])
        triangles = new
    apices = defaultdict(list)
    for color, a, b, c in triangles:
        apices[color, b, c].append(a)
    edges = {}
    corners = defaultdict(list)
    angle = [4, 1, 4, 1, 2, 3, 2, 3]
    for (color, b, c), tips in apices.items():
        if len(tips) == 1:
            continue
        a, d = tips
        if (d-b)/(a-b) != w**angle[4*color]:
            d, a = a, d
        v = (b, a, c, d)
        for i, x in enumerate(v):
            y = v[(i+1)%4]
            key = i + 4*color
            assert (v[i-1]-x)/(y-x) == w**angle[key]
            assert (y-x)**10 == 1 and (x, y) not in edges
            edges[x, y] = key
            corners[x].append(key)
    assert len(edges) == 4*430
    seams = Counter((i, edges[y, x]) for (x, y), i in edges.items()
                    if (y, x) in edges and i <= edges[y, x])
    assert sum(seams.values()) == 815 and all(i != j for i, j in seams)
    stars = Counter(tuple(sorted(cs)) for cs in corners.values()
                    if sum(angle[i] for i in cs) == 10)
    assert all(sum(angle[i] for i in cs) <= 10 for cs in corners.values())
    print(seams, stars, sep='\n', flush=True)


def reverse(profile):
    a, b, c, u, v = profile
    return (c, b, a, -v, -u)


def exclude(s, a, e):
    """Apply the Rao equations in both senses, angles in degrees."""
    s.add(sum(a) == 540)
    for i in range(5):
        s.add(a[i] > 0, a[i] < 180)
        for d in (1, -1):
            A, B, C, D, E = [a[(i + j*d) % 5] for j in range(5)]
            u, v, w, x, y = [e[(i + j*d + min(0, d)) % 5] for j in range(5)]
            s.add(A+B+C != 360)
            s.add(z.Or(A+B+D != 360, w != y))
            s.add(z.Or(A+B+D != 360, x != y, v != w, z.And(E != 90, E != 120)))
            s.add(z.Implies(z.And(u == y, v == x), (B == E) == (C == D)))


def test(repeat):
    s = z.SolverFor('QF_LRA')
    # Positions are H,R,C,B,T. Side j runs from j to j+1.
    a = [z.RealVector(f'a{i}', 5) for i in range(8)]
    e = [z.RealVector(f'e{i}', 5) for i in range(8)]
    qa = z.RealVector('qa', 5)
    qe = z.RealVector('qe', 5)
    exclude(s, a[0], e[0])
    exclude(s, qa, qe)
    choices = [(a[0], e[0]), (qa, qe)]
    seen = []
    for i in (3, 4, 7, 1, 5, 2, 6):
        second = z.Bool(f'second{i}')
        modes = []
        for k, (A, E) in enumerate(choices):
            for j in range(5):
                for d in (1, -1):
                    nodes = [(j + d*r) % 5 for r in range(5)]
                    edges = [u if d == 1 else v for u, v in zip(nodes, nodes[1:]+nodes[:1])]
                    match = [a[i][r] == A[nodes[r]] for r in range(5)]
                    match += [e[i][r] == E[edges[r]] for r in range(5)]
                    if k and (j, d) != (0, 1):
                        match.append(z.Or(seen))
                    modes.append(z.And(second == bool(k), *match))
        s.add(z.Or(modes))
        seen.append(second)
    X = tuple(z.RealVector('X', 5))
    Y = tuple(z.RealVector('Y', 5))
    thin = (X, Y, reverse(Y), reverse(X))
    thick = (reverse(X), Y, reverse(Y), X)
    for b in (0, 4):
        s.add(sum(a[b+i][0] for i in range(4)) == 360)
        for i, path in enumerate(thin if repeat or b == 0 else thick):
            j, k = b+i, b+(i+1)%4
            s.add(e[j][4] == e[k][0])
            actual = e[j][2], e[j][3], e[k][1], 180-a[j][3], 180-a[j][4]-a[k][1]
            s.add(*[u == v for u, v in zip(actual, path)])
    c = [row[2] for row in a]
    if repeat:
        s.add(c[0] < c[4], c[1] > c[5], c[2] < c[6], c[3] > c[7])
        for path in (Y, reverse(Y)):
            s.add(z.Or([u != v for u, v in zip(X, path)]))
    else:
        s.add(c[0] == 144, c[2] == 144, c[4] == 72, c[6] == 72)
        s.add(c[1]+c[3] == 72, c[5]+c[7] == 216)
    answer = s.check()
    print('repeat' if repeat else 'uniform', answer, flush=True)
    assert answer == z.unsat


if __name__ == '__main__':
    source()
    test(False)
    test(True)
