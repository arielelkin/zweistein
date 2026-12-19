"""Binary row 55, exact path exclusion and standalone quotient verifier."""
from base64 import b64decode
from collections import Counter
from itertools import product
import z3

CODES = (
    "++--++--.JxcjLwkuHiooBA8UICwcChsZJRULEyQBJhEhEA4rBi0MGikCFhIYAAgiBx0NHwUD",
    "++--++--.LiUZKAknLCAvBA8UIxccChsqHhULEx0NIgIkEA4WEikHKxgMGgEtBQMfESEGJgAI",
    "++++.ChYNEgkRDxQLBAAIEwIVBhcFAwwHDgEQ",
    "++--.DxQLFwkWDRIQBBECEwYVAAgKBwwBDgUD",
    "++--++--.CBQeFygqIxUAJxssJS8QHA4uIBkBByIDHRMfCg8YAhoSLRYGKQwrCQQkBSYLIREN",
    "++--++--.CBQlLCgZIBUAJxsXHi8QHA4uIyoBBx8LIQUmCg8pDBYGGCsSLQIaCQQdEyIDJBEN",
)


def links(code):
    """Check orientable connected trivalent quotient. Return native triples."""
    hands, raw = code.split(".")
    mate = list(b64decode(raw, validate=True))
    n = len(hands)
    assert n in (4, 8)
    corner, side, face, after = [], [], [], []
    for i, hand in enumerate(hands):
        labels = "00000" if i < n // 2 else "0010101"
        k = len(labels)
        start = len(face)
        for t in range(k):
            corner.append((0 if k == 5 else 5) + (t if hand == "+" else -t % k))
            side.append(labels[t if hand == "+" else -1 - t])
            face.append(i)
            after.append(start + (t + 1) % k)
    assert len(mate) == len(face)
    seen = {0}
    triples = set()
    for i, j in enumerate(mate):
        assert i != j and mate[j] == i and side[i] == side[j]
        b = after[j]
        c = after[mate[b]]
        assert after[mate[c]] == i and len({i, b, c}) == 3
        triples.add(tuple(sorted((corner[i], corner[b], corner[c]))))
    for _ in range(n):
        seen.update(face[j] for i, j in enumerate(mate) if face[i] in seen)
    assert len(seen) == n
    return sorted(triples)


def verify():
    solver = z3.SolverFor("QF_LRA")
    a, b, c, d, e = z3.Reals("a b c d e")
    p = [a, d, c, b, e]
    q = [z3.Real(f"q{i}") for i in range(7)]
    solver.add(sum(p) == 540, sum(q) == 900, a + e + q[1] == 360)
    solver.add(a < b, b < c, c < d, d < e, b - a == e - d, d - c > c - b)
    # Q corner order. The first pair is D, the next two pairs are I.
    angles = [q[i] for i in (0, 2, 3, 4, 6, 5)]
    far = [4, 2, 1, 5, 0, 3]
    edges, ends, sides, counts = Counter(), Counter(), Counter(), Counter()
    for kind, (x, y, w) in enumerate(((a, d, c), (c, b, e), (d, c, b))):
        for u, v, r, t in product(range(2), range(2), range(2, 6), range(2, 6)):
            var = z3.Real(f"path{kind}{u}{v}{r}{t}")
            solver.add(var >= 0)
            for i, j, angle in ((u, r, x), (v, t, w), (r ^ 1, t ^ 1, y)):
                edges[tuple(sorted((i, j)))] += var
                solver.add(z3.Implies(var > 0, angles[i] + angles[j] + angle == 360))
            ends[kind, u, v] += var
            sides[r // 2] += var
            sides[t // 2] += var
            counts[kind] += var
    for (i, j), val in edges.items():
        solver.add(val == edges[tuple(sorted((far[i], far[j])))])
    for (kind, u, v), val in ends.items():
        solver.add(val == ends[(1, 0, 2)[kind], 1 - v, 1 - u])
    solver.add(sides[1] == sides[2], counts[0] > 0, counts[2] > 0)
    assert solver.check() == z3.sat
    for code in CODES:
        triples = links(code)
        print(code, triples)
        solver.add(z3.Or(*(sum((p + q)[i] for i in star) != 360 for star in triples)))
    result = solver.check()
    if result == z3.sat:
        print(solver.model())
    print(z3.get_version_string(), result)
    assert result == z3.unsat


if __name__ == "__main__":
    verify()
