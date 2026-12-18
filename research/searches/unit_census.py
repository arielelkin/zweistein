"""Enumerate compressed supports, nullity 3 or 4, using incidence graphs."""
from collections import Counter
from itertools import product, combinations_with_replacement
from math import gcd
import subprocess


def bases(k,d,stats,part=None):
    if 3*(k-d)<k: return
    # At most k-1 different companions. At most one repeated label per row.
    cmd = ['genbg','-q','-Z1','-z','-d1:1','-D%d:3'%(k-1),'-a',str(k),str(k-d)]
    if part is not None: cmd.append(part)
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True) as proc:
        for line in proc.stdout:
            stats['graphs']+=1
            assert line.endswith('.\n')
            raw = [tuple(int(i,16)-1 for i in t) for t in line[:-2].split(',')]
            assert len(raw)==k-d and {i for t in raw for i in t}==set(range(k))
            singles = [i for i, in (t for t in raw if len(t)==1)]
            if len(singles)>1:
                continue
            doubles = [t for t in raw if len(t)==2]
            more = [t for t in raw if len(t)==3]
            if k==12 and d==3 and not peel(raw,k):
                continue
            for reps in product(*doubles):
                if len(set(singles+list(reps)))!=len(reps)+len(singles):
                    continue
                stats['oriented']+=1
                yield [tuple(sorted(t+(a,))) for t,a in zip(doubles,reps)]+[(i,i,i) for i in singles]+more
    assert proc.returncode==0


def peel(raw,k):
    # For 12 distinct labels we can choose a basis including a basic feasible
    # support. A private entry of a size-three row forces weight one.
    alive=set(range(k))
    while alive:
        seen=set()
        repeated=set()
        for t in raw:
            repeated.update(seen.intersection(t))
            seen.update(t)
        if seen!=alive: return False
        private=seen-repeated
        if not private: return True
        t=next((t for t in raw if len(t)==3 and not private.isdisjoint(t)),None)
        if t is None: return True
        alive.difference_update(t)
        raw=[v for v in raw if alive.issuperset(v)]
    return True


def ker(rows,k):
    basis=[]
    for t in rows:
        a=[t.count(i) for i in range(k)]
        for p,r in basis:
            if a[p]:
                q=a[p]
                a=[r[p]*x-q*y for x,y in zip(a,r)]
        if not any(a): return
        p=next(i for i,v in enumerate(a) if v)
        h=gcd(*a)
        if h>1: a=[x//h for x in a]
        basis.append((p,a))
    free=sorted(set(range(k))-{p for p,r in basis})
    cols=[]
    for f in free:
        v=[int(i==f) for i in range(k)]
        for p,r in reversed(basis):
            q=sum(a*b for a,b in zip(v,r))
            if q%r[p]: v=[x*r[p] for x in v]; v[p]=-q
            else: v[p]=-q//r[p]
        cols.append(v)
    u=tuple(zip(*cols))
    if len(set(u))==k: return u


def words(u):
    k=len(u)
    ids={v:i for i,v in enumerate(u)}
    for i,j in combinations_with_replacement(range(k),2):
        a=ids.get(tuple(-x-y for x,y in zip(u[i],u[j])),-1)
        if a>=j: yield (i,j,a)


def multis(u):
    k=len(u)
    target=tuple(-sum(t) for t in zip(*u))
    if k==12:
        if not any(target): yield (1,)*k
        return
    ids={v:i for i,v in enumerate(u)}
    for t in combinations_with_replacement(range(k),11-k):
        v=target
        for i in t:
            v=tuple(x-y for x,y in zip(v,u[i]))
        if v in ids and (not t or t[-1]<=ids[v]):
            tt=t+(ids[v],)
            yield tuple(1+tt.count(i) for i in range(k))


def census(k,d,stats,part=None):
    for b in bases(k,d,stats,part):
        u=ker(b,k)
        if u is None: continue
        stats['distinct']+=1
        e=None
        for n in multis(u):
            stats['sum']+=1
            if e is None: e=list(words(u))
            # Necessary signed row tests for positive inventory.
            valid=support_low(n,e,d)
            if valid:
                stats['positive']+=1
                yield n,u,tuple(e),tuple(valid)


def support_low(n,e,d):
    while True:
        t=len(e)
        if t<len(n)-d: return
        rows=[[s.count(i) for s in e]+[x] for i,x in enumerate(n)]
        pivot=0
        for j in range(t):
            r=next((k for k in range(pivot,len(n)) if rows[k][j]),None)
            if r is None: continue
            rows[pivot],rows[r]=rows[r],rows[pivot]
            a=rows[pivot]
            for k,b in enumerate(rows):
                if k!=pivot and b[j]: rows[k]=[x*a[j]-b[j]*y for x,y in zip(b,a)]
            pivot+=1
        if pivot<len(n)-d or any(r[-1] for r in rows[pivot:]): return
        omit=set()
        for r in rows[:pivot]:
            if min(r[:-1])>=0:
                if r[-1]<0: return
                if not r[-1]: omit.update(i for i,x in enumerate(r[:-1]) if x)
            if max(r[:-1])<=0:
                if r[-1]>0: return
                if not r[-1]: omit.update(i for i,x in enumerate(r[:-1]) if x)
        if not omit: return e
        e=[s for j,s in enumerate(e) if j not in omit]


def canonical(n,e):
    from itertools import permutations
    k=len(n)
    v=tuple(range(k))
    links=[[tuple(j for j in t if i!=j) for t in e if i in t] for i in v]
    colors=n
    while True:
        sig=[(colors[i],sorted(sorted(colors[j] for j in t) for t in links[i])) for i in v]
        s=sorted(sig)
        c=[s.index(a) for a in sig]
        if len(set(c))==len(set(colors)): break
        colors=c
    groups=[tuple(i for i in v if c[i]==j) for j in sorted(set(c))]
    digits=tuple(i for g in groups for i in g)
    actual=tuple(n[i] for i in digits)
    best=None
    for blocks in product(*map(permutations,groups)):
        p=[0]*k
        for j,i in enumerate(i for g in blocks for i in g): p[i]=j
        key=tuple(sorted(tuple(sorted(p[i] for i in t)) for t in e))
        if best is None or key<best: best=key
    return actual,best


def generate(k,d,part=None):
    stats=Counter()
    out=set()
    seen=set()
    for n,u,e,r in census(k,d,stats,part):
        if (n,e) not in seen:
            seen.add((n,e))
            out.add(canonical(n,e))
    return dict(stats), sorted(out)
