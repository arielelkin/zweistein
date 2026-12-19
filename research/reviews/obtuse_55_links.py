"""Reconstruct row 55 quotient vertices by identifying opposite endpoints."""
from base64 import b64decode
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"searches"))
import obtuse_55_dimer as d

for code in d.CODES:
    hands, raw = code.split(".")
    sides = []
    for i, sign in enumerate(hands):
        k, start = (5,0) if 2*i<len(hands) else (7,5)
        cycle = list(range(k)) if sign=="+" else [0,*range(k-1,0,-1)]
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            e = a if (a+1)%k==b else b
            sides.append(((i,a+start),(i,b+start),start+e in (7,9,11)))
    V = [{a} for a,b,c in sides]
    F = [{i} for i in range(len(hands))]
    def merge(L,a,b):
        x,y = (next(w for w in L if u in w) for u in (a,b))
        if x!=y:
            x.update(y)
            L.remove(y)
    mate = b64decode(raw)
    assert len(mate)==len(sides)
    for i,j in enumerate(mate):
        a,b,c = sides[i]
        u,v,w = sides[j]
        assert c==w and i!=j and mate[j]==i
        merge(V,a,v)
        merge(V,b,u)
        merge(F,a[0],u[0])
    assert len(F)==1 and all(len(w)==3 for w in V)
    assert sorted({tuple(sorted(x for i,x in w)) for w in V})==d.links(code)
print("Six oriented gluings agree")
