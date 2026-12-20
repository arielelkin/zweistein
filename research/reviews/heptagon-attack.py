"""Audit one proposed pair using integer arithmetic, independently of its producer."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd


# Coordinates are (X/200, Y sqrt(3)/200). Vertices 17,18 are auxiliary.
v = [(0, 0), (-123, -41), (-23, -141), (377, -141), (477, -41), (600, -82),
     (723, -41), (623, 59), (423, 59), (423, 141), (300, 182), (200, 82),
     (0, 82), (73, -141), (527, 59), (123, -41), (248, 34), (546, 182), (671, 107)]
p1, p, p3, p4 = [0, 1, 2, 13, 15], [4, 5, 6, 7, 14], [16, 8, 9, 10, 11], [11, 12, 0, 15, 16]
q, aux = [15, 13, 3, 4, 14, 8, 16], [17, 9, 8, 7, 18]
parts = [p1, p, p3, p4, q]
h = list(range(13))


def diff(a, b):
    return b[0] - a[0], b[1] - a[1]


def edge(i, j):
    return diff(v[i], v[j])


def norm(z):
    return z[0]**2 + 3*z[1]**2


def mul(z, w):
    return z[0]*w[0] - 3*z[1]*w[1], z[0]*w[1] + z[1]*w[0]


def det(u, w):
    return u[0]*w[1] - u[1]*w[0]


def turn(i, j, k):
    return det(edge(i, j), edge(i, k))


def pairs(f):
    return list(zip(f, f[1:] + f[:1]))


def separate(f, g):
    return any(all(turn(a, b, j) <= 0 for j in g) for a, b in pairs(f))


def congruences(f, g):
    """List images of f's vertices as index sequences in g, in either hand."""
    return [w[k:] + w[:k] for w in [g, g[::-1]] for k in range(len(g))
            if all(norm(edge(a, b)) == norm(edge(c, d))
                   for (a, c), (b, d) in combinations(zip(f, w[k:] + w[:k]), 2))]


def geometry():
    # Kaplan's hat_outline in the (1, exp(i*pi/3)) basis from geometry.js.
    base = [(0, 0), (-1, -1), (0, -2), (2, -2), (2, -1), (4, -2), (5, -1),
            (4, 0), (3, 0), (2, 2), (0, 3), (0, 2), (-1, 2)]
    hat = [(2*x + y, y) for x, y in base]
    for i, j in pairs(h):
        u = diff(hat[i], hat[j])
        scale = {4: 100, 12: 41, 16: 100}[norm(u)]
        assert edge(i, j) == tuple(scale*a for a in u)
    assert sum(det(v[i], v[j]) for i, j in pairs(h)) > 0
    assert all(turn((i-1) % 13, i, (i+1) % 13) for i in h)
    for (a, b), (c, d) in combinations(pairs(h), 2):
        if len({a, b, c, d}) == 4:
            assert (turn(a, b, c)*turn(a, b, d) > 0 or turn(c, d, a)*turn(c, d, b) > 0
                    or any(max(v[i][t] for i in m) < min(v[j][t] for j in n)
                           for t in (0, 1) for m, n in [((a,b),(c,d)), ((c,d),(a,b))]))
    for f in parts + [aux]:
        for a, b in pairs(f):
            assert all(turn(a, b, j) > 0 for j in f if j not in (a, b))
    for f, g in combinations(parts + [aux], 2):
        assert separate(f, g) or separate(g, f)
    expected = [[15, 0, 1, 2, 13], p, [8, 9, 10, 11, 16], [15, 0, 12, 11, 16], aux]
    assert [congruences(p, g) for g in parts[:4] + [aux]] == [[w] for w in expected]
    assert congruences(q, q) == [q]
    boundary = [0, 1, 2, 13, 3, 4, 5, 6, 7, 14, 8, 9, 10, 11, 12]
    assert v[2][0] < v[13][0] < v[3][0] and not turn(2, 13, 3)
    assert v[7][0] > v[14][0] > v[8][0] and not turn(7, 14, 8)
    chain = [e for f in parts for e in pairs(f)] + pairs(boundary[::-1])
    assert sorted(chain) == sorted((j, i) for i, j in chain)
    print("Parent, dissection, isometries, auxiliary P verified")


def arg(i, j, k):
    """CCW angle at j in a CCW polygon, as a primitive direction."""
    a, b = edge(j, k)
    z = mul((a, -b), edge(j, i))
    assert z[1] > 0 and det((1, 1), z) > 0  # 60 < angle < 180
    return tuple(c // gcd(*z) for c in z)


def halfturns(word):
    # Residual angle in [0,pi), never more than one pi-crossing per step.
    count, z = 0, (1, 0)
    for angle in word:
        x, y = mul(z, angle)
        if y < 0 or (not y and x < 0):
            count += 1
            x, y = -x, -y
        z = x, y
    return count if not z[1] else None


angles = dict(A=(-3, 7), U=(-1, 1), R=(0, 1), B=(-1, 2),
              C=(-23, 7), D=(1, 2), E=(-7, 1), F=(-11, 4))
x, s, b, r, unit, long = 96**2, 104**2, 12*41**2, 13*50**2, 200**2, 304**2


def stars():
    raw = []
    for f, word, lengths in [(p, "AURUB", [b,b,unit,x,r]), (q, "CDUEDEF", [r,long,unit,r,s,r,r])]:
        for n, (label, length) in enumerate(zip(word, lengths, strict=True)):
            i, j, k = f[n-1], f[n], f[(n+1) % len(f)]
            raw.append(arg(i,j,k))
            assert raw[-1] == angles[label] and norm(edge(j,k)) == length
    assert x < s < b < r < 4*x < unit < long
    lookup = {z: k for k, z in angles.items()}
    assert len(lookup) == 8
    types = {1:set(), 2:set()}
    trials = 0
    for n in range(2, 6):
        for st in combinations_with_replacement(raw, n):
            trials += 1
            t = halfturns(st)
            if t in types:
                types[t].add("".join(sorted(lookup[z] for z in st)))
    assert types[1] == {"BD", "RR"}
    assert types[2] == {"AAC", "AER", "BBF", "UUU", "DEU", "BBDD", "BDRR", "RRRR"}
    print(trials, "multisets with multiplicity,", sorted(types[1]), sorted(types[2]))
    return set("".join(types[1]))


def contacts(flat):
    # Each pair gives squared length and the far corner.
    def compatible(a, c):
        return a[0] == c[0] or min(a, c)[1] in flat
    # The two A sectors at C, or the two B sectors at F, against Q's r rays.
    for short, other, ends in [(b, "B", "DF"), (x, "A", "CE")]:
        rays = [(short, "U"), (r, other)]
        viable = [w for w in product(rays, repeat=2)
                  if all(compatible(u, (r, label)) for u, label in zip(w, ends))]
        assert viable == [((r, other), (r, other))]
    # At 8, which of the R rays matches the b ray towards 9?
    assert [u for u in (b, unit) if compatible((b, "U"), (u, "U"))] == [b]
    # The R unit ray passes through 14. D + flat requires B there.
    assert edge(8,7) == (200,0) and edge(8,14) == (104,0)
    # Which B ray at 14 can run towards 4? The x ray ends in U.
    assert [u for u in [(x, "U"), (r, "A")] if compatible(u, (r, "E"))] == [(r, "A")]
    print("Forced rays at 15, 16, 8 and 14 verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    geometry()
    contacts(stars())
