"""Cover continuous angle space by sums present on links up to degree five."""
from penrose_vertex_corona import *
from math import gcd,lcm
from fractions import Fraction as Q
from sympy import Matrix
def prim(u):
    g=gcd(*u)
    if not g:return tuple(u)
    if u[-1]<0:g=-g
    return tuple(x//g for x in u)
def thin(T,b):
    return T[:-1]+tuple(2*T[-1]-sum(T[i] for i in r)for r in b)+T[-1:]
def plane(c,d):
    M=Matrix([[1]*5+[-3],[c.count(i)for i in range(5)]+[-2],[d.count(i)for i in range(5)]+[-2]])
    N=M.nullspace()
    if len(N)!=3:return
    return [tuple(int(x*lcm(*(v.q for v in n)))for x in n) for n in N]
def rel(u,p):return sum(u[i] for i in p)-2*u[-1]
def diff(a,u,b,v):return tuple(a*x-b*y for x,y in zip(u,v))
def test(u,v):
    if u[-1]<=0:return False
    L,R=None,None
    for a,b in zip(u[:-1],v):
        if not b:
            if not 0<a<u[-1]:return False
        else:
            lo,hi=sorted((Q(-a,b),Q(u[-1]-a,b)))
            L=lo if L==None else max(L,lo)
            R=hi if R==None else min(R,hi)
            if L>=R:return False
    for i in range(10):
        j=i-1 if i%5 else i+4
        if u[i]+u[j]==u[-1] and v[i]+v[j]==0:return False
    return True
def generate(w,v):
    B=sorted(set(isolated(w,v)))
    for c,d in sorted(set(split(w))):
        P=plane(c,d)
        if not P:continue
        X,Y,Z=P
        if not Z[-1]:continue
        assert not X[-1] and not Y[-1] and Z[-1]
        for b in B:
            x,y,z=[thin(U,b)for U in P]
            f,g,h=[sum(u[5:10])-3*u[-1] for u in (x,y,z)]
            if not f and not g:continue
            if not f:f,g,x,y=g,f,y,x
            u=prim(diff(f,z,h,x))
            t=prim(diff(f,y,g,x))
            if test(u,t):yield u,t
def trips(w,v,sp):
    return sorted(set(tuple(sorted(i+5*(1-t) for t,i,d in r))for r in vertices((v,w),((0,)*5,)*2,0,sp)))
def planes(w,v):
    B=sorted(set(isolated(w,v)))
    for c,d in sorted(set(split(w))):
        P=plane(c,d)
        if not P or not P[-1][-1]:continue
        for b in B:
            p=tuple(thin(U,b)for U in P)
            if not all(sum(u[5:10])==3*u[-1] for u in p):continue
            if any(all(u[i]+u[i-1 if i%5 else i+4]==u[-1] for u in p)for i in range(10)):continue
            if any(all(u[i]==0 for u in p)or all(u[i]==u[-1] for u in p)for i in range(10)):continue
            yield p
def signatures(w,v):
    types=['111','011','001','1111','0111','0011','0101','11111','01011']
    return sorted(set(p for s in types for p in trips(w,v,tuple(map(int,s)))))
def more(w,v):
    A=signatures(w,v)
    for x,y,z in sorted(set(planes(w,v))):
        for f,g,h in {prim(tuple(rel(u,r)for u in (x,y,z)))for r in A}:
            if not f and not g:continue
            if not f:
                u=prim(diff(g,z,h,y));t=x
            else:
                u=prim(diff(f,z,h,x));t=prim(diff(f,y,g,x))
            if test(u,t):yield u,t
def exhaustive(w,v):
    A=signatures(w,v)
    arrays=[]
    for s in ('001','011'):
        arrays.append(sum(1<<A.index(p)for p in trips(w,v,tuple(map(int,s)))))
    found={}
    for u,t in sorted(set(more(w,v))|set(generate(w,v))):
        base=0
        other=defaultdict(int)
        for i,p in enumerate(A):
            a=rel(u,p);b=rel(t,p)
            if b:
                k=gcd(a,b)*(1 if b>0 else -1)
                other[a//k,b//k]|=1<<i
            elif not a:base|=1<<i
        seen=False
        for (a,b),m in other.items():
            n=m|base
            if any(not (n&r)for r in arrays):continue
            if n not in found:
                z=prim(diff(b,u,a,t))
                if not test(z,(0,)*11):continue
                found[n]=z
            seen=True
        if not seen and all(base&r for r in arrays):
            found[base]=diff(1,u,-10000,t)
    print(w,'raw',len(found),flush=True)
    by=[0]*len(A)
    out=[]
    for m in sorted(found,key=int.bit_count,reverse=True):
        present=(1<<len(out))-1
        for i in range(len(A)):
            if (m>>i)&1:
                present&=by[i]
                if not present:break
        if present:continue
        for i in range(len(A)):
            if (m>>i)&1: by[i]|=1<<len(out)
        out.append(found[m])
    print(w,'maximal',len(out),flush=True)
    return out

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("thick",choices=["00012","00102"])
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--end",type=int)
    args=parser.parse_args()
    w=args.thick
    v="00102" if w=="00012" else "00012"
    out=exhaustive(w,v)
    C=Counter()
    for i,z in enumerate(out):
        if i<args.start or args.end is not None and i>=args.end:continue
        k=propagate(w,v,z[:5],z[5:10],z[-1])
        C[k]+=1
        if not k:print("survivor",w,i,z,flush=True)
        if i%1000==999:print(i,C,flush=True)
    print(w,C,flush=True)
    assert not C[0]
