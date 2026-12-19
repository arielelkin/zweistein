"""Verify the short-side golden filler torus from its saved motif."""

import json
from itertools import product
from pathlib import Path

from sage.all import AA

from golden_filler_corona import D, K, edges, exact_values, tile


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def sub(u, v):
    return u[0]-v[0], u[1]-v[1]


def verify(record):
    r = K.gen()
    controls = json.loads(Path("research/certificates/golden-filler-deformed.json").read_text())
    p = tuple(exact_values(controls[1])[7:])
    q = (1+(r-1)/1000, K(1), 1+(r-2)/1000, (3*r-5)/2000,
         1+(r-2)/1000, 1+(r-2)/1000, 1+(r-1)/2000)
    assert min(p) > 0 and min(q) > 0
    assert min(q)/max(q) < K(1)/1000
    for control in controls:
        lengths = exact_values(control)[:7]
        assert min(lengths)/max(lengths) > K(1)/10
    assert ((3-r)/2)/r > K(1)/10 and ((3-r)/2)/2 > K(1)/10

    u, v = (tuple(map(K, a)) for a in record["exact_basis"])
    faces = [tuple(tuple(map(K, a)) for a in f) for f in record["exact_faces"]]
    area = det(u, v)
    assert area > 0
    assert sorted(record["kinds"]) == [0, 0, 0, 0, 1, 1]
    assert len(faces) == len(set(faces)) == 6
    angles = (3,)*5, (2,4,4,3,4,4,4)
    for species, face in zip(record["kinds"], faces):
        assert min(face) == face[0]
        assert len(face) == len(angles[species])
        assert all(det(sub(b,a), sub(c,b)) > 0
                   for a,b,c in zip(face, face[1:]+face[:1], face[2:]+face[:2]))
        assert any(tile((species,i,hand), face[0], d, (p,q), angles)[0][1] == face
                   for i,hand,d in product(range(len(face)), (1,-1), range(len(D))))
    assert sum(det(a,b) for face in faces for a,b in edges(face)) == 2*area

    def separate(a,b):
        return any(all(det(sub(y,x), sub(z,x)) <= 0 for z in other)
                   for face,other in ((a,b),(b,a)) for x,y in edges(face))

    projections = [(det(a,v)/area, det(u,a)/area) for face in faces for a in face]
    m,n = [(max(c)-min(c)).floor() for c in zip(*projections)]
    for a,b,i,j in product(faces,faces,range(-m,m+1),range(-n,n+1)):
        if a != b or i or j:
            shift = i*u[0]+j*v[0], i*u[1]+j*v[1]
            assert separate(a, tuple(sub(x,shift) for x in b))
    return (u,v), faces


def cartesian(point):
    r = AA(K.gen())
    cosine = (1+r)/4
    sine = (1-cosine**2).sqrt()
    x,y = map(AA,point)
    return [float(x+y*cosine), float(y*sine)]


if __name__ == "__main__":
    path = Path("research/certificates/golden-filler-short-side-3.json")
    record = json.loads(path.read_text())
    basis, faces = verify(record)
    assert record["basis"] == [cartesian(a) for a in basis]
    assert record["faces"] == [[cartesian(a) for a in f] for f in faces]
    print(record["id"], "verified")
