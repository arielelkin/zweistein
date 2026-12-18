"""Project rank-ten stars along an anchor, retaining signed kernel vectors."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import gcd


def add(B,w):
    r=[]
    for p,s in B:
        c=w[p]
        if c:
            w=tuple(s[p]*x-c*y for x,y in zip(w,s))
    if not any(w):
        return 0
    if max(w)<=0 or min(w)>=0:
        return None
    h=gcd(*w)
    if h>1:
        w=tuple(x//h for x in w)
    p=next(i for i,x in enumerate(w) if x)
    if w[p]<0:
        w=tuple(-x for x in w)
    for q,s in B:
        c=s[p]
        if c:
            s=tuple(w[p]*x-c*y for x,y in zip(s,w))
            if min(s)>=0:
                return None
            h=gcd(*s)
            if h>1:
                s=tuple(x//h for x in s)
        r.append((q,s))
    return tuple(r)+((p,w),)


def mags(m):
    # For 1-indexed u_i, let g_i=u_i-u_(i-1). u_i+u_j=u_k
    # iff g_1 ... g_i sum to g_(j+1) ... g_k.
    rows=[(1,)*i+(0,)*(j-i)+(-1,)*(k-j)+(0,)*(m-k)
          for k in range(2,m+1) for i,j in combinations_with_replacement(range(1,k),2)]
    out=set()
    def visit(B,offset):
        if len(B)==m-1:
            prod=1
            g=[0]*m
            for p,s in B:
                prod*=s[p]
            q,=set(range(m))-{p for p,s in B}
            g[q]=prod
            for p,s in B:
                g[p]=-s[q]*prod//s[p]
            h=gcd(*g)
            out.add(tuple(sum(g[:j+1])//h for j in range(m)))
            return
        for i in range(offset,len(rows)-(m-len(B))+2):
            R=add(B,rows[i])
            if R:
                visit(R,i+1)
    visit((),0)
    return sorted(out)


def supports(m):
    # bit 1 means positive, bit 2 negative. Break global sign symmetry.
    opts=[a for a in product((1,2,3),repeat=m) if a.count(3)<=11-m and next((x for x in a if x!=3),1)==1]
    bits=[[sum(1<<j for j,t in enumerate(opts) if t[i]&sg) for i in range(m)] for sg in (1,2)]
    p,n=bits
    masks={(i,j,k):p[i]&p[j]&n[k]|n[i]&n[j]&p[k] for k in range(m) for i,j in combinations_with_replacement(range(k),2)}
    return opts,masks


def relations(g):
    idx={v:i for i,v in enumerate(g)}
    return [(i,j,idx[v]) for i,j in combinations_with_replacement(range(len(g)),2) if (v:=g[i]+g[j]) in idx]


def rank(m,rel):
    B={}
    for i,j,k in rel:
        r=[0]*m
        r[i]+=1
        r[j]+=1
        r[k]-=1
        for p,s in B.items():
            if r[p]:
                q=r[p]
                r=[x*s[p]-q*y for x,y in zip(r,s)]
        if any(r):
            p=next(i for i,x in enumerate(r) if x)
            B[p]=r
    return len(B)


def candidates(m,source,stats):
    opts,masks=supports(m)
    for g in source:
        rel=relations(g)
        # Retain sets realizing at least m-1 relations.
        seen=[(1<<len(opts))-1]+[0]*(m-1)
        for k,r in enumerate(rel):
            w=masks[r]
            for i in range(min(m-1,k+1),0,-1):
                seen[i]|=seen[i-1]&w
        z=seen[-1]
        stats['sparse']+=z.bit_count()
        while z:
            b=z&-z
            z-=b
            t=opts[b.bit_length()-1]
            # Realized signs need a rank m-1 subsystem.
            v=tuple(i*sg for i,u in zip(g,t) for sg in (1,-1) if u&(1 if sg==1 else 2))+(0,)
            extra=12-len(v)
            if extra*g[-1]<abs(sum(v)):
                continue
            if rank(m,(r for r in rel if masks[r]&b))<m-1:
                continue
            stats['rank']+=1
            for w in combinations_with_replacement(v,extra):
                if sum(w)+sum(v):
                    continue
                stats['balanced']+=1
                yield tuple(sorted(v+w))


def equations(v):
    count=Counter(v)
    u=tuple(count)
    indices={x:i for i,x in enumerate(u)}
    e=[]
    for i,j in combinations_with_replacement(range(len(u)),2):
        k=indices.get(-u[i]-u[j],-1)
        if k>=j and (u[i]!=u[k] or count[0]>1):
            e.append((i,j,k))
    return u,tuple(count.values()),e


def support(n,e):
    while True:
        t=len(e)
        if t<len(n)-2:
            return []
        rows=[[s.count(i) for s in e]+[x] for i,x in enumerate(n)]
        pivot=0
        for j in range(t):
            r=next((k for k in range(pivot,len(n)) if rows[k][j]),None)
            if r is None:
                continue
            rows[pivot],rows[r]=rows[r],rows[pivot]
            a=rows[pivot]
            for k,b in enumerate(rows):
                if k!=pivot and b[j]:
                    rows[k]=[x*a[j]-b[j]*y for x,y in zip(b,a)]
            pivot+=1
        if pivot<len(n)-2 or any(r[-1] for r in rows[pivot:]):
            return []
        omit=set()
        for r in rows[:pivot]:
            if min(r[:-1])>=0:
                if r[-1]<0:
                    return []
                if not r[-1]:
                    omit.update(i for i,x in enumerate(r[:-1]) if x)
            if max(r[:-1])<=0:
                if r[-1]>0:
                    return []
                if not r[-1]:
                    omit.update(i for i,x in enumerate(r[:-1]) if x)
        if not omit:
            return pivot-len(n)+2,e
        e=[s for j,s in enumerate(e) if j not in omit]



def project(m):
    source=mags(m)
    stats=Counter()
    stats['magnitudes']=len(source)
    stats['largest']=max(max(g) for g in source)
    out=[]
    for v in candidates(m,source,stats):
        u,n,e=equations(v)
        r=support(n,e)
        if r:
            flag,active=r
            assert flag in (0,1)
            stats[f'rank_{flag}']+=1
            stats['max_10']=max(stats['max_10'],max(map(abs,u)))
            out.append((u,n,active,flag))
        if m<=7 and v.count(0)>=2 and r:
            stats['max_9']=max(stats['max_9'],max(map(abs,u)))
            if m<=6 and v.count(0)>=3:
                stats['max_8']=max(stats['max_8'],max(map(abs,u)))
    return stats,out
