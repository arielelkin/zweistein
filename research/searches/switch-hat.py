"""Exact check and drawing data for Tile(2,sqrt(3)) in five pieces."""
from collections import Counter
import json
from math import sqrt
from pathlib import Path
import sys

# All computations up to drawing export use u+v*exp(i*pi/3).
points = ((0,0), (-1,-1), (1,-3), (3,-3), (5,-3), (5,-1),
          (7,-2), (8,-1), (6,1), (4,1), (3,3), (1,4), (1,2), (-1,2),
          (2,-1), (3,0), (4,0))
cycles = ((0,1,2,3,14), (13,0,14,15,12),
          (7,8,9,16,5,6), (11,12,15,16,9,10), (5,16,15,14,3,4))
U, V = (4,-5), (1,4)


def sub(a,b):
    return a[0]-b[0], a[1]-b[1]


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def norm(a):
    x,y = a
    return x*x+x*y+y*y


def polygon(indices):
    return [points[i] for i in indices]


def edges(p):
    return list(zip(p, p[1:]+p[:1]))


def area2(p):
    return sum(det(a,b) for a,b in edges(p))


def signature(p):
    # All pairwise squared distances in cyclic order up to a change
    # of first corner. No reflection is needed.
    return min(tuple(norm(sub(a,b)) for a in q for b in q)
               for q in (p[i:]+p[:i] for i in range(len(p))))


def main():
    H = polygon(list(range(14)))
    dirs = ((1,0), (1,1), (0,1), (-1,2), (-1,1), (-2,1),
            (-1,0), (-1,-1), (0,-1), (1,-2), (1,-1), (2,-1))
    marked = (-5,-2,0,0,2,-1,1,4,6,3,5,-4,6,-3)
    for (a,b),d in zip(edges(H),marked,strict=True):
        assert sub(b,a)==tuple(x*(1 if d%2 else 2) for x in dirs[d])
    P,R,Q,S,T = faces = [polygon(f) for f in cycles]
    for f in faces:
        for a,b in edges(f):
            for c in f:
                if c!=a and c!=b:
                    assert det(sub(b,a),sub(c,a))>0
    assert signature(P)==signature(R) and signature(Q)==signature(S)==signature(T)
    assert [norm(sub(a,b)) for a,b in edges(P)] == [3,4,4,3,3]
    assert [norm(sub(a,b)) for a,b in edges(Q)] == [4,4,1,1,3,3]
    assert [area2(p) for p in faces]==[13,13,14,14,14]
    assert area2(H)==68
    raw = Counter(pair for f in faces for pair in edges(f))
    assert raw-Counter((b,a) for a,b in raw.elements()) == Counter(edges(H))

    # Modulo the translation lattice, pair every complete directed
    # edge by its initial vertex class and its actual displacement.
    assert det(U,V)==21 and sum(area2(f) for f in (Q,S,T))==42
    def key(a,b):
        return det(a,V)%21, det(U,a)%21, sub(b,a)
    assert Counter(key(a,b) for f in (Q,S,T) for a,b in edges(f)) == \
           Counter(key(b,a) for f in (Q,S,T) for a,b in edges(f))

    def cart(pt):
        x,y = pt
        return [x+y/2,y*sqrt(3)/2]
    record = {
        'id':'switch-h3',
        'name':'The three hexagons from a five-piece Hat',
        'group':'Five-piece Hat',
        'doc':'research/lemmas/switch-hat.md',
        'basis':[cart(U),cart(V)],
        'kinds':[0,0,0],
        'faces':[[cart(a) for a in f] for f in (Q,S,T)],
        'details':'These same three hexagons join two pentagons in each parent of the nonperiodic five-piece Hat tiling. Here they repeat on their own.'
    }
    out = {'points':points, 'pieces':cycles, 'basis_axial':[U,V], 'repeat':record}
    path = Path(__file__).resolve().parents[1]/'certificates/switch-hat.json'
    if sys.argv[1:]==['--write']:
        path.write_text(json.dumps(out,indent=2)+'\n')
    assert json.loads(path.read_text())==json.loads(json.dumps(out))
    print('Verified the five-piece dissection and the three-hexagon repeat.')


if __name__=='__main__':
    main()
