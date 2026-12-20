"""Fixed Penrose edge profiles, arbitrary pentagon poses at every incidence."""
from collections import Counter

import z3

SEAMS = [(3, 7), (0, 4), (5, 6), (2, 5), (1, 6), (4, 7), (1, 2)]
STARS = [
    (0, 5, 7), (1, 3, 4, 5, 7), (2, 2, 6), (2, 6, 6, 6),
    (1, 1, 3, 3, 4, 4, 4), (6,) * 5, (1, 3, 4, 4, 4, 4), (4,) * 5,
]
# Two disks of the SAME type. Require every X to mate every -X,
# and similarly for Y.
REPEAT = [(0, 3), (1, 2), (4, 7), (5, 6), (0, 7), (1, 6), (4, 3), (5, 2)]


def source():
    from penrose_spoke_geometry import audit_source, rhombs, rh, seams
    from penrose_vertex_expand import board

    audit_source()

    def labels(slots):
        # The B endpoint in the subdivision source is rh[i][1][1].
        return tuple(sorted(4 * rh[i][0] + (j - rhombs[i].index(rh[i][1][1])) % 4
                            for i, j in slots))

    edges = Counter(labels(pair) for pair in seams.values() if len(pair) == 2)
    vertices = Counter(labels(star) for star in board())
    assert edges == dict(zip(SEAMS, [160, 160, 155, 95, 95, 90, 60]))
    assert vertices == dict(zip(STARS, [155, 80, 60, 35, 25, 16, 10, 5]))
    print(len(rhombs), "rhombi,", sum(edges.values()), "seams,",
          sum(vertices.values()), "complete stars", flush=True)


def nxt(i):
    return i // 4 * 4 + (i + 1) % 4


def solve(repeated):
    s = z3.Solver()
    a = [z3.Real(f"a{i}") for i in range(10)]
    e = [z3.Real(f"e{i}") for i in range(10)]
    for b in (0, 5):
        s.add(sum(a[b:b+5]) == 3)
        for i in range(5):
            j, t, l, r, h = [b + (i+x) % 5 for x in range(5)]
            s.add(z3.Implies(z3.And(e[h] == e[j], e[r] == e[t]),
                             (a[t] == a[h]) == (a[l] == a[r])))
            s.add(a[j] > 0, a[j] < 1, a[j] + a[t] != 1)
            s.add(z3.Implies(e[j] == e[l], z3.And(a[j]+a[l] != 1, a[t]+a[r] != 1)))
            s.add(z3.Implies(z3.And(e[j] == e[h], e[t] == e[l], a[j]+a[l] == 1),
                             z3.And(2*a[j] != 1, 3*a[j] != 2, 3*a[l] != 2)))
    A = [[z3.Real(f"r{i}{j}") for j in range(5)] for i in range(8)]
    E = [[z3.Real(f"t{i}{j}") for j in range(5)] for i in range(8)]
    earlier = []
    for i in [0, 4, 3, 7, 2, 6, 1, 5]:
        q = z3.Bool(f"q{i}")
        # Name the first species P. Index each polygon's native vertices
        # by the first time we encounter that species in this order.
        s.add(z3.Or([
            z3.And([A[i][j] == a[b+(f+d*j) % 5] for j in range(5)] +
                   [E[i][j] == e[b+(f+d*j-(d<0)) % 5] for j in range(5)] +
                   [q == (b == 5), z3.Or(earlier) if b == 5 and (f != 0 or d != 1) else True])
            for b in ((0, 5) if i else (0,))
            for d in ((1, -1) if i else (1,))
            for f in (range(5) if i else (0,))]))
        earlier.append(q)
        s.add(E[i][4] == E[nxt(i)][0])
    for i, k in (REPEAT if repeated else SEAMS):
        for x, z in [(i, k), (k, i)]:
            s.add(E[x][2] == E[nxt(z)][1], E[x][3] == E[z][3])
            s.add(A[x][4] + A[nxt(x)][1] + A[z][3] == 2)
    for i in (0, 4):
        s.add(sum(A[j][0] for j in range(i, i+4)) == 2)
    if repeated:
        for i in range(4):
            s.add((A[i][2] - A[i+4][2]) * (-1)**i < 0)
        # Exclude X = Y and X = -Y by the one-disk torus.
        for k in (1, 2):
            s.add(z3.Or(A[0][3] != A[k][3], A[3][3] != A[3-k][3],
                        E[0][2] != E[k][2], E[3][2] != E[3-k][2],
                        E[0][3] != E[k][3]))
    else:
        for star in STARS:
            s.add(sum(A[i][2] for i in star) == 2)
    result = s.check()
    print("repeat" if repeated else "uniform", result, flush=True)
    assert result == z3.unsat


if __name__ == "__main__":
    source()
    solve(False)
    solve(True)
