"""Independent integer boundary cancellation for the submitted four placements."""
import json
from collections import Counter
from pathlib import Path

p = Path(__file__).resolve().parents[1]/"certificates/opposite-cut-overlapping-lengths.json"
doc = json.loads(p.read_text())
assert doc["candidate"]["id"] == "opposite-cut-overlapping-lengths"
witness = doc["witness"]
assert witness["period_vectors"] == [[36,-20],[-13,15]]
assert witness["coordinate_scale"] == 1
assert doc["pruning"] == [[72,24],[48,0]]
D = 36*15-13*20


def canonical(a):
    x,y = a
    return ((15*x+13*y) % D,(20*x+36*y) % D)


def native(w,h):
    return [[3,0],[w,0],[w,h-6],[w-5,h],[0,h],[0,4]]


prototypes = [native(8,9),native(10,11)]
assert doc["candidate"]["polygons"] == prototypes
placements = witness["placements"]
assert [t["species"] for t in placements] == [0,0,1,1]
twice_area = 0
forward,reverse = Counter(), Counter()
for t,s in zip(placements,[1,-1,-1,1]):
    poly = t["polygon"]
    verts = prototypes[t["species"]]
    if s == -1:
        verts = verts[3:]+verts[:3]
    assert len(poly) == 6
    assert len({(x-s*u,y-s*v) for (x,y),(u,v) in zip(poly,verts)}) == 1
    for a,b in zip(poly,poly[1:]+poly[:1]):
        (x,y),(u,v) = a,b
        twice_area += x*v-y*u
        forward[(canonical(a),u-x,v-y)] += 1
        reverse[(canonical(b),x-u,y-v)] += 1
assert twice_area == 2*D
assert forward == reverse
print("covolume",D,"paired edges",sum(forward.values())//2)
