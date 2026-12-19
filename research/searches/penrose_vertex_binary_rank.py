"""Binary rank-three projections via the split and isolated face."""
from itertools import product
from math import lcm
from sympy import Matrix
import numpy as np
from penrose_vertex_lines import split,isolated,trips,propagate,Counter

pairs={'00001':['00000','00001','00011','00101'],
       '00011':['00001','00011','00101','11100','11010'],
       '00101':['00001','00011','11100']}
def escapes(w):
    return [(i,j)for i in range(5)for j in range(i)
            if i-j in (1,4) or w[i]==w[j] or w[i-1]==w[j-1]]
def basis(M):
    N=M.nullspace()
    return tuple(tuple(int(x*lcm(*(v.q for v in n)))for x in n)for n in N)
def invalid(Y,w):
    if not Y[-1][-1]:return True
    if any(all(u[i]==x*u[-1] for u in Y)for i in range(5)for x in (0,1)):return True
    return any(all(u[i]+u[j]==u[-1] for u in Y)for i,j in escapes(w))
def spaces(w):
    seen=set()
    for c,d in sorted(set(split(w))):
        M=Matrix([[1]*5+[-3],[c.count(i)for i in range(5)]+[-2],[d.count(i)for i in range(5)]+[-2]])
        Y=basis(M)
        if invalid(Y,w)or Y in seen:continue
        seen.add(Y)
        yield Y
def projections(w,v):
    D=list(spaces(w))
    B=np.array([[[2*int(i==5)-row.count(i) for i in range(6)] for row in b]for b in sorted(set(isolated(w,v)))],dtype=np.int64)
    tr=[trips(w,v,p)for p in [(0,0,1),(0,1,1)]]
    for P in D:
        if len(P)!=3:continue
        X=np.array(P,dtype=np.int64)
        T=B@X.T
        ok=np.all(T.sum(axis=1)==3*X[:,5],axis=1)
        T=T[ok]
        ok=np.ones(len(T),dtype=bool)
        for i,j in escapes(v):
            ok&=np.any(T[:,i]+T[:,j]!=X[:,5],axis=1)
        for a in (0,1):
            ok&=np.all(np.any(T!=a*X[:,5],axis=2),axis=1)
        T=T[ok]
        Z=T@np.array([1,10000,100000000])
        U=X.T@np.array([1,10000,100000000])
        for r in sorted(set(tuple(map(int,x))for x in Z)):
            z=tuple(map(int,U[:5]))+r+(int(U[5]),)
            if all(any(sum(z[i]for i in p)==2*z[-1]for p in A)for A in tr):yield z
def bitfilter(w,v,A):
    from functools import cache
    Z=np.array(A,dtype=np.int64)
    allmask=(1<<len(A))-1
    @cache
    def support(indices):
        ok=sum(Z[:,i]for i in indices)==2*Z[:,10]
        return int.from_bytes(np.packbits(ok,bitorder='little').tobytes(),'little')
    def length(k,d):
        return w[(k-(d<0))%5]
    def seam(p,a,b):
        g=int(p in (0,2))
        k,d=a
        j,e=b
        t=k+g*d
        if length(t,d)!=length(j,-e):return 0
        L,R=sorted([length(t+d,d),length(j-e,-e)])
        result=0
        for i in range(5):
            if sorted([v[i-1],v[i]])==[L,R]:
                result|=support(((t+d)%5,(j-e)%5,5+i))
        return result
    choices=list(product(range(5),(-1,1)))
    from functools import lru_cache
    seam=lru_cache(None)(seam)
    def rec(row,m):
        n=len(row)
        if n==5:
            m &= seam(4,row[-1],row[0])
            m &= support(tuple([(row[0][0])%5,(sum(row[2]))%5,row[3][0],row[4][0]]))
            return m
        out=0
        for a in choices:
            mask=m
            if row:mask&=seam(n-1,row[-1],a)
            if n==2:
                if length(*row[0])!=length(*a):continue
                mask&=support((sum(row[0])%5,row[1][0],a[0]))
            if mask:out|=rec(row+[a],mask)
        return out
    if not A:return []
    mask=rec([],allmask)
    return [z for i,z in enumerate(A)if mask>>i&1]
def restriction():
    # Under the old incidence constraints, a ring of five trivalent
    # vertices must surround at least one all-thick split.
    from penrose_vertex_isolation import stars,indices,options,check
    from penrose_vertex_expand import rh
    from collections import deque
    def forced(s):
        if not all(rh[i][0]for i,j in s):return False
        for p,(i,j) in enumerate(s):
            k,l=s[(p+1)%5]
            a={z for z,q in indices[i]if stars[z][q]==(i,(j-1)%4)}
            b={z for z,q in indices[k]if stars[z][q]==(k,(l+1)%4)}
            if not (a&b):return False
            z,=a&b
            if len(stars[z])!=3 or sum(rh[t][0]for t,r in stars[z])!=2:return False
        return True
    D=[[next(options(s))]if forced(s)else list(options(s))for s in stars]
    print('ring',sum(map(forced,stars)),check(D,deque(indices),False))
def dependent(w,v):
    D=[P for P in spaces(w)if len(P)==4]
    if not D:return
    P,=D
    chords=[trips(w,v,p)for p in [(0,0,1),(0,1,1)]]
    for b in sorted(set(isolated(w,v))):
        A=[u[:5]+tuple(2*u[5]-sum(u[j]for j in p)for p in b)+(u[5],)for u in P]
        f=tuple(sum(u[5:10])-3*u[-1]for u in A)
        if any(f):fs={f}
        else:
            # At least one of the tested split/ring equations must
            # be nonidentical on the whole projected four-space.
            z=tuple(sum(u[i]*10000**j for j,u in enumerate(A))for i in range(11))
            assert not bitfilter(w,v,[z])
            fs={tuple(sum(u[i]for i in p)-2*u[-1]for u in A)
                for p in chords[1]+trips(w,v,(1,1,1))+trips(w,v,(1,1,1,1))}
            fs.discard((0,0,0,0))
        for f in fs:
            p=next(i for i,t in enumerate(f)if t)
            if p==3:continue
            R=[tuple(f[p]*x-a*y for x,y in zip(u,A[p]))for i,(u,a)in enumerate(zip(A,f))if i!=p]
            if invalid(R,w)or invalid([u[5:]for u in R],v):continue
            z=tuple(sum(u[i]*10000**j for j,u in enumerate(R))for i in range(11))
            if all(any(sum(z[i]for i in p)==2*z[-1]for p in a)for a in chords):yield z

if __name__=='__main__':
    import sys
    w=sys.argv[1]
    restriction()
    for v in pairs[w]:
        A=sorted(set(projections(w,v))|set(dependent(w,v)))
        B=bitfilter(w,v,A)
        print(w,v,len(A),len(B),flush=True)
        C=Counter(propagate(w,v,z[:5],z[5:10],z[-1])for z in B)
        print(w,v,C,flush=True)
