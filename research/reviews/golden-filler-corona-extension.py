"""Independent exact short-side motif check and contact-deformation rank."""

import json
from itertools import product
from pathlib import Path

from sage.all import AA, QuadraticField, matrix, vector

K = QuadraticField(5, "r")
r = K.gen()
phi = (1 + r) / 2


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def edges(face):
    return list(zip(face, face[1:] + face[:1]))


def hull(points):
    def chain(ordered):
        result = []
        for point in ordered:
            while len(result) > 1 and det(result[-1]-result[-2], point-result[-1]) <= 0:
                result.pop()
            result.append(point)
        return result[:-1]

    ordered = [vector(K, p) for p in sorted(set(map(tuple, points)))]
    return chain(ordered) + chain(reversed(ordered))


def read(name):
    return json.loads(Path("research/certificates", name + ".json").read_text())


def check():
    record = read("golden-filler-short-side-3")
    u, v = [vector(K, a) for a in record["exact_basis"]]
    faces = [[vector(K, a) for a in f] for f in record["exact_faces"]]
    kinds = record["kinds"]
    area = det(u, v)
    assert record["id"] == "golden-filler-short-side-3"
    assert area > 0 and sorted(kinds) == [0]*4+[1]*2
    assert len(kinds) == len(faces)
    q = [1+(r-1)/1000, K(1), 1+(r-2)/1000, (3*r-5)/2000,
         1+(r-2)/1000, 1+(r-2)/1000, 1+(r-1)/2000]
    p = [K(a.replace("s", "r")) for a in
         read("golden-filler-deformed")[1]["exact_parameters"][7:12]]
    angles = [[3]*5, [2,4,4,3,4,4,4]]
    directions = [vector(K, [1, 0]), vector(K, [0, 1])]
    for _ in range(8):
        directions.append(phi*directions[-1]-directions[-2])

    def cart(a):
        return [float(AA(a[0]+a[1]*phi/2)), float(AA(a[1])*(1-AA(phi/2)**2).sqrt())]

    def dot(a, b):
        return a.dot_product(b) + phi/2*(a[0]*b[1]+a[1]*b[0])

    registrations = []
    for kind, face in zip(kinds, faces):
        vectors = [b-a for a,b in edges(face)]
        n = len(vectors)
        assert n == len(angles[kind])
        target = list(zip([p,q][kind], angles[kind], angles[kind][1:]+angles[kind][:1]))
        laws = {3: (phi-1)/2, 4: phi/2, 2: (1-phi)/2}
        fits = []
        for index, step in product(range(n), (-1, 1)):
            slots = [(index + step*k) % n for k in range(n)]
            data = [target[k] for k in slots]
            lengths = [x[0] for x in data]
            endpoint = 1 if step == 1 else 2
            if all(dot(a,a) == length**2 for a,length in zip(vectors,lengths)) and all(
                det(vectors[k-1], vectors[k]) > 0 and
                dot(vectors[k-1], vectors[k]) ==
                laws[data[k][endpoint]]*lengths[k-1]*lengths[k] for k in range(n)
            ):
                fits.append((slots, lengths))
        assert fits
        registrations.append(fits[0])
    assert record["basis"] == list(map(cart, (u,v)))
    assert record["faces"] == [list(map(cart, f)) for f in faces]
    assert sum(det(a,b) for face in faces for a,b in edges(face)) == 2*area

    # A shift creates interior intersection iff it is interior to the
    # Minkowski difference. Reciprocal extrema bound its lattice indices.
    contacts = []
    for i, j in product(range(len(faces)), repeat=2):
        a,b = faces[i], faces[j]
        difference = hull(x-y for x in a for y in b)
        axes = [[det(x,v)/area for x in difference], [det(u,x)/area for x in difference]]
        bounds = [range(min(axis).ceil(), max(axis).floor()+1) for axis in axes]
        for m,n in product(*bounds):
            if i == j and m == n == 0:
                continue
            t = m*u+n*v
            signs = [det(y-x,t-x) for x,y in edges(difference)]
            assert min(signs) <= 0
            if min(signs) == 0:
                contacts.append((i,j,m,n))
    print(record["id"], "verified independently;", len(contacts), "directed contacts")
    return faces, kinds, (u,v), registrations, directions, contacts


if __name__ == "__main__":
    check()
