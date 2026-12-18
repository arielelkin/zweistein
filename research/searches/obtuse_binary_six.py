"""Exact six-face cell for a binary equilateral pentagon and heptagon."""
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import AA, NumberField, PolynomialRing, QQ

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / 'research/certificates/obtuse-binary-six.json'
x = PolynomialRing(QQ,'x').gen()
K = NumberField(x**4-QQ(3)/4,'s',embedding=(AA(3).sqrt()/2).sqrt())
s = K.gen()
emb = K.hom([(AA(3).sqrt()/2).sqrt()],AA)
sqrt3 = 2*s*s
zero = K.zero(),K.zero()
one = K.one(),K.zero()


def add(u,v):
    return u[0]+v[0],u[1]+v[1]


def sub(u,v):
    return u[0]-v[0],u[1]-v[1]


def scale(u,r):
    return u[0]*r,u[1]*r


def mul(u,v):
    return u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]


def bar(u):
    return u[0],-u[1]


def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]


def xy(u):
    return [float(emb(t)) for t in u]


def polygon(angles,lengths):
    z,u=zero,one
    result=[]
    for a,r in zip(angles,lengths,strict=True):
        assert emb(a[0])<0<emb(a[1]) and mul(a,bar(a))==one and emb(r)>0
        u=mul(u,scale(bar(a),-1))
        result.append(z)
        z=add(z,scale(u,r))
    assert z==zero and u==one and len(set(result))==len(result)
    for j,p in enumerate(result):
        q=result[j-1]
        for z in result:
            if z not in (p,q):
                assert emb(cross(sub(p,q),sub(z,q)))>0
    return result


def build():
    b=((1-sqrt3)/2,s)
    a=mul((-sqrt3/2,-K(1)/2),bar(b))
    r=(2*a[1]-1)/sqrt3
    assert 0<emb(r)<1
    t=(-K(1)/2,sqrt3/2)
    u=(-sqrt3/2,K(1)/2)
    angles=[[a,t,a,b,b],[a,bar(mul(a,a)),a,t,u,u,t]]
    protos=[polygon(angles[0],[1]*5),polygon(angles[1],[1,1,r,r,1,r,r])]
    raw=[protos[i//3] for i in range(6)]
    links={}
    def pair(i,j,k,l):
        assert (i,j) not in links and (k,l) not in links and (i,j)!=(k,l)
        links[i,j]=(k,l)
        links[k,l]=(i,j)
    for i in range(3):
        j=(i+1)%3
        pair(i,0,j,1)
        pair(i,2,3+i,0)
        pair(j,3,3+i,4)
        pair(i,4,3+j,1)
        pair(3+i,2,3+j,3)
        pair(3+i,5,3+j,6)
    assert len(links)==36
    for start in links:
        seen=set()
        z=one
        i,j=start
        for _ in range(3):
            seen.add((i,j))
            z=mul(z,angles[i//3][j])
            i,k=links[i,j]
            j=(k+1)%len(raw[i])
        assert (i,j)==start and len(seen)==3 and z==one
    faces={0:raw[0]}
    for _ in raw:
        for (i,j),(t,k) in links.items():
            if i not in faces or t in faces: continue
            p,q=faces[i][j],faces[i][(j+1)%len(raw[i])]
            a,b=raw[t][k],raw[t][(k+1)%len(raw[t])]
            d=sub(a,b)
            rot=scale(mul(sub(q,p),bar(d)),1/mul(d,bar(d))[0])
            assert mul(rot,bar(rot))==one
            faces[t]=[add(p,mul(rot,sub(x,b))) for x in raw[t]]
    assert len(faces)==6
    shifts=[]
    for (i,j),(t,k) in links.items():
        d=sub(faces[i][j],faces[t][(k+1)%len(raw[t])])
        assert d==sub(faces[i][(j+1)%len(raw[i])],faces[t][k])
        shifts.append(d)
    area=sum(cross(poly[j-1],z) for poly in faces.values() for j,z in enumerate(poly))/2
    assert emb(area)>0
    u,v=next((u,v) for u,v in product(shifts,repeat=2) if cross(u,v)==area)
    for d in shifts:
        for coeff in (cross(d,v)/area,cross(u,d)/area):
            assert coeff in QQ and QQ(coeff).denominator()==1
    return dict(id='obtuse-binary-six',name='Three pentagons at a vertex',
                group='Obtuse pentagons and heptagons',
                doc='research/lemmas/obtuse-binary-six.md',
                details='Two side lengths suffice. The unit edges of the heptagon force pentagons into trios. Every period cell has at least six tiles.',
                basis=[xy(u),xy(v)],kinds=[0,0,0,1,1,1],
                faces=[[xy(z) for z in faces[i]] for i in range(6)])


if __name__=='__main__':
    data=[build()]
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
    print('Exact six-face quotient and lattice verified')
