"""Independent check for quarter-notch.md using half-angle products and narrow gaps."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
import json
from pathlib import Path
from fractions import Fraction
from math import isqrt

V = ((0,0),(225,300),(-75,525),(-375,300),(-600,600),
     (-951,132),(-75,-525),(225,-300),(-250,0),(-375,-300))
P, R, Q = ((0,1,2,3,8), (0,7,6,9,8), (4,3,8,9,5))
def sides(f): return zip(f,f[1:]+f[:1])
def sub(a,b): return a[0]-b[0], a[1]-b[1]
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def parts(v): return [tuple(v[i] for i in row) for row in (P,R,Q)]
def clash(f,g):
    for a,b in list(sides(f))+list(sides(g)):
        w = sub(b,a)
        p,q = [[cross(w,x) for x in h] for h in (f,g)]
        if min(p)>=max(q) or min(q)>=max(p):
            return False
    return True
def overlaps(s,t):
    return any(clash(f,g) for f in parts(s) for g in parts(t))
def put(v,h,k,t):
    out=[]
    for x,y in v:
        y*=h
        for _ in range(k):
            x,y=-y,x
        out.append((x+t[0],y+t[1]))
    return tuple(out)
def ray(a):
    s=Fraction(norm(a))
    d=Fraction(isqrt(s.numerator),isqrt(s.denominator))
    assert d*d==s and d>0
    return a[0]/d,a[1]/d
def fits(center,a,b):
    for j in (1,2,4,5,6,7):
        d,e=(ray(sub(V[i],V[j])) for i in (j-1,(j+1)%8))
        assert dot(d,e)<Fraction(1,2) and cross(d,e)<0
        if dot(d,e)!=dot(a,b): continue
        for x,y in ((a,b),(b,a)):
            assert abs(cross(d,e))==abs(cross(x,y))
            def place(z):
                r=sub(z,V[j])
                u=dot(r,d)
                w=cross(d,r)*cross(x,y)/cross(d,e)
                return center[0]+u*x[0]-w*x[1],center[1]+u*x[1]+w*x[0]
            yield j,tuple(map(place,V))

def narrow(seq,center):
    # Collect rays and the inward tangent half-planes for every incident face.
    cones=[]
    rays=set()
    for v in seq:
        for f in parts(v):
            lines=[]
            sign=1 if cross(sub(f[1],f[0]),sub(f[2],f[0]))>0 else -1
            for x,y in sides(f):
                if cross(sub(x,center),sub(y,center))==0 and dot(sub(x,center),sub(y,center))<=0:
                    lines.append(sub(y,x) if sign>0 else sub(x,y))
                    rays.update(ray(sub(z,center)) for z in (x,y) if z!=center)
            if lines:cones.append(lines)
    for a,b in combinations(sorted(rays),2):
        if cross(a,b)<0:a,b=b,a
        if cross(a,b)<=0 or dot(a,b)<=Fraction(-1,2):continue
        if any(cross(a,c)>0 and cross(c,b)>0 for c in rays):continue
        m=a[0]+b[0],a[1]+b[1]
        if all(any(cross(d,m)<0 for d in cone) for cone in cones):yield a,b

def check(seq,depth):
    choices=[]
    for center in sorted({p for v in seq for p in v[:8]}):
        if len(seq)==2 and center!=seq[1][9]:continue
        for a,b in narrow(seq,center):
            opts=[u for j,u in fits(center,a,b) if not any(overlaps(u,s) for s in seq)]
            if not opts:return 1
            choices.append(opts)
    assert choices and depth
    return 1+sum(check(seq+[u],depth-1) for u in min(choices,key=len))


def angles():
    p,r,q=parts(V)
    assert r==tuple((x,-y) for x,y in p)
    assert not any(clash(f,g) for f,g in combinations((p,r,q),2))
    assert ray(sub(V[9],V[5]))==ray(sub(V[6],V[9]))
    assert [i for i in range(8) if cross(sub(V[i-1 if i else 7],V[i]),
                                         sub(V[(i+1)%8],V[i]))>=0]==[0,3]
    factors=[]
    for f,lengths in ((p,[375,375,375,325,250]),(q,[375,325,325,720,585])):
        for i,(x,y) in enumerate(sides(f)):
            a,b=sub(f[i-1],x),sub(y,x)
            assert all(cross(b,sub(t,x))*cross(b,a)>0 for t in f if t not in (x,y))
            assert norm(b)==lengths[i]**2
            m=lengths[i]*lengths[i-1]
            assert 2*dot(a,b)<m
            factors.append((m+dot(a,b),abs(cross(a,b))))
    half,full=[],[]
    for n in range(2,6):
        for row in combinations_with_replacement(range(10),n):
            x,y=1,0
            for i in row:
                a,b=factors[i]
                x,y=x*a-y*b,x*b+y*a
            word=''.join(map(str,row))
            if x==0 and y>0: half.append(word)
            if y==0 and x<0: full.append(word)
    assert half=='11 19 25 38 99'.split()
    assert full==('002 136 369 447 1111 1119 1125 1138 1199 1259 1389 '
                  '1999 2255 2358 2599 3388 3899 5788 9999').split()
    print('half-angle counts',len(half),len(full))

def successor(v,hand):
    return put(v,hand,3,V[2])

def arrows():
    nodes=[]
    attachments=set()
    for j,u in fits(V[0],ray(V[7]),ray(V[1])):
        assert not overlaps(V,u)
        if j==6:
            nodes.append(check([V,u],3))
        else:
            assert j==2
            attachments.update(h for h in (1,-1) if successor(u,h)==V)
    assert sorted(nodes)==[6,7] and attachments=={-1,1}
    for h in (1,-1):
        assert overlaps(V,successor(successor(V,h),-1))
    print('independent narrow-gap trees',nodes)

def square():
    cells=[V]
    for _ in range(3):cells.append(successor(cells[-1],1))
    assert successor(cells[-1],1)==V
    assert [v[5] for v in cells]==[(-951,132),(57,1476),(1401,468),(393,-876)]
    L=1680
    def xy(z):
        a,b=sub(z,V[5])
        x,y=3*a+4*b,4*a-3*b
        assert x%5==y%5==0
        assert 0<=x<=5*L and 0<=y<=5*L
        return x//5,y//5
    faces=[tuple(map(xy,f)) for v in cells for f in parts(v)]
    assert not any(clash(f,g) for f,g in combinations(faces,2))
    assert sum(abs(sum(cross(a,b) for a,b in sides(f))) for f in faces)==2*L**2
    edges=Counter(tuple(sorted(edge)) for f in faces for edge in sides(f))
    for k in range(4):
        for a,b in ((0,585),(585,960),(960,L)):
            def point(t):return ((t,0),(L,t),(L-t,L),(0,L-t))[k]
            assert edges.pop(tuple(sorted((point(a),point(b)))))==1
    assert len(edges)==24 and set(edges.values())=={2}
    path=Path(__file__).resolve().parents[1]/'certificates'/'quarter-notch.json'
    single,double=json.loads(path.read_text())
    assert single['basis']==[[L,0],[0,L]] and double['basis']==[[L,L],[-L,L]]
    mirrored=[tuple((2*L-x,y) for x,y in f) for f in faces]
    for data,expected in ((single,faces),(double,faces+mirrored)):
        assert data['kinds']==[0,0,1]*(len(expected)//3)
        assert len(data['faces'])==len(expected)
        for f,g in zip(data['faces'],expected):
            assert len(f)==5
            assert {tuple(x) for x in f}==set(g)
            assert all(cross(sub(y,x),sub(z,x))>0 for x,y in sides(f)
                       for z in f if z not in (x,y))
    # Compare physical seams with each of four adjacent squares.
    def exposed(group):
        counts=Counter(tuple(sorted(e)) for f in group for e in sides(f))
        return {e for e,n in counts.items() if n==1}
    for dx,dy in ((0,0),(-2*L,0),(-L,L),(-L,-L)):
        neighbor=[tuple((x+dx,y+dy) for x,y in f) for f in mirrored]
        assert len(exposed(neighbor)&exposed(faces))==3
    print('square and both drawings passed')

if __name__=='__main__':
    angles()
    arrows()
    square()
