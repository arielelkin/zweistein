"""Case 5 independent positive kernel verifier. Run with assertions."""
from sage.all import QuadraticField, matrix, vector
from functools import cache
from itertools import product, combinations
from collections import Counter

K=QuadraticField(5,'s')
t=(1+K.gen())/2
assert t>1
# Cosine doubled and sine divided by sin(36) in native headings
P=matrix(K,[[2,1-t,-t,-t,1-t],[0,t,1,-1,-t]])
Q=matrix(K,[[2,t-1,-t,-t,t-1],[0,t,1,-1,-t]])
def seeds(M,start):
    for I in combinations(range(5),3):
        v=M.matrix_from_columns(I).right_kernel_matrix()[0]
        if min(v)>0:
            w=[K.zero()]*10
            for i,a in zip(I,v):w[i+start]=a
            yield tuple(w)
root=frozenset([*seeds(P,0),*seeds(Q,5)])
@cache
def mask(v):return sum(1<<i for i,a in enumerate(v) if a)
def val(v,eq):
    return sum(v[i-1] if i>0 else -v[-i-1] for i in eq)
@cache
def cut(R,eq):
    plus=[];minus=[]; D={}
    for v in R:
        s=val(v,eq)
        if not s:D[mask(v)]=v
        elif s>0:plus.append((v,s))
        else:minus.append((v,s))
    for (a,x),(b,y) in product(plus,minus):
        m=mask(a)|mask(b)
        if m not in D:
            w=[x*j-y*i for i,j in zip(a,b)]
            k=next(i for i in w if i)
            D[m]=tuple(i/k for i in w)
    out=[]; M=0
    for m in sorted(D):
        if not any(mask(u)&m==mask(u) for u in out):
            out.append(D[m]);M|=m
    return frozenset(out) if M==1023 else frozenset()
def weak(R,*eq):
    S=[val(v,eq) for v in R]
    return max(S)>0 or not any(S)
A,L,C,D,l=range(1,6)
q=range(6,11)
legs=L,l
def seq(R,i,h,n):
    if n==1:
        for split in (False,True):
            W=cut(R,(h,-i,-(7-h)) if split else (h,-i))
            if W:yield W,split
    else:
        for a in [(),*((-b,) for b in q)]:
            W=cut(R,(h,-i,-A)+a)
            if W:yield W,None
@cache
def paths(R,i,h,k):
    out=set()
    a,b,c,d=[6+(i+r)%5 for r in range(1,5)]
    for left,right in [([a],[d]),([a,b],[d]),([a],[d,c])]:
        S={(R,())}
        for path,leg in ((left,k),(right,h)):
            for j,w in enumerate(path):
                S={(V,H+(() if s is None else (s,))) for U,H in S
                   for g in (legs if j else (leg,)) for V,s in seq(U,w,g,len(path)-j)}
        gap=tuple(u for u in (b,c) if u not in left+right)
        for U,(s,r) in S:
            out.add((U,((gap if s else gap[::-1],s and r),) if s or r else ()))
    return out
def body(R):
    for c,h in product((C,D),legs):
        W=cut(R,(h,-c))
        if W:yield W
        W=cut(R,(h,-c,h-7))
        if W and weak(W,7-c,-A):yield W
def run():
    cones=set(); count=Counter()
    for j in [1,2]:
        for bits in product(legs,repeat=4):
            if bits[0]!=L or len(set(bits))<2:continue
            groups=[[(0,*bits[:2])],[(j,*bits[2:])]]
            if bits.count(l)%2:
                g=min(legs,key=bits.count)
                groups.append([(i,g,g) for i in range(5)])
            states={(root,())}
            for group in groups:
                states={(W,B+H) for R,B in states for ev in group for W,H in paths(R,*ev)
                        if any(v[5]!=v[5+j] for v in W)}
            for R,B in states:
                for W in (body(R) if B else [R]):
                    if any(v[5]!=v[5+j] for v in W) and all(any(weak(W,u,-A) for u in gap) for gap,_ in B):
                        count[j,bits]+=1
                        cones.add((W,B))
    print(count,len(cones))
    assert set(count)=={(2,(L,l,l,L))} and len(cones)==4
    points=set()
    for R,(((p,r),both),) in cones:
        assert not both and matrix(K,list(R)).rank()==2
        assert all(v[p-1]==v[L-1] for v in R)
        assert not (weak(R,l,-L) or weak(R,L,-A) or weak(R,r,-A,-A))
        extra=[(),*((-i,) for i in [C,D,*q])]
        for a in extra:
            W=cut(R,(r,-A)+a)
            if W:
                assert len(W)==1
                v,=W
                points.add(v)
                for k,s,g in product(legs,extra,[(),(-l,)]):
                    assert val(v,(k,p,-A)+s+g)
    print(len(points),'distinct rays eliminated')
    assert len(points)==8
if __name__=='__main__':run()
