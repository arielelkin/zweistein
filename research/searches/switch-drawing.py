"""Generate and check the exact atlas window of the five-piece Hat dissection."""
from collections import defaultdict, deque
from itertools import product
from pathlib import Path
import json
import runpy
import sys

loc=Path(__file__).resolve().parent
cert=loc.parent/'certificates'/'switch-drawing.json'
points=[(0,0),(-1,-1),(1,-3),(3,-3),(5,-3),(5,-1),(7,-2),
        (8,-1),(6,1),(4,1),(3,3),(1,4),(1,2),(-1,2),(2,-1),(3,0),(4,0)]
pieces=[[0,1,2,3,14],[13,0,14,15,12],[7,8,9,16,5,6],
        [11,12,15,16,9,10],[5,16,15,14,3,4]]


def turn(p,k,mirror):
    u,v=p
    if mirror:u,v=u+v,-v
    for _ in range(k):u,v=-v,u+v
    return u,v


def place(p,pose,scale=1):
    x,y,k,m=pose
    u,v=turn(p,k,m)
    return u+scale*x,v+scale*y


def pose_list(level):
    """Transport the marked vertices of the standard H substitution patch."""
    h=runpy.run_path(str(loc/'source-decoration-hat-patch.py'))
    hats=h['build'](level)
    around=defaultdict(list)
    oriented=[]
    for i,(_,mirror,poly) in enumerate(hats):
        poly.insert(3,tuple(x/2 for x in h['padd'](poly[2],poly[3])))
        delta=tuple(x*2 for x in h['psub'](poly[1],poly[0]))
        k,=[j for j in range(6) if h['hexPt'](*turn(points[1],j,mirror))==delta]
        oriented.append((k,int(mirror)))
        for j,p in enumerate(poly):around[p].append((i,j))
    # One period of the substitution is not assumed. Use exact equalities
    # at all shared vertices, including the midpoint on the long side.
    todo=deque([(0,0,(0,0))])
    known={}
    poses={}
    while todo:
        i,j,(u,v)=todo.popleft()
        k,m=oriented[i]
        a,b=turn(points[j],k,m)
        here=[u-a,v-b,k,m]
        if i in poses:
            assert poses[i]==here
            continue
        poses[i]=here
        for e,p in enumerate(hats[i][2]):
            new=place(points[e],here)
            if p in known:assert known[p]==new
            else:
                known[p]=new
                for ii,jj in around[p]:todo.append((ii,jj,new))
    assert len(poses)==len(hats) and len(known)==len(set(known.values()))
    return [poses[i] for i in range(len(hats))]


def atoms():
    """Atomic triangles of the triangular lattice cut by all three medians."""
    out=set()
    for i,j,sign in product(range(-4,11),range(-6,7),(-1,1)):
        tri=[(i,j),(i+sign,j),(i,j+sign)]
        for a,b in product(tri,repeat=2):
            if a==b:continue
            # 18 times the centroid of [a,midpoint(a,b),centroid(tri)].
            p=tuple(9*x+3*y+2*sum(v[d] for v in tri)
                    for d,(x,y) in enumerate(zip(a,b)))
            assert p not in out
            out.add(p)
    covered=set()
    for row in pieces:
        vs=[points[k] for k in row]
        edges=list(zip(vs,vs[1:]+vs[:1]))
        area=sum(x*t-y*s for (x,y),(s,t) in edges)
        assert area>0
        for (x,y),(s,t) in edges:
            assert (s-x)**2+(s-x)*(t-y)+(t-y)**2 in (1,3,4)
        sub={(u,v) for u,v in out if all((s-x)*(v-18*y)>(t-y)*(u-18*x)
                                          for (x,y),(s,t) in edges)}
        assert len(sub)==6*area and covered.isdisjoint(sub)
        covered.update(sub)
    return covered


def main():
    level=3
    poses=pose_list(level)
    base=atoms()
    seen=set()
    for pose in poses:
        for p in base:
            q=place(p,pose,18)
            assert q not in seen
            seen.add(q)
    print(level,len(poses),sum(p[-1] for p in poses),len(seen))
    data=dict(level=level,points=[list(p) for p in points],
              pieces=pieces,poses=poses)
    if '--write' in sys.argv:
        cert.write_text(json.dumps(data,separators=(',',':'))+'\n')
    assert json.loads(cert.read_text())==data


if __name__=='__main__':main()
