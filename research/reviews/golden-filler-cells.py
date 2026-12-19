"""Exact cyclotomic construction, plus drawing data on stdout."""
import json
from collections import Counter
from sage.all import CyclotomicField, QQ, matrix, vector, CDF

K = CyclotomicField(10)
w = K.gen()
r = 2*(w + w**-1)-1
assert r*r == 5
def det(x,y):
    return x.conjugate()*y-y.conjugate()*x

def cell(j):
    a = [K.zero()]
    lengths = [r if j==2 else K(2),1,(3-r)/2,1,1,1,1]
    for k,l in zip([i for i in range(8) if i!=j],lengths):
        a.append(a[-1]+w**k*l)
    assert a.pop()==0
    h = a[1]-1
    def pent(i):
        b = [h if i==0 else a[i]]
        d = a[(i+1)%7]-b[0]
        assert d*d.conjugate()==1
        for k in range(5):
            b.append(b[-1]+d*w**(-2*k))
        assert b.pop()==b[0]
        return b[::-1]
    t = a[2]+a[3]-h
    u = sum(pent(3)+pent(4))/5-h
    faces = [a,[h-x for x in a]]+[pent(i) for i in [0,1,3,6]]
    B = matrix(QQ,[list(t),list(u)]).transpose()
    assert B.rank()==2
    def mod(x):
        c = (B.transpose()*B).inverse()*B.transpose()*(vector(QQ,list(x)))
        return x-c[0].floor()*t-c[1].floor()*u
    edges = Counter()
    area = 0
    for i,f in enumerate(faces):
        if i<2:
            f = f[:1]+[h if i==0 else K.zero()]+f[1:]
        for x,y in zip(f,f[1:]+f[:1]):
            area += det(x,y)
            edges[mod(x),y-x] += 1
    assert area==2*det(t,u)
    for (x,d),n in edges.items():
        assert edges[mod(x+d),-d]==n
    def xy(x):
        z = CDF(x)
        return [float(z.real()),float(z.imag())]
    return dict(id=f'golden-filler-{j}',basis=[xy(t),xy(u)],faces=[list(map(xy,f)) for f in faces],kinds=[1,1,0,0,0,0])

print(json.dumps([cell(j) for j in (2,3)],indent=2))
