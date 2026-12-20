"""Exact check of the two-pentagon square and the excluded notch attachments."""
from fractions import Fraction
from functools import cache,cmp_to_key
from itertools import combinations_with_replacement,combinations
from math import isqrt
import json

v=((0,0),(225,300),(-75,525),(-375,300),(-600,600),(-951,132),
   (-75,-525),(225,-300),(-250,0),(-375,-300))
# Boundary of the three-tile cluster uses vertices 0 through 7.
rows=((0,1,2,3,8),(0,8,9,6,7),(8,3,4,5,9))
root=((1,0),1,(0,0))

def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def conj(a,h=-1):return a[0],a[1]*h
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(a):return dot(a,a)

def unit(a):
    r=norm(a)
    k=Fraction(isqrt(r.numerator),isqrt(r.denominator))
    assert k>0 and k*k==r
    return a[0]/k,a[1]/k

def place(p,x):
    z,h,t=p
    return add(t,mul(z,conj(x,h)))

def compose(p,q):
    z,h,t=p
    return mul(z,conj(q[0],h)),h*q[1],place(p,q[2])

def fit(point,ray,i,h):
    d=conj(sub(v[(i+h)%8],v[i]),h)
    z=mul(unit(ray),conj(unit(d)))
    return z,h,sub(point,mul(z,conj(v[i],h)))

@cache
def parts(p):
    z,h,t=p
    assert norm(z)==1 and h in (1,-1)
    return tuple(tuple(place(p,v[i]) for i in row[::h]) for row in rows)

def area2(face):return sum(det(face[i-1],a) for i,a in enumerate(face))

def separated(A,B):
    return any(all(det(sub(a,A[i-1]),sub(b,a))<=0 for b in B)
               for i,a in enumerate(A))

def overlap(A,B):return not (separated(A,B) or separated(B,A))

@cache
def clash(p,q):return any(overlap(a,b) for a in parts(p) for b in parts(q))

def geometry():
    faces=parts(root)
    for f in faces:
        assert all(det(sub(f[i-1],f[i-2]),sub(f[i],f[i-1]))>0 for i in range(5))
        assert all(det(sub(f[i],f[i-1]),sub(x,f[i]))>=0 for i in range(5) for x in f)
    assert not any(overlap(a,b) for a,b in combinations(faces,2))
    assert sum(map(area2,faces))==area2(v[:8])
    assert sub(v[6],v[5])==tuple(1095*z for z in unit(sub(v[9],v[5])))
    assert norm(sub(v[9],v[6]))==375**2
    p=faces[0]
    q=tuple(v[i] for i in (4,3,8,9,5))
    assert [norm(sub(f[(i+1)%5],f[i])) for f in (p,q) for i in range(5)]==[
        x*x for x in (375,375,375,325,250,375,325,325,720,585)]
    return p,q

def lower(ray):return ray[1]<0 or (ray[1]==0 and ray[0]<0)

def angles():
    # Integer multiples of the actual unit vectors suffice to count turns.
    a=[]
    for f in geometry():
        for i,u in enumerate(f):
            x,y=sub(f[i-1],u),sub(f[(i+1)%5],u)
            a.append((dot(x,y),abs(det(x,y))))
    assert all(y>0 and y>x for x,y in a)
    out=[set(),set(),set()]
    for n in range(2,8):
        for t in combinations_with_replacement(range(10),n):
            z=(1,0)
            k=0
            for i in t:
                w=mul(z,a[i])
                k+=lower(z)!=lower(w)
                z=w
            if z[1]==0 and k in (1,2):out[k].add(''.join(map(str,t)))
    assert out[1]==set('11 19 25 38 99'.split())
    assert out[2]==set(('002 136 369 447 1111 1119 1125 1138 1199 1259 1389 '
                        '1999 2255 2358 2599 3388 3899 5788 9999').split())
    print('half',sorted(out[1]),'full',sorted(out[2]))

def compare(a,b):
    if lower(a)!=lower(b):return int(lower(a))-int(lower(b))
    d=det(a,b)
    return int(d<0)-int(d>0)

def sector(face,x):
    for i,u in enumerate(face):
        if u==x:return sub(face[(i+1)%5],x),sub(face[i-1],x)
    for i,u in enumerate(face):
        a,b=sub(face[i-1],x),sub(u,x)
        if det(a,b)==0 and dot(a,b)<0:return b,a
    return None

def gaps(tiles):
    faces=[f for p in tiles for f in parts(p)]
    points=sorted({x for f in faces for x in f})
    for x in points:
        arcs=[s for f in faces if (s:=sector(f,x))]
        arcs.sort(key=lambda t:cmp_to_key(compare)(t[0]))
        for i,(_,a) in enumerate(arcs):
            b=arcs[(i+1)%len(arcs)][0]
            if det(a,b)>0:yield x,a

def options(tiles,x,a):
    for i in (1,2,4,5,6,7):
        for h in (1,-1):
            p=fit(x,a,i,h)
            if all(not clash(p,q) for q in tiles):yield p

def exclude(tiles,n):
    # Find an uncovered sector of width below pi. A new copy at its
    # clockwise boundary must have a convex corner there.
    best=None
    for x,a in gaps(tiles):
        candidates=list(options(tiles,x,a))
        if not candidates:return 1
        if best is None or len(candidates)<len(best):best=candidates
    assert best is not None and n>0
    return 1+sum(exclude(tiles+(p,),n-1) for p in best)

def unobstructed():
    for h in (1,-1):
        p=fit(v[0],sub(v[7],v[0]),6,h)
        assert not clash(root,p)
        print('elbow 6',h,'refuted nodes',exclude((root,p),3))
    # A host at corner 2 has notch 0 there, facing the donor wedge.
    successors=[fit(v[2],sub(v[1],v[2]),0,h) for h in (1,-1)]
    assert successors==[((0,-1),h,(-75,525)) for h in (1,-1)]
    assert all(not clash(root,p) for p in successors)
    for p in successors:assert clash(root,compose(successors[1],p))
    return successors[0]

def square():
    rot=unobstructed()
    copies=[root]
    for _ in range(3):copies.append(compose(copies[-1],rot))
    assert compose(copies[-1],rot)==root
    faces=[f for p in copies for f in parts(p)]
    corners=tuple(place(p,v[5]) for p in copies)
    for i,x in enumerate(corners):
        a,b=sub(corners[(i+1)%4],x),sub(corners[i-1],x)
        assert norm(a)==1680**2 and dot(a,b)==0 and det(a,b)<0
        assert all(det(a,sub(t,x))<=0 for f in faces for t in f)
        points=sorted({dot(a,sub(t,x))//1680 for f in faces for t in f if det(a,sub(t,x))==0})
        assert points==[0,585,960,1680]
    assert sum(map(area2,faces))==-area2(corners)
    assert not any(overlap(a,b) for a,b in combinations(faces,2))
    print('square',corners)
    return corners,faces


def atlas(corners,faces):
    def xy(x):
        d=sub(x,corners[0])
        a,b=dot(d,(3,4)),dot(d,(4,-3))
        assert not a%5 and not b%5
        return int(a//5),int(b//5)
    L=1680
    assert list(map(xy,corners))==[(0,0),(L,0),(L,L),(0,L)]
    unitcell=[[xy(x) for x in reversed(f)] for f in faces]
    neighbor=[[(2*L-a,b) for a,b in reversed(f)] for f in unitcell]
    assert all(area2(f)>0 for f in unitcell+neighbor)
    # Opposite oriented sides agree exactly except along the outer square.
    edges={(f[i-1],x) for f in unitcell for i,x in enumerate(f)}
    assert len(edges)==60
    exposed={(x,y) for x,y in edges if (y,x) not in edges}
    assert len(exposed)==12
    assert all(any(a==b and a in (0,L) for a,b in zip(x,y)) for x,y in exposed)
    # Exact check of the two-cell checkerboard on its translation lattice.
    def key(x,y):
        a,b=x
        return (a%L,b%L,(a//L+b//L)%2,sub(y,x))
    keys={key(f[i-1],x) for f in unitcell+neighbor for i,x in enumerate(f)}
    assert len(keys)==120
    assert all(key(x,f[i-1]) in keys for f in unitcell+neighbor for i,x in enumerate(f))
    out=[]
    for j in (0,1):
        out.append(dict(id=['quarter-notch-square','quarter-notch-checkerboard'][j],
            name=['One square of twelve pentagons','Mirrored squares of pentagons'][j],
            group='Forced squares',doc='research/lemmas/quarter-notch.md',
            basis=[[(L,0),(0,L)],[(L,L),(-L,L)]][j],
            kinds=[0,0,1]*4*(1+j),faces=[unitcell,unitcell+neighbor][j],
            details=['Repeating the same square gives the minimum of twelve tiles with partial contacts.',
                     'Alternating the two mirror images gives the minimum of twenty-four tiles with whole edges.'][j]))
    return out

if __name__=='__main__':
    from pathlib import Path
    import sys
    angles()
    data=atlas(*square())
    path=Path(__file__).resolve().parents[1]/'certificates/quarter-notch.json'
    if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
    assert json.loads(path.read_text())==json.loads(json.dumps(data))
    print('both cells verified')
