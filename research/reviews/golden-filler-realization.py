"""Independent real-algebraic overlap and area check for both motifs."""
import json
from itertools import product
from pathlib import Path

from sage.all import AA, QQ, cos, pi, sin, vector


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def edges(face):
    return zip(face, face[1:] + face[:1])


def overlaps(a, b):
    for face in (a, b):
        for x, y in edges(face):
            pa = [cross(y-x, p) for p in a]
            pb = [cross(y-x, p) for p in b]
            if max(pa) <= min(pb) or max(pb) <= min(pa):
                return False
    return True


def cell(j):
    dirs = [vector(AA, [cos(k*pi/5), sin(k*pi/5)]) for k in range(10)]
    root = AA(5).sqrt()
    q = [vector(AA, [0, 0])]
    for k, length in zip([k for k in range(8) if k != j],
                         [root if j == 2 else 2, 1, (3-root)/2, 1, 1, 1, 1]):
        q.append(q[-1] + length*dirs[k])
    assert q.pop() == q[0]
    h = q[1]-dirs[0]
    pents = {}
    for i, k in zip(range(7), [k for k in range(8) if k != j]):
        p = [h if i == 0 else q[i]]
        for turn in range(5):
            p.append(p[-1] + dirs[(k-2*turn) % 10])
        assert p.pop() == p[0]
        if i in (0, 1, 3, 4, 6):
            assert p[1] == q[(i+1) % 7]
        pents[i] = p[::-1]
    t = q[2]+q[3]-h
    u = sum(pents[3]+pents[4])/5-h
    d = cross(t, u)
    assert d > 0
    faces = [q, [h-x for x in q]] + [pents[i] for i in (0, 1, 3, 6)]
    for face in faces:
        for i, (x, y) in enumerate(edges(face)):
            assert all(cross(y-x, z-x) > 0
                       for k, z in enumerate(face)
                       if k not in (i, (i+1) % len(face)))
    assert sum(cross(x, y) for f in faces for x, y in edges(f)) == 2*d

    all_vertices = [p for f in faces for p in f]
    first = [cross(p, u)/d for p in all_vertices]
    second = [cross(t, p)/d for p in all_vertices]
    n, m = [(max(coords)-min(coords)).floor() for coords in (first, second)]
    for i, k, a, b in product(range(6), range(6), range(-n, n+1), range(-m, m+1)):
        if i != k or a or b:
            assert not overlaps(faces[i], [p+a*t+b*u for p in faces[k]])
    print(f"golden-filler-{j}: checked shifts ±({n}, {m})")

    exact = [t, u] + all_vertices
    return exact


certificate = Path(__file__).resolve().parents[1] / "certificates/golden-filler-cells.json"
for j, record in zip((2, 3), json.loads(certificate.read_text()), strict=True):
    assert record["id"] == f"golden-filler-{j}"
    assert record["kinds"] == [1, 1, 0, 0, 0, 0]
    assert list(map(len, record["faces"])) == [7, 7, 5, 5, 5, 5]
    approximate = record["basis"] + [p for f in record["faces"] for p in f]
    for exact_point, approximate_point in zip(cell(j), approximate, strict=True):
        assert all(abs(x-AA(QQ(y))) < QQ(1)/10**12
                   for x, y in zip(exact_point, approximate_point, strict=True))
