"""Exact rectangular repeat for one regular and one equilateral pentagon."""
from pathlib import Path
import json
import sys
from sage.all import AA, QQbar, QQ

# Real and complex algebraic numbers. Use only finite sums, products and
# the positive square root except in the atlas output.
phi=(1+AA(5).sqrt())/2
u=QQbar.zeta(10)**3
c=-AA(1)/2-u.real()
z=QQbar(c)+QQbar.zeta(4)*QQbar((1-c*c).sqrt())
assert -1<c<0 and c>u.real()
q=[QQbar(0)]
for v in [u.conjugate(),z.conjugate(),1,z,u]:q.append(q[-1]+v)
assert q.pop()==0
p=[q[1]]
for k in range(1,6):p.append(p[-1]+QQbar.zeta(5)**k)
assert p.pop()==q[1]
o=q[1]+q[2]
faces=[q,p,[o-x for x in q],[o-x for x in p]]
a=QQbar(phi)
b=faces[1][1]-faces[3][2]
assert b.real()==0 and b.imag()>0
def det(x,y):return (x.conjugate()*y).imag()
for f in faces:
    for i,x in enumerate(f):
        y=f[(i+1)%5]
        assert (y-x)*(y-x).conjugate()==1
        assert all(det(y-x,w-x)>0 for w in f if w!=x and w!=y)
assert sum(det(x,y) for f in faces for x,y in zip(f,f[1:]+f[:1]))==2*det(a,b)
match=[(0,5,0,0),(1,11,0,0),(2,19,0,0),(3,13,1,0),(4,8,1,0),
       (6,16,0,1),(7,17,-1,1),(9,12,0,0),(10,15,0,0),(14,18,-1,0)]
assert sorted(i for edge in match for i in edge[:2])==list(range(20))
def edge(i):
    f=faces[i//5]
    return f[i%5],f[(i+1)%5]
for i,j,h,k in match:
    x,y=edge(i)
    v,w=edge(j)
    assert x==w+a*h+b*k and y==v+a*h+b*k

def xy(z):
    return [float(z.real()),float(z.imag())]
atlas=dict(id='regular-needle-pair',name='A regular pentagon and a 36° tip',
    group='Two pentagons',basis=[xy(a),xy(b)],
    faces=[[xy(z) for z in f] for f in faces],kinds=[0,1,0,1],
    doc='research/lemmas/regular-needle.md',
    details='The two pentagons have the same side length. Three regular corners and the narrow tip fill a complete turn.')
dest=Path(__file__).resolve().parents[1]/'certificates'/'regular-needle.json'
if '--write' in sys.argv:dest.write_text(json.dumps(atlas,indent=2,ensure_ascii=False)+'\n')
assert json.loads(dest.read_text())==atlas
print('20 sides, 10 pairs, four unit-side pentagons, one rectangular cell')
