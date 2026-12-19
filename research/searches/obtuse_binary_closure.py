"""Prove closure of two formal binary-length quotient records by contraction."""
import argparse
import json
from base64 import b64decode
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

from sage.all import ComplexIntervalField, QQ, RealIntervalField, identity_matrix, matrix, vector

ROOT = Path(__file__).resolve().parents[2]
AXIS = ROOT / "research/certificates/obtuse-binary-axis.jsonl"

# The old records are keyed by row and a prefix of the encoded side involution.
# Each centre lists the retained free excesses and, last, the length-1 share.
CASES = {
    7: ("LTIpNwc5", None, ("0.4683693824300554", "0.3377400034440946",
                            "0.4989163118008066", "0.5163483625730265")),
    45: ("LDM4BkM9", (8, "0.5214589329344661"), ("0.2687103570636353",
                             "0.5084283239973502", "0.3172618843842728",
                             "0.5251709548824921")),
}
R = RealIntervalField(128)
RADIUS = QQ(1) / 10**10


def decode(words, code):
    hands, raw = code.split(".")
    assert len(hands) == 16 and set(hands) == {"+", "-"}
    mates = b64decode(raw, validate=True)
    corners, labels, nxt, sides = [], [], [], []
    for i, hand in enumerate(hands):
        h = i // 8
        w = words[h]
        n, start = len(w), len(corners)
        for j in range(n):
            corners.append(5*h + (j if hand == "+" else -j % n))
            labels.append(w[j if hand == "+" else -1-j])
            nxt.append(start + (j+1) % n)
            sides.append((i, j))
    assert len(mates) == len(corners)
    stars = set()
    for i, j in enumerate(mates):
        assert j != i and mates[j] == i and labels[i] == labels[j]
        p = nxt[j]
        q = nxt[mates[p]]
        assert len({i, p, q}) == 3 and nxt[mates[q]] == i
        stars.add(tuple(sorted(corners[k] for k in (i, p, q))))
    todo, seen = [0], set()
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            todo.extend((nxt[i], mates[i]))
    assert len(seen) == len(mates)
    partners = [[] for _ in hands]
    for (i, _), j in zip(sides, mates, strict=True):
        partners[i].append(sides[j])
    return hands, partners, sorted(stars)


def angle_forms(stars, fixed):
    rows = [(tuple(range(5)), 1), (tuple(range(5, 12)), 3)]
    rows.extend((s, 1) for s in stars)
    if fixed:
        i, v = fixed
        rows.append(((i,), QQ(Fraction(v))))
    m = matrix(QQ, [[s.count(i) for i in range(12)] + [rhs]
                    for s, rhs in rows]).echelon_form()
    pivots = m.pivots()
    free = sorted(set(range(12)) - set(pivots))
    assert len(pivots) == 9 and len(free) == 3 and 12 not in pivots
    return [(m[pivots.index(i), 12], tuple(-m[pivots.index(i), j] for j in free))
            if i in pivots else (QQ(0), tuple(QQ(i == j) for j in free))
            for i in range(12)]


def evaluate(words, forms, y):
    """Evaluate simultaneous closure and its Jacobian in a directed interval box."""
    dot = lambda a, b: sum(v*w for v, w in zip(a, b, strict=True))
    x = [R(c)+dot(a, y[:3]) for c, a in forms]
    half_pi = R.pi()/2
    vals, jac = [], []
    for h, w in enumerate(words):
        theta = R(0)
        dtheta = [R(0)]*3
        f = [R(0), R(0)]
        j = [[R(0)]*4 for _ in f]
        for k, label in enumerate(w):
            if k:
                i = 5*h+k
                theta += half_pi*(1-x[i])
                dtheta = [d-half_pi*a for d, a in zip(dtheta, forms[i][1], strict=True)]
            length, dl = (y[3], 1) if label == "1" else (1-y[3], -1)
            c, s = theta.cos(), theta.sin()
            for u, t, dt in ((0, c, -s), (1, s, c)):
                f[u] += length*t
                for a in range(3):
                    j[u][a] += length*dt*dtheta[a]
                j[u][3] += dl*t
        vals.extend(f)
        jac.extend(j)
    return vector(R, vals), matrix(R, jac), x


def contraction(words, forms, center):
    center = tuple(QQ(Fraction(v)) for v in center)
    X = [R(c-RADIUS, c+RADIUS) for c in center]
    f, j_point, _ = evaluate(words, forms, list(map(R, center)))
    _, j_box, x_box = evaluate(words, forms, X)
    # Choose a rational preconditioner. The subsequent inequalities use
    # only directed intervals and hold for this exact rational matrix.
    A = matrix(QQ, 4, 4, [QQ(v.center()) for v in j_point.list()]).inverse()
    error = identity_matrix(R, 4) - A.change_ring(R)*j_box
    q = max(sum(max(abs(v.lower()), abs(v.upper())).exact_rational()
                for v in error.row(i)) for i in range(4))
    shift = A.change_ring(R)*f
    d = max(max(abs(v.lower()), abs(v.upper())).exact_rational() for v in shift)
    assert q < QQ(1)/100
    assert d + q*RADIUS < RADIUS
    assert all(v.lower() > 0 and v.upper() < 1 for v in [*x_box, X[-1]])
    assert X[-1].lower() > QQ(1)/2 or X[-1].upper() < QQ(1)/2
    return x_box, X[-1], q, d


def drawing(words, hands, partners, excess, share):
    C = ComplexIntervalField(128)
    proto = []
    for h, w in enumerate(words):
        theta = R(0)
        vertices = [C(0)]
        for k, label in enumerate(w):
            if k:
                theta += R.pi()/2*(1-excess[5*h+k])
            length = share if label == "1" else 1-share
            vertices.append(vertices[-1] + length*C(theta.cos(), theta.sin()))
        assert C(0) in vertices[-1]
        proto.append(vertices[:-1])
    raw = []
    for i, hand in enumerate(hands):
        poly = proto[i//8]
        raw.append(poly if hand == "+" else
                   [z.conjugate() for z in poly[:1]+poly[:0:-1]])

    # Develop the faces along a spanning tree of the dual graph.
    faces = {0: raw[0]}
    for _ in raw:
        for i, poly in list(faces.items()):
            for j, (t, k) in enumerate(partners[i]):
                if t in faces:
                    continue
                other = raw[t]
                a = other[(k+1) % len(other)]
                u = other[k]-a
                v = poly[(j+1) % len(poly)]-poly[j]
                assert C(0) not in u
                faces[t] = [poly[j]+v/u*(p-a) for p in other]
    assert len(faces) == len(hands)
    faces = [faces[i] for i in range(len(hands))]
    offsets = []
    for i, poly in enumerate(faces):
        for j, (t, k) in enumerate(partners[i]):
            other = faces[t]
            z = poly[j]-other[(k+1) % len(other)]
            assert C(0) in z-(poly[(j+1) % len(poly)]-other[k])
            offsets.append(z)

    def det(u, v):
        return u.real()*v.imag()-u.imag()*v.real()

    # Each offset is a deck translation. The quotient area is the lattice
    # covolume, so det(u,v)/area is an integer for each pair of offsets.
    area = sum(det(poly[j-1], p) for poly in faces for j, p in enumerate(poly))/2
    assert area.lower() > 0
    for u, v in product(offsets, repeat=2):
        index = det(u, v)/area
        if index.lower() > QQ(1)/2 and index.upper() < QQ(3)/2:
            break
    else:
        raise AssertionError("No period basis among the seam offsets")

    def xy(z):
        return [float(z.real().center()), float(z.imag().center())]

    return dict(basis=[xy(u), xy(v)], faces=[[xy(z) for z in p] for p in faces],
                kinds=[0]*8+[1]*8)


def rigid_row45(words, forms, x, hands, partners):
    from obtuse_four import Sweep, either, word_pair
    from obtuse_four_lift import offer, requirements

    sweep = Sweep(word_pair(*words))
    eligible = {s for s in sweep.eq if 0 in sum(x[j] for j in s)-1}
    for s in eligible:
        assert sum(forms[j][0] for j in s) == 1
        assert all(sum(forms[j][1][k] for j in s) == 0 for k in range(3))
    crowns = sweep.crowns(sweep.reduce(either(sweep.eq[s] for s in eligible)))
    assert tuple(map(len, crowns)) == (2, 2)
    for h, rings in enumerate(crowns):
        for ring in rings:
            for j, (t, k, _) in enumerate(ring):
                req = requirements(sweep.words, h, ring, j)
                assert sum(req == (t, offer(r, k)) for r in crowns[t]) == 1

    zero = vector(QQ, 4)
    half = vector(QQ, [2, 0, 0, 0])
    turns = [vector(QQ, [1-c, *(-v for v in a)]) for c, a in forms]
    heading = [[sum(turns[5*h+1:5*h+k+1], zero) for k in range(n)]
               for h, n in enumerate((5, 7))]
    raw = [heading[i//8] if hand == "+" else
           [half-v for v in reversed(heading[i//8])] for i, hand in enumerate(hands)]
    rot = {0: zero}
    for _ in hands:
        for i, r in list(rot.items()):
            for j, (t, k) in enumerate(partners[i]):
                candidate = r+raw[i][j]+half-raw[t][k]
                candidate[0] -= 4*(candidate[0]/4).floor()
                if t in rot:
                    assert rot[t] == candidate
                else:
                    rot[t] = candidate
    assert len(rot) == len(hands)

    def native(i, j):
        return j if hands[i] == "+" else len(partners[i])-1-j

    states = defaultdict(list)
    for i, hand in enumerate(hands):
        ring = [None]*len(partners[i])
        for j, (t, k) in enumerate(partners[i]):
            ring[native(i, j)] = (t//8, native(t, k), -1 if hand == hands[t] else 1)
        ring = tuple(ring)
        assert ring in crowns[i//8]
        states[i//8, hand, ring].append(rot[i])
    assert len(states) == 8
    for rotations in states.values():
        u, v = rotations
        assert u-v in (half, -half)
    for h, n in enumerate((5, 7)):
        assert all(0 not in x[5*h+i]-x[5*h+j] for i in range(n) for j in range(i))
    print("45: unique up to isometry, primitive 16-face translation cell")


def run(drawings_path=None):
    data = {r["index"]:r for r in map(json.loads, AXIS.read_text().splitlines())}
    drawings = []
    for i, (prefix, fixed, center) in CASES.items():
        row = data[i]
        words = row["words"]
        code, = [c for c in row["quotients"] if c.split(".")[1].startswith(prefix)]
        hands, partners, stars = decode(words, code)
        forms = angle_forms(stars, fixed)
        x, l, q, d = contraction(words, forms, center)
        geom = drawing(words, hands, partners, x, l)
        if i == 45:
            rigid_row45(words, forms, x, hands, partners)
        drawings.append(dict(index=i, words=words, **geom))
        print(i, words, "contractive", float(q), float(d), "16 faces", flush=True)
    if drawings_path:
        drawings_path.write_text(json.dumps(drawings, indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drawings", type=Path)
    run(parser.parse_args().drawings)
