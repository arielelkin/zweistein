"""Audit the two switch certificates and the fit lemma independently."""
import json
from collections import Counter
from itertools import product
from pathlib import Path
import runpy

import sympy as sp

root = Path(__file__).resolve().parents[1]
cut = json.loads((root / "certificates/switch-hat.json").read_text())
drawing = json.loads((root / "certificates/switch-drawing.json").read_text())
points = cut["points"]
rows = cut["pieces"]
assert points == drawing["points"] and rows == drawing["pieces"]
faces = [[points[i] for i in row] for row in rows]


def edges(poly):
    return zip(poly[-1:] + poly[:-1], poly)


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


def outside(P, Q):
    return any(all(cross(a, b, c) <= 0 for c in Q) for a, b in edges(P))


def separate(P, Q):
    assert outside(P, Q) or outside(Q, P)


def move(p, pose):
    u, v, k, mirrored = pose
    a, b = p
    if mirrored:
        a, b = a+b, -b
    x, y = [(a,b), (-b,a+b), (-a-b,a), (-a,-b), (b,-a-b), (a+b,-a)][k]
    return (u+x, v+y)


def geometry():
    for P in faces:
        for a,b in edges(P):
            assert all(cross(a,b,c)>0 for c in P if c not in (a,b))
    # Verify congruence by concrete rotations and translations.
    for i, j in [(0,1),(2,3),(2,4)]:
        P, Q = faces[i], faces[j]
        assert any({move(p,(x,y,k,0)) for p in P} == set(map(tuple,Q))
                   for q in Q for k in range(6)
                   for x,y in [(q[0]-move(P[0],(0,0,k,0))[0],
                                q[1]-move(P[0],(0,0,k,0))[1])])
    # Periodic hexagons. Any potentially intersecting translation has
    # |dx|,|dy| <= 7 so |m| <= 35/21 and |n| <= 63/21.
    assert cut["basis_axial"] == [[4,-5],[1,4]]
    hexes = faces[2:]
    assert all(1<=x<=8 and -3<=y<=4 for P in hexes for x,y in P)
    assert sum(cross((0,0),a,b) for P in hexes for a,b in edges(P)) == 42
    for P, Q in product(hexes,repeat=2):
        for m,n in product(range(-1,2), range(-3,4)):
            if (m,n)!=(0,0) or P is not Q:
                separate(P, [(x+4*m+n,y-5*m+4*n) for x,y in Q])

    poses = drawing["poses"]
    assert len(poses)==1156 and sum(p[3] for p in poses)==147
    assert poses[0][:2]==[0,0] and drawing["level"]==3
    # Share only the cited recurrence. Check all marked displacement vectors
    # and the entire vertex correspondence rather than propagate poses.
    src = runpy.run_path(str(root / "searches/source-decoration-hat-patch.py"))
    seen = {}
    boxes = []
    for pose, (_, flip, old) in zip(poses,src["build"](3),strict=True):
        assert pose[3]==int(flip) and pose[2] in range(6)
        old.insert(3,tuple((x+y)/2 for x,y in zip(old[2],old[3])))
        new = [move(p,pose) for p in points[:14]]
        for (c,d),(a,b) in zip(edges(old),edges(new)):
            x,y = b[0]-a[0], b[1]-a[1]
            sq = x*x+x*y+y*y
            assert sq in (3,4)
            assert src["hexPt"](x,y)==tuple((v-u)*(4 if sq==4 else 2)
                                             for u,v in zip(c,d))
            assert seen.setdefault(d,b)==b
        for P in faces:
            S = [move(p,pose) for p in (P[::-1] if flip else P)]
            X,Y = zip(*S)
            boxes.append((min(X),max(X),min(Y),max(Y),S))
    assert len(seen)==len(set(seen.values()))
    active = []
    for l,r,b,t,P in sorted(boxes):
        active = [a for a in active if a[0]>l]
        for _,bottom,top,Q in active:
            if b<top and bottom<t:
                separate(P,Q)
        active.append((r,b,t,P))
    print(len(boxes), "pieces,", len(seen), "distinct boundary marks")


def fit():
    # Use deviations of angles from 120 degrees. Use undirected endpoint
    # pairs to identify side indices, including reflected copies.
    I = sp.eye(6)
    maps = [p for seq in [list(range(6)),list(reversed(range(6)))]
            for i in range(6) for p in [seq[i:]+seq[:i]]]
    keys = [frozenset((i,(i+1)%6)) for i in range(6)]
    assert keys[0]=={0,1} and keys[-1]=={5,0}
    count = Counter()
    for q,r in product(maps,repeat=2):
        ang = {i:sp.zeros(1,6) for row in rows[2:] for i in row}
        side = {}
        lengths = []
        for face, registration in zip(rows[2:],(maps[0],q,r)):
            for site, index in zip(face,registration):
                ang[site] += I[index,:]
            for (a,b),pair in zip(edges(face),edges(registration)):
                L = I[keys.index(frozenset(pair)),:]
                if (b,a) in side:
                    lengths.append(L-side[b,a])
                side[a,b] = L
        assert len(lengths)==3
        for chain in [[(7,8),(8,9),(11,12),(4,5)],[(5,6),(6,7),(9,10),(10,11)]]:
            lengths.extend(side[x]-side[y] for x,y in zip(chain,chain[1:]))
        angles = [ang[i] for i in (4,6,8,10,16)] + [sp.ones(1,6), ang[7]-ang[11],
                                                     ang[5]+ang[7], ang[9]+ang[7]]
        A = sp.Matrix.vstack(*angles).nullspace()
        L = sp.Matrix.vstack(*lengths).nullspace()
        regular = {i for i in range(6) if all(v[i]==0 for v in A)}
        same = {i for i in range(6) if all(v[i]==v[0] for v in L)}
        assert {1,5} <= regular and 1 in same and all(v[4]==v[5] for v in L)
        if 3 in regular and all(v[2]==v[3] for v in L):
            count["paired"] += 1
        elif len(same|{2})==6 and len(regular|{2,3})==6:
            count["missing 2"] += 1
        elif len(same|{3})==6 and len(regular|{3,4})==6:
            count["missing 3"] += 1
        else:
            assert 3 in regular and all(v[2]==v[4] for v in A) and len(same|{2})==6
            count["mirror"] += 1
            print("mirror registration",q,r)
    assert count=={"paired":128,"missing 2":11,"missing 3":4,"mirror":1}
    print(sp.__version__,dict(count))


if __name__=="__main__":
    geometry()
    fit()
