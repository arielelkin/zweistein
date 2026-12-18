"""Find compressed rank-two lifts of a signed projection."""
from unit_projection import project,support
from math import gcd


def add(B,w):
    for p,s in B:
        c=w[p]
        if c:
            w=tuple(s[p]*x-c*y for x,y in zip(w,s))
    if not any(w):
        return B
    if not any(w[:-1]):
        return None
    h=gcd(*w)
    if h>1:
        w=tuple(x//h for x in w)
    p=next(i for i,x in enumerate(w) if x)
    return B+((p,w),)


def lift(v,n,e,f):
    # The second coordinate vanishes at the largest |t| and equals
    # one at zero. Eliminate and back-substitute on other coefficients.
    k=len(v)
    i=v.index(0)
    j=max(range(k),key=lambda j:abs(v[j]))
    order=[s for s in range(k) if s not in (i,j)]+[i]
    rows=[tuple(t.count(s) for s in order) for t in e]
    total=tuple(n[s] for s in order)
    out=set()
    def visit(B,start):
        if len(B)==k-2:
            a=[0]*k
            a[i]=1
            for p,s in reversed(B):
                val=sum(x*a[b] for b,x in zip(order,s))
                if val%s[p]:
                    a=[x*s[p] for x in a]
                    a[order[p]]=-val
                else:
                    a[order[p]]=-val//s[p]
            h=gcd(*a)*(-1 if a[i]<0 else 1)
            key=tuple(x//h for x in a)
            if key in out:
                return
            out.add(key)
            keep=[s for s in e if not sum(a[b] for b in s)]
            if support(n,keep):
                yield tuple((x,y,c) for x,y,c in zip(v,key,n))
            return
        for b in range(start,len(rows)-(k-2-len(B))+1):
            C=add(B,rows[b])
            if C is not None and C!=B:
                yield from visit(C,b+1)
            if not f and C!=B:
                return
    yield from visit(add((),total),0)


def canonical(A):
    candidates=[]
    d=max(abs(a*d-b*c) for a,b,n in A for c,d,m in A)
    for a,b,n in A:
        for c,h,m in A:
            sign=a*h-b*c
            if abs(sign)==d:
                t=1 if sign>0 else -1
                w=sorted(((x*h-y*c)*t,(a*y-b*x)*t,k) for x,y,k in A)
                g=gcd(*(a for p,q,n in w for a in (p,q)))
                candidates.append(tuple((p//g,q//g,n) for p,q,n in w))
    return min(candidates)


def split(v,n,e,i,t):
    # Split signed class i into two values having same first coordinate
    # and respective second coordinates y_i and y_i+1. Normalize the
    # second coordinate to zero at a maximal |v_j|.
    k=len(v)
    j=max(range(k),key=lambda j:abs(v[j]))
    order=[s for s in range(k) if s!=j]
    es=sorted(e,key=lambda s:s.count(i))
    rows=[tuple(s.count(a) for a in order) for s in es]
    total=tuple(n[s] for s in order)+(t,)
    mult=list(n)+[t]
    mult[i]-=t
    expanded=[]
    for s in es:
        for h in range(s.count(i)+1):
            u=list(s)
            for _ in range(h):
                u[u.index(i)]=k
            expanded.append(tuple(u))
    out=set()
    def visit(B,start):
        if len(B)==k-1:
            a=[0]*(k+1)
            a[k]=1
            for p,s in reversed(B):
                val=sum(x*a[b] for b,x in zip(order,s))+s[-1]*a[k]
                if val%s[p]:
                    a=[x*s[p] for x in a]
                    a[order[p]]=-val
                else:
                    a[order[p]]=-val//s[p]
            a[k]+=a[i]
            key=tuple(a)
            if key in out:
                return
            out.add(key)
            keep=[s for s in expanded if not sum(a[b] for b in s)]
            if support(mult,keep):
                yield tuple((x,y,c) for x,y,c in zip(list(v)+[v[i]],key,mult))
            return
        for b in range(start,len(rows)-(k-1-len(B))+1):
            for h in range(es[b].count(i)+1):
                C=add(B,rows[b]+(h,))
                if C is not None and C!=B:
                    yield from visit(C,b+1)
    yield from visit(add((),total),0)



def systems(m):
    stats,data=project(m)
    found=set()
    for v,n,e,f in data:
        for A in lift(v,n,e,f):
            stats['unsplit']+=1
            found.add(canonical(A))
        if f:
            for i,c in enumerate(n):
                for t in range(1,c//2+1):
                    for A in split(v,n,e,i,t):
                        stats['split']+=1
                        found.add(canonical(A))
    stats['count']=len(found)
    print(m,dict(stats),flush=True)
    return dict(stats),found
