"""Exact six-pentagon escape with a freely shifted flat contact, plus drawing data."""
import argparse
import json
from itertools import product
from math import sqrt
from pathlib import Path


OUT = Path("research/certificates/sphinx-sliding-slot.json")
ATLAS = Path("research/certificates/sphinx-sliding-slot-atlas.json")
D = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
Z = {-3: (23, -4), 3: (19, 4), 2: (42, 0)}
H = [(23, -4), (4, 19), (-19, 23), (-42, 0), (42, -42)]
G = [(23, -4), (61, 4), (42, 42), (-4, 65), (4, 19)]
Q = (-3, -3, -3, 2, -3, 2)
P = (-3, -3, -3, 2, 3, 2)
T = (-3, -3, 2, -3, -3, 2)
ROWS = [(-3, -3, 2, -3, 2, -3), (-3, 2, -3, -3, -3, 2)]


def rot(a, i):
    x, y = a
    for _ in range(i % 6):
        x, y = -y, x+y
    return x, y


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def norm(d):
    return d[0]**2+d[0]*d[1]+d[1]**2


def orbit(t, d):
    rev = tuple(2 if x == 2 else -x for x in t[::-1])
    return {v[i:]+v[:i] for v in (t, rev) for i in range(0, 6, d)}


def true_vertices(v):
    u = [a for i, a in enumerate(v) if a != v[i-1]]
    out = []
    for i, a in enumerate(u):
        b, c = u[i-1], u[(i+1) % len(u)]
        if cross(sub(a, b), sub(c, b)):
            out.append(a)
        else:
            assert max(norm(sub(a, b)), norm(sub(a, c))) < norm(sub(b, c))
    assert len(out) == 5
    for i in range(5):
        a, b = out[i-1], out[i]
        assert all(cross(sub(b, a), sub(p, a)) > 0 for p in out if p not in (a, b))
    return out


def congruent(u, v):
    return any(all(norm(sub(u[i], u[j])) == norm(sub(v[(k+i*d) % 5], v[(k+j*d) % 5]))
                   for i, j in product(range(5), repeat=2))
               for k, d in product(range(5), (1, -1)))


def near(v, i):
    return add(v, D[i % 6])


def contact(v, i):
    return add((84*v[0], 84*v[1]), rot(Z[ROWS[v[1] % 2][i % 6]], i))


def face(v, i):
    places = [(near(v, i), i+2), (near(v, i+1), i+4), (v, i)]
    word = tuple(ROWS[w[1] % 2][(j+k) % 6] for w, j in places for k in (0, 1))
    assert word in orbit(T, 2)
    return true_vertices([contact(w, j+k) for w, j in places for k in (1, 0)])


def cell():
    assert not congruent(H, G)
    slots = []
    for word in Q, P:
        p = [rot(Z[a], i) for i, a in enumerate(word)]
        assert true_vertices(p) == H
        slots.append(p[4])
    assert slots == [(-4, -19), (4, -23)]
    motif, kinds = [], []
    for y in range(2):
        v = (0, y)
        assert ROWS[y] in orbit(Q, 1)
        hub = true_vertices([contact(v, j) for j in range(6)])
        assert congruent(hub, H)
        for i in range(6):
            assert congruent(face(v, i), G)
        motif.extend([hub, face(v, 0), face(v, 3)])
        kinds.extend([0, 1, 1])
    assert sum(cross(p[i-1], p[i]) for p in motif for i in range(5)) == 4*84**2
    return dict(unit="triangular basis 1,exp(i*pi/3), both divided by 84",
                basis=[(84, 0), (0, 168)], faces=motif, kinds=kinds,
                hub=H, gap=G, slots=slots, rows=ROWS)


def drawing(obj):
    # Approximation for the atlas only.
    def xy(v):
        x, y = v
        return [(x+y/2)/84, y*sqrt(3)/168]
    return [dict(id="sphinx-sliding-slot", name="Two pentagons with a sliding contact",
                 group="Triangular grid controls", doc="research/counterexamples/sphinx-sliding-slot.md",
                 basis=list(map(xy, obj["basis"])), kinds=obj["kinds"],
                 faces=[list(map(xy, p)) for p in obj["faces"]],
                 details="Neither pentagon tiles alone. A straight side hides two possible contact positions. The six-pentagon repeat prevents aperiodicity.")]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    obj = cell()
    for path, data in [(OUT, obj), (ATLAS, drawing(obj))]:
        encoded = json.dumps(data, indent=2)+"\n"
        if args.check:
            assert path.read_text() == encoded
        else:
            path.write_text(encoded)
    print("Six convex pentagons, two distinct shapes, two slot positions")
