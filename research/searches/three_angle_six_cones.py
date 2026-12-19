"""Directed case 6 transverse constraints with u=L."""
from sage.all import AA, QQ, PolynomialRing, NumberField, matrix
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
t=PolynomialRing(QQ,'t').gen()
K=NumberField(t**3-t**2-2*t+1,'b',embedding=next(r for r in (t**3-t**2-2*t+1).roots(AA,multiplicities=False) if 0<r<1))
b=K.gen()
T=2-b*b
A,L,l,x,z=matrix.identity(K,5).rows()
C=A/T-b/T*L-L+l
D=A/T-b/T*l-l+L
u=L
v=L+(x-z)/b
y=T*(u+v)/2-b*(x+z)/2
Q=[u,x,y,z,v]
S=[A,L,l,C,D,x,y,z,v]
def freeze(w):
    w.set_immutable()
    return w
def normalize(w):
    return freeze(w/sum(w))
def initial():
    out=set()
    for c in combinations(S,4):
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
def transverse(i,h):
    g=1-h
    p=[L,l][h]-Q[i]
    yield freeze(p)
    yield freeze(p-[L,l][g])
    yield freeze(p-A)
    for j in range(5):
        yield freeze(p-A-Q[j])
        if j in (1,2,3):
            yield freeze(p-2*A-Q[j])
            for q in Q:yield freeze(p-2*A-Q[j]-q)
def dim(U):return matrix(list(U)).rank()
def propagate(U,i,d,h):
    for j,r in enumerate(transverse(i,h)):
        V=cut(U,r)
        if V:
            if j<2:yield V
            elif (n:=i+d) in (0,4):
                for leg in (L,l):
                    W=cut(V,freeze(Q[n]-leg))
                    if W:yield W
            else:
                for k in (0,1):
                    yield from propagate(V,n,d,k)
def body():
    for H in (C,D):
        for start in range(2):
            for size in range(1,6):
                sides=[]
                for i in range(size):
                    end=i in (0,size-1)
                    if (start+i)%2:
                        sides.append(Q if end else Q[1:4])
                    else:
                        sides.append([A,L,l] if end else [A])
                for w in product(*sides):yield freeze(H-sum(w))
def test():
    I=initial()
    cones=set()
    for h,k,m in list(product(range(2),repeat=3))[1:]:
        for U in propagate(I,2,1,h):
            for V in propagate(U,1,-1,k):
                for W in propagate(V,3,1,m):cones.add(W)
    print('xy',Counter(map(dim,cones)))
    X=cut(I,freeze(v-l))
    xz=set()
    for d in (1,-1):
        for U in propagate(X,2,d,0):
            for V in propagate(U,2,-d,1):xz.add(V)
    print('xz',Counter(map(dim,xz)))
    B=set(body())
    print('body',len(B))
    out={V for U in cones|xz for r in B if (V:=cut(U,r))}
    print(Counter(map(dim,out)))
    assert len(out)==522 and all(dim(U)==1 for U in out)
    return {next(iter(U)) for U in out}
if __name__=="__main__":test()
