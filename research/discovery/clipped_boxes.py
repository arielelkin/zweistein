"""Finite two-hexagon gate for opposite corner cuts with separated side classes."""
from fractions import Fraction
from itertools import product
from math import isqrt

from . import smith_period

PROOF = "research/lemmas/opposite-cut-hexagons.md"
# All cross-species identifications of two distinct slots with two distinct slots.
PATTERNS = [(0, 1, 2, 3), (0, 1, 0, 3), (0, 1, 1, 3), (0, 1, 2, 0),
            (0, 1, 2, 1), (0, 1, 0, 1), (0, 1, 1, 0)]


def supported(X, Y, Z):
    """Prune triangles with no compatible triangle on the other side of a seam."""
    triangles = {(a, b, c) for a, b, c in product(range(4), repeat=3)
                 if X[a^1] == X[b] and Y[b^1] == Y[c] and Z[a^1] == Z[c]}
    while triangles:
        ab = {(b^1, a^1) for a, b, c in triangles}
        bc = {(c^1, b^1) for a, b, c in triangles}
        ac = {(c^1, a^1) for a, b, c in triangles}
        keep = {(a, b, c) for a, b, c in triangles
                if (a, b) in ab and (b, c) in bc and (a, c) in ac}
        if keep == triangles:
            return True
        triangles = keep
    return False


def torus(X, Y, Z):
    """Try every index-four subgroup and the six permutations fixing the first pose."""
    from itertools import permutations
    for m in (1, 2, 4):
        n = 4 // m
        for r in range(m):
            def index(i, j):
                return (i+r*(j//n)) % m + m*(j % n)

            for tail in permutations((1, 2, 3)):
                states = (0,) + tail
                if all(pool[states[index(i, j)]^1] == pool[states[index(i+di, j+dj)]]
                       for i, j in product(range(m), range(n))
                       for pool, di, dj in ((X, 1, 0), (Y, 0, 1), (Z, 1, 1))):
                    return m, n, r, states


def polygon(W, H, u, v, s, t):
    """Counterclockwise, starting just after the southwest corner cut."""
    return ((u, 0), (W, 0), (W, H-t), (W-s, H), (0, H), (0, v))


def box(poly, axis):
    """Measure in units of |axis|. An irrational axis ratio skips this gate."""
    size = sum(t*t for t in axis)
    for i in range(6):
        ring = poly[i:] + poly[:i]
        x, y = ring[1][0]-ring[0][0], ring[1][1]-ring[0][1]
        norm = size * (x*x+y*y)
        d = isqrt(norm)
        if d*d != norm:
            continue
        coords = tuple((Fraction(x*a+y*b, d), Fraction(x*b-y*a, d)) for a, b in ring)
        left, bottom = coords[4][0], coords[1][1]
        q = tuple((a-left, b-bottom) for a, b in coords)
        W, H = q[1][0], q[4][1]
        data = (W, H, q[0][0], q[5][1], W-q[3][0], H-q[2][1])
        if q == polygon(*data) and min(data) > 0 and max(data[2::2]) < W and max(data[3::2]) < H:
            return data


def period_witness(candidate, axis, poses, solution):
    m, n, r, states = solution

    def state(i, j):
        return states[(i+r*(j//n)) % m + m*(j % n)]

    def origin(i, j):
        x, y = 0, 0
        for k in range(min(i, 0), max(i, 0)):
            W, _, _, _, _, _ = poses[state(k, 0)]
            v = poses[state(k+1, 0)][3]
            x += W if i > 0 else -W
            y -= v if i > 0 else -v
        for k in range(j):
            x -= poses[state(i, k+1)][2]
            y += poses[state(i, k)][1]
        return x, y

    def position(x, y):
        return x*axis[0]-y*axis[1], y*axis[0]+x*axis[1]

    tiles = []
    for i, j in product(range(m), range(n)):
        x, y = origin(i, j)
        a = state(i, j)
        tiles.append((a//2, tuple(position(x+u, y+v) for u, v in polygon(*poses[a]))))
    basis = (position(*origin(m, 0)), position(*origin(-r, n)))
    return smith_period.witness_for(candidate, tiles, basis, "opposite-cut hexagons")


def screen_pair(candidate):
    """Accept normalized exact Cartesian polygons from preflight."""
    a, b = candidate["polygons"]
    if len(a) != 6 or len(b) != 6:
        return None
    for i in range(6):
        axis = tuple(v-u for u, v in zip(a[i-1], a[i]))
        p, q = box(a, axis), box(b, axis)
        if p and q:
            break
    else:
        return None
    for other in (q, (q[1], q[0], q[3], q[2], q[5], q[4])):
        poses = [pose for W,H,u,v,s,t in (p, other)
                 for pose in ((W,H,u,v,s,t), (W,H,s,t,u,v))]
        X = [H-v for W,H,u,v,s,t in poses]
        Y = [W-u for W,H,u,v,s,t in poses]
        Z = [(u, v) for W,H,u,v,s,t in poses]
        if any(pool[0] == pool[1] or pool[2] == pool[3] for pool in (X, Y)):
            return None
        if set(X) & set(Y) or {v*v for v in X+Y} & {u*u+v*v for u,v in Z}:
            continue
        if not supported(X, Y, Z):
            return {"status": "UNTILEABLE_BY_NECESSARY_TESTS", "source": PROOF}
        solution = torus(X, Y, Z)
        assert solution
        return {"source": PROOF, **period_witness(candidate, axis, poses, solution)}
    return None


def audit():
    active = repeats = 0
    for rules in product(PATTERNS, repeat=3):
        possible = supported(*rules)
        period = torus(*rules)
        active += possible
        repeats += bool(period)
        assert possible == bool(period), rules
    print(len(PATTERNS)**3, "patterns,", active, "supported,", repeats, "index-four periods")
    assert active == repeats == 48


if __name__ == "__main__":
    audit()
