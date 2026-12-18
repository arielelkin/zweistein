"""Exact periodic equilateral motifs. Floating values are used only for display."""
from base64 import b64decode
from cmath import exp
import json
from math import cos,pi,asin,sqrt
from pathlib import Path
import sys
from sage.all import CyclotomicField,PolynomialRing,QQ
from obtuse_three_197 import catalog

ROOT=Path(__file__).resolve().parents[2]
CODE='++++.BgsVDhEMABcQExYBBRIDFAgEDQkPAgoH'
# Turns in units of (60 degrees, alpha).
TURNS=[[(1,1),(0,3),(0,3),(1,1),(4,-8)],
       [(2,-4),(0,3),(3,-6),(-1,5),(-1,5),(3,-6),(0,3)]]
BETA_P=[(2,-2),(1,0),(1,1),(1,1),(1,0)]
BETA={
    4: ([(1,1),(1,-2),(1,0),(0,3),(1,0),(1,-1),(1,-1)],
        '+++-.EgcKFg0UCwERDwIGEwQVCRcIAAwFDgMQ'),
    6: ([(1,1),(0,1),(1,0),(1,0),(1,0),(1,-2),(1,0)],
        '++++++.CwUPGh4BChYhEAYAHRMXAgkgGA0jGwcOEh8DFSIMBBkRCBwU'),
    8: ([(2,-2),(1,0),(0,1),(1,0),(1,1),(1,-1),(0,1)],
        '++--++--.JBAqKBYmFCANGC0bGQgfKwEjLx0GJQQnCQwhCywTLg4HGikRABUFFwMiAg8cCh4S')
}
K=CyclotomicField(6)
w=K.gen()
R=PolynomialRing(K,'x')
x=R.gen()
p=w*x**8+x**7+x**4+x+1/w
q=x**10/w+w**2*x**7+x**6/w**2+x**5+w**2*x**4+x**3/w**2+w
r=x**6+w*x**4-x**3+x**2/w+1
assert p==w*(x-w)*(x+1)*r
assert q*w*w==p*(x-1)*(x+w)
assert r.is_irreducible()
beta_poly=x**2-(2*w-1)*x/3-1
assert beta_poly.is_irreducible()


def bar(a):
    F=a.parent()
    z=F.gen()
    return sum((c.conjugate()*z**(-i) for i,c in enumerate(a.list())),F.zero())


def wedge(a,b):
    # 2i times signed area of the parallelogram.
    return bar(a)*b-a*bar(b)


def display(beta):
    l,h=pi/9,pi/6
    for _ in range(60):
        a=(l+h)/2
        if 1+2*cos(3*a)+2*cos(4*a+pi/3)>0:
            l=a
        else:
            h=a
    if beta:
        a=asin(1/(2*sqrt(3)))
    def xy(v):
        u=sum((float(c[0])+float(c[1])*exp(1j*pi/3))*exp(1j*i*a)
              for i,c in enumerate(v.list()))
        return [u.real,u.imag]
    return xy


def motif(beta=0):
    F=R.quotient(beta_poly if beta else r,'z')
    z=F.gen()
    turns_by_kind,code=([BETA_P,BETA[beta][0]],BETA[beta][1]) if beta else (TURNS,CODE)
    raw=[]
    for turns in turns_by_kind:
        assert tuple(map(sum,zip(*turns)))==(6,0)
        polygon=[]
        u=F.one()
        y=F.zero()
        for i,(c,d) in enumerate(turns):
            if i:
                u*=F(w**c)*z**d
            assert u*bar(u)==1
            polygon.append(y)
            y+=u
        assert not y
        raw.append(polygon)
    hands,blob=code.split('.')
    m=len(hands)//2
    fg=[0]*m+[1]*m
    turns=[]
    polygons=[]
    for k,h in zip(fg,hands,strict=True):
        v=raw[k]
        f=turns_by_kind[k]
        assert h in '+-'
        polygons.append(v if h=='+' else [bar(v[-i]) for i in range(len(v))])
        turns.append(f if h=='+' else f[:1]+f[:0:-1])
    sides=[(i,j) for i,k in enumerate(fg) for j in range(len(raw[k]))]
    mate={s:sides[t] for s,t in zip(sides,b64decode(blob,validate=True),strict=True)}
    def nxt(s):
        i,j=s
        return i,(j+1)%len(raw[fg[i]])
    for s,t in mate.items():
        assert t!=s and mate[t]==s
        a=nxt(t)
        b=nxt(mate[a])
        assert nxt(mate[b])==s and len({s,a,b})==3
        assert tuple(map(sum,zip(*(turns[i][j] for i,j in (s,a,b)))))==(3,0)
    faces={0:polygons[0]}
    for _ in fg:
        for s,t in mate.items():
            i,j=s
            k,l=t
            if i not in faces or k in faces:
                continue
            p=faces[i][j]
            q=faces[i][nxt(s)[1]]
            v=polygons[k]
            e=v[nxt(t)[1]]
            rot=(q-p)/(v[l]-e)
            assert rot*bar(rot)==1
            faces[k]=[p+rot*(x-e) for x in v]
    rings=[faces[i] for i in range(len(fg))]
    offsets=[]
    for s,t in mate.items():
        i,j=s
        k,l=t
        v=faces[i][j]-faces[k][nxt(t)[1]]
        assert v==faces[i][nxt(s)[1]]-faces[k][l]
        offsets.append(v)
    total=sum(wedge(p[j-1],v) for p in rings for j,v in enumerate(p))/2
    assert total
    a,b=next((x,y) for x in offsets for y in offsets if wedge(x,y)==total)
    for v in offsets:
        for c in (wedge(v,b)/total,wedge(a,v)/total):
            assert c==F(QQ(c[0])) and QQ(c[0]).denominator()==1
    xy=display(beta)
    if beta:
        return dict(id=f'unit-projection-beta-{beta}',name=f'Equilateral pair · Cell of {beta}',
                    group='Obtuse pentagon and heptagon',doc='research/lemmas/unit-projection.md',
                    details=f'The pentagon has two 120° angles and a reflection axis. Three distinct heptagons pair with this pentagon. This example repeats with {beta} tiles per cell.',
                    basis=[xy(a),xy(b)],kinds=fg,faces=[list(map(xy,p)) for p in rings])
    return dict(id='unit-projection-four',name='Equilateral pair · Four tiles',
                group='Obtuse pentagon and heptagon',doc='research/lemmas/unit-projection.md',
                details='Both polygons have unit sides and a reflection axis. A single angle near 22.7008° determines both shapes. Each lattice cell contains two pentagons and two heptagons.',
                basis=[xy(a),xy(b)],kinds=fg,faces=[list(map(xy,p)) for p in rings])


if __name__=='__main__':
    for name,data in [('motif',[motif()]),('beta',[motif(i) for i in BETA])]:
        target=ROOT/f'research/certificates/unit-projection-{name}.json'
        if '--write' in sys.argv:
            target.write_text(json.dumps(data,indent=2)+'\n')
        assert data==json.loads(target.read_text())
        if '--catalog' in sys.argv:
            for d in data:
                catalog(d)
        print(name,'exact closures, links, offsets and lattice checked')
