"""All equal lengths via thick closure resultants and thin interval tests."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement as cc
from math import lcm

from sage.all import CyclotomicField, PolynomialRing, QQbar, RealIntervalField, ComplexIntervalField
from sympy import Matrix

from penrose_vertex_corona import split, propagate

R=RealIntervalField(70)
C=ComplexIntervalField(70)

def chambers():
    w='00000'
    seen=set()
    for c,d in sorted(set(split(w))):
        if any((tuple(sorted((i+s*k)%5 for k in c)),tuple(sorted((i+s*k)%5 for k in d)))in seen for i in range(5)for s in (1,-1)):continue
        seen.add((c,d))
        M=Matrix([[1]*5+[-3],[c.count(i)for i in range(5)]+[-2],[d.count(i)for i in range(5)]+[-2]])
        Y=M.nullspace()
        if not Y[-1][-1]:continue
        if any(all(u[i]==x*u[-1] for u in Y)for i in range(5)for x in [0,1]):continue
        if any(all(u[i]+u[j]==u[-1] for u in Y)for i in range(5)for j in range(i)):continue
        assert len(Y)==3
        yield c,d

def params(c,d):
    M=Matrix([[1]*5+[-3],[c.count(i)for i in range(5)]+[-2],[d.count(i)for i in range(5)]+[-2]])
    N=M.nullspace()
    return [tuple(int(x*lcm(*(v.q for v in n)))for x in n) for n in N]
def equations(c,d):
    X,Y,Z=params(c,d)
    h=Z[-1]
    K=CyclotomicField(2*h)
    z=K.gen()
    P=PolynomialRing(K,'x,y')
    x,y=P.gens()
    A=[(-sum(X[:j]),-sum(Y[:j]),j*h-sum(Z[:j]))for j in range(5)]
    def f(s):
        a=min(s*i for i,j,k in A);b=min(s*j for i,j,k in A)
        return sum(x**(s*i-a)*y**(s*j-b)*z**(s*k)for i,j,k in A)
    return f(1),f(-1),K,P,x,y
def pointcoords(poly,D):
    assert poly
    for x in poly.univariate_polynomial().roots(QQbar,multiplicities=False):
        a=C(x)
        if 1 not in abs(a) or a.imag()<=0:continue
        if 0 in a.imag() and x.imag()<=0:continue
        t=a.arg()/R.pi()*D
        if t>=1:continue
        yield x,t
def solutions(c,d):
    f,g,K,P,x,y=equations(c,d)
    X,Y,Z=params(c,d)
    # free columns have the last nonzero entry
    D,E=[next(i for i in reversed(a)if i)for a in (X,Y)]
    A=list(pointcoords(f.resultant(g,y),D))
    B=list(pointcoords(f.resultant(g,x),E))
    for (r,u),(s,v) in product(A,B):
        T=[u*X[i]/D+v*Y[i]/E+R(Z[i])/Z[-1] for i in range(5)]
        if any(t<=0 or t>=1 for t in T):continue
        if not C(0).overlaps(sum(C(0,R.pi()*(j-sum(T[:j]))).exp() for j in range(5))):continue
        yield T,(X,Y,Z,D,E,r,s,K)
def thin_eq(T):
    L=[]
    for n in (2,3):
        q=[]
        for r in cc(range(5),n):
            a=2-sum(T[i]for i in r)
            if a<=0 or a>=1:continue
            u=C(0,(1-a)*R.pi()).exp()
            q.append((a,u,r))
        L.append(q)
    P=L[0]
    A=P+L[1]
    for (a,x,i),(b,y,j),(c,z,k) in product(A,P,P):
        s=1+x*(1+y*(1+z))
        if 1 not in abs(s):continue
        for d,t,l in A:
            if not C(0).overlaps(s+x*y*z*t):continue
            for e,h,m in P:
                if 3 in a+b+c+d+e:yield ((a,i),(b,j),(c,k),(d,l),(e,m))
def exact(env,b):
    X,Y,Z,D,E,r,s,K=env
    return r**sum(i*j for i,j in zip(X,b))*s**sum(i*j for i,j in zip(Y,b))*QQbar(K.gen())**sum(i*j for i,j in zip(Z,b))==1
def project(T,S):
    A=T+S
    X=[[int(i//5==j)for i in range(10)]+[-3]for j in range(2)]
    for n in (3,4,5):
        for p in cc(range(10),n):
            if 2 in sum(A[i]for i in p):X.append([p.count(i)for i in range(10)]+[-2])
    N=Matrix(X).nullspace()
    if not N:return (0,)*11
    V=[sum(a*100000**j for j,a in enumerate(l))for l in zip(*N)]
    m=lcm(*(a.q for a in V))
    return tuple(int(a*m)for a in V)
def check(T,env):
    for i,a in enumerate(T):
        for j in range(i):
            if 1 in a+T[j] and exact(env,[int(k in (i,j))for k in range(5)]+[-1]):return 'supp'
    S=set()
    for word in thin_eq(T):
        if any(1 in a+b and exact(env,[r.count(k)+s.count(k)for k in range(5)]+[-3])for (a,r),(b,s) in combinations(word,2)):continue
        z=project(T,[a for a,r in word])
        if z in S:continue
        S.add(z)
        assert propagate('00000','00000',z[:5],z[5:10],z[-1]), (T,word,z)
    return len(S)

if __name__=='__main__':
    A=list(chambers())
    print(len(A))
    print(Counter(check(T,env)for c,d in A for T,env in solutions(c,d)))
