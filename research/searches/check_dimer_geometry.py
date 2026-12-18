"""Audit the saved drawings independently of dimer_inflation.py."""
import json
from pathlib import Path
from sage.all import AA, QuadraticField, vector
K=QuadraticField(3,'r',embedding=AA(3).sqrt())
r=K.gen()
def poly(z):
    return [vector(K,[(a+r*b)/2,(c+r*d)/2]) for a,b,c,d in z]

def cr(x,y):
    return x[0]*y[1]-x[1]*y[0]

def edges(p):
    return zip(p,p[1:]+p[:1])

def area2(p):
    return sum(cr(x,y) for x,y in edges(p))

def check(p):
    assert area2(p)>0
    assert all(cr(b-a,c-a)>0 for a,b in edges(p) for c in p if c!=a and c!=b)

def clipped(p,q):
    for a,b in edges(q):
        z=[]
        for x,y in edges(p):
            s=cr(b-a,x-a)
            t=cr(b-a,y-a)
            if s>=0: z.append(x)
            if s*t<0: z.append(x+s/(s-t)*(y-x))
        p=z
    return area2(p)

def signature(p):
    n=len(p)
    return min(tuple((p[(i+t*j)%n]-p[(i+t*k)%n]).dot_product(
               p[(i+t*j)%n]-p[(i+t*k)%n]) for j in range(n) for k in range(j))
               for i in range(n) for t in (1,-1))

def verify():
    data=json.loads((Path(__file__).resolve().parents[1]/'certificates'/'dimer-inflation.json').read_text())
    for demo in data['samples']:
        A,B=map(poly,demo['unit'])
        check(A)
        check(B)
        assert A[0]==B[0] and A[-1][1]==B[1][1]==0 and min(A[-1][0],B[1][0])>0
        assert demo['whole']==(A[-1]==B[1]) and clipped(A,B)==0
        assert signature(A)!=signature(B)
        for test in demo['inflations']:
            J,L=map(poly,test['parent'])
            s={3:r,4:2,9:3}[test['area_factor']]
            assert J==[s*x for x in A] and L==[s*x for x in B]
            prior=[]
            for kind,verts in test['packed']:
                p=poly(verts)
                check(p)
                assert signature(p)==signature([A,B][kind])
                assert area2(p)==clipped(p,J)+clipped(p,L)
                assert all(clipped(p,q)==0 for q in prior)
                prior.append(p)
            assert sum(map(area2,prior))<area2(J)+area2(L)
            print(demo['pair'],test['area_factor'],len(prior),'partial')
    for d,parts in enumerate(data['control']['rectangles_in_grid_units']):
        k=2**d
        remaining={(x,y) for x in range(2*k) for y in range(2*k) if x<k or y<k}
        assert len(parts)==2*4**d
        for width,verts in parts:
            a,b=map(min,zip(*verts))
            assert {tuple(v) for v in verts}=={(a+i,b+j) for i in [0,width] for j in (0,1)}
            for i in range(width):
                remaining.remove((a+i,b))
        assert not remaining
    print('sample geometry and four control patches checked')

if __name__=='__main__':
    verify()
