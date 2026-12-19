"""Case 5 transverse equations."""
from sage.all import QuadraticField, matrix
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
K=QuadraticField(5,'a')
T=(1+K.gen())/2
b=T-1
A,L,l,x,z,u=matrix.identity(K,6).rows()
C=(2*A-b*(L+l))/T/2-T*(L-l)/2
D=C+T*(L-l)
v=u+T*(x-z)
y=T*(u+v)/2-b*(x+z)/2
Q=[x,y,z,v,u]
S=[A,L,C,D,l]+Q
def freeze(w):
    w.set_immutable()
    return w
def normalize(w):
    return freeze(w/sum(w))
def initial():
    out=set()
    for c in combinations(S,5):
        M=matrix(c).right_kernel_matrix()
        if M.nrows()!=1 or not sum(M[0]):continue
        w=normalize(M[0])
        if all(r*w>=0 for r in S):out.add(w)
    return frozenset(out)
@lru_cache(None)
def zeros(w):
    return frozenset(i for i,r in enumerate(S) if not r*w)
@lru_cache(None)
def cut(U,r):
    values=[(w,r*w) for w in U]
    V={w for w,s in values if not s}
    for w,s in values:
        if s<=0:continue
        for t,h in values:
            if h>=0:continue
            F=zeros(w)&zeros(t)
            if any(j!=w and j!=t and F<=zeros(j) for j in U):continue
            V.add(normalize(s*t-h*w))
    if not V or frozenset.intersection(*map(zeros,V)):return frozenset()
    return frozenset(V)
def dim(U):return matrix(list(U)).rank()
@lru_cache(None)
def propagate(U,i,d,h,budget):
    if budget<1:return set()
    p=[L,l][h]-Q[i]
    out=set()
    if (V:=cut(U,freeze(p))):out.add((V,budget-1,False))
    if (V:=cut(U,freeze(p-[l,L][h]))):out.add((V,budget-1,True))
    for r in [p-A]+[p-A-q for q in Q]:
        V=cut(U,freeze(r))
        if V:
            for g in range(2):
                out.update(propagate(V,(i+d)%5,d,g,budget-1))
    return out
def event(U,i,h,k):
    for V,t,a in propagate(U,(i-1)%5,-1,h,3):
        for W,e,b1 in propagate(V,(i+1)%5,1,k,t):
            # Gap from just after the decreasing path to just after the increasing one.
            gap=tuple((i+t+1-r)%5 for r in range(e+1))
            if not (a or b1):
                yield W,()
            else:
                yield W,((gap if a else gap[::-1],a and b1),)

def possible(W,r):
    return any(r*w>0 for w in W) or all(not r*w for w in W)

def body(U):
    for h,g in ((L,l),(l,L)):
        for c in (C,D):
            if (W:=cut(U,freeze(h-c))):yield W
            if (W:=cut(U,freeze(h-c-g))) and possible(W,C+D-c-A):yield W

def test():
    I=initial()
    cones=set()
    for j in (1,2):
        for hs in product(range(2),repeat=4):
            if hs[0] or not any(hs):continue
            V={(I,())}
            for i,h,k in [(0,*hs[:2]),(j,*hs[2:])]:
                V={(W,c+f) for U,c in V for W,f in event(U,i,h,k)}
            if sum(hs)%2:
                g=1-int(sum(hs)>2)
                V={(W,c+f) for U,c in V for i in range(5) for W,f in event(U,i,g,g)}
            V={(W,c) for U,c in V for W in ([U] if not c else body(U))}
            V={(W,c) for W,c in V if any((Q[0]-Q[j])*w for w in W)
               and all(any(possible(W,Q[i]-A) for i in gap) for gap,_ in c)}
            cones.update(V)
            print(j,hs,Counter(dim(W) for W,c in V))
    return cones

def finish(cones):
    points=set()
    for U,c in cones:
        assert len(c)==1
        ((i,j),both),=c
        assert not both
        p,r=Q[i],Q[j]
        assert all(not (p-L)*w for w in U)
        assert not any(possible(U,f) for f in (L-A,l-L,r-2*A))
        for a in [0,C,D,*Q]:
            W=cut(U,freeze(r-A-a))
            if not W:continue
            assert dim(W)==1
            points.add(W)
            for k,b1,g in product([L,l],[0,C,D,*Q],[0,l]):
                assert not cut(W,freeze(k+L-A-b1-g))
    print(len(points),'points before final test, zero after')

if __name__=='__main__':
    U=test()
    print(Counter(dim(W) for W,c in U))
    finish(U)
