"""Recompute the finite pilot's geometry and aliases from rational coordinates."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import json


def read(poly):
    return tuple(tuple(map(Q,x)) for x in poly)


def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def d(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))


def distance_matrix(p):
    def signature(r):
        return tuple(d(x,y) for x,y in product(r,r))
    return min(signature(r[i:]+r[:i]) for r in (p,p[::-1]) for i in range(len(r)))


def edges(p):
    return zip(p,p[1:]+p[:1])


def separate(p,q):
    return any(max(cross(a,b,x) for x in q)<=0 for a,b in edges(p))


def clockwise_gapless(polys,point):
    # For convex disjoint faces, each ray into a given face's CCW sector
    # is also the exit of a distinct face iff all neighbors close.
    rays={}
    contributors=0
    for p in polys:
        for i,(a,b) in enumerate(edges(p)):
            if a==point:
                u,v=b,p[i-1]
            elif point!=b and cross(a,b,point)==0 and d(a,point)+d(b,point)<d(a,b):
                u,v=b,a
            else:
                continue
            contributors += 1
            for z,k in ((u,1),(v,-1)):
                x,y=z[0]-point[0],z[1]-point[1]
                mag=abs(x)+abs(y)
                ray=x/mag,y/mag
                rays[ray]=rays.get(ray,0)+k
            break
    return contributors==3 and not any(rays.values())


def main():
    saved=json.loads(Path("research/certificates/staggered-seam-pilot-2026-12-18.json").read_text())
    unique={}
    count=0
    for row in saved["candidates"]:
        p,q=map(read,row["polygons"])
        assert (len(p),len(q))==(5,6)
        sig=distance_matrix(p)+distance_matrix(q)
        unique.setdefault(tuple(t/max(sig) for t in sig),[]).append(row["id"])
        for poly,ls in zip((p,q),row["lengths"]):
            assert all(d(a,b)==Q(l)**2 and 1<=Q(l)<=24 for (a,b),l in zip(edges(poly),ls))
        tiles=row["patches"][0]["placements"]
        polys=[read(t["polygon"]) for t in tiles]
        for face,t in zip(polys,tiles):
            assert all(cross(a,b,x)>0 for a,b in edges(face) for x in face if x not in (a,b))
            assert distance_matrix(face)==distance_matrix((p,q)[t["tile"]])
        assert all(separate(x,y) or separate(y,x) for x,y in combinations(polys,2))
        d0=Q(row["offset"])
        assert 0<d0<p[1][0]<d0+q[1][0]
        joints=[(d0,0),p[1]]
        if len(tiles)==6:
            joints.extend((polys[1][2],polys[0][2]))
            count+=1
        assert all(clockwise_gapless(polys,pt) for pt in joints)
    print(len(saved["candidates"]),count,len(unique),[r for r in unique.values() if len(r)>1])
    assert (len(saved["candidates"]),count,len(unique))==(24,8,21)


if __name__=="__main__":
    main()
