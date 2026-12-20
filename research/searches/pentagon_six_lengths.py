"""Vertex balances and conditional gluings for the six-length pentagon cases."""
import json
import runpy
from collections import defaultdict
from pathlib import Path

import z3

from pentagon_high_partner import canon, arcs, opposite


palette=runpy.run_path(str(Path(__file__).with_name('pentagon-rail-palette.py')))

def words(q):
    for w in palette['partitions']():
        if max(w)+1!=q or not palette['canonical'](w):continue
        if palette['test'](w[:5],w[5:])!='open':continue
        if all(len(set(v))==5 for v in (w[:5],w[5:])):continue
        yield w

def ring_set(w,n):
    turns=defaultdict(list)
    for i,x in enumerate(w):
        y=w[i-i%5+(i-1)%5]
        turns[y].append((x,(i,1)))
        turns[x].append((y,(i,-1)))
    def rings(n):
        def walk(a,b,row):
            if len(row)==n:
                if a==b:yield canon(row)
                return
            for z,c in turns[b]:
                if z>=a:yield from walk(a,z,row+(c,))
        return set(t for a in turns for t in walk(a,a,()))
    return rings(n)


def amount(t):
    return tuple(sorted(i for i,d in t))


def search(word,totals,n,budget=15000):
    # Partial links in the oriented map must be submultisets of permissible links.
    allowed={tuple(t[i] for i in range(len(t)) if mask>>i&1)
             for t in totals for mask in range(1<<len(t))}
    nxt=[i-i%5+(i+1)%5 for i in range(5*n)]
    prev=[i-i%5+(i-1)%5 for i in range(5*n)]
    faces={f:[abs(f)*5-5+(i*(1 if f>0 else -1))%5 for i in range(5)] for f in (1,-1,2,-2)}
    edges={f:[word[i if f>0 else prev[i]] for i in t] for f,t in faces.items()}
    mate=[-1]*(5*n)
    def rec(ff,ee,aa):
        nonlocal budget
        budget-=1
        if budget<0:return
        free=[i for i in range(len(ee)) if mate[i]<0]
        if not free:return ff,mate[:len(ee)]
        def score(i):return (int(mate[prev[i]]>=0)+int(mate[nxt[i]]>=0),-word.count(ee[i]))
        i=max(free,key=score)
        for f in (0,-1,1,-2,2):
            if f:
                if len(ff)>=n:continue
                g=ff+[f];h=ee+edges[f];b=aa+faces[f]
                js=range(len(ee),len(h))
            else:g,h,b,js=ff,ee,aa,free
            for j in js:
                if i==j or ee[i]!=h[j]:continue
                mate[i]=j;mate[j]=i
                ok=True
                for st in (i,j):
                    u=st
                    t=[]
                    while True:
                        t.append(b[u])
                        if mate[u]<0:
                            u=st
                            while mate[prev[u]]>=0:
                                u=mate[prev[u]]
                                t.append(b[u])
                            ok=tuple(sorted(t)) in allowed
                            break
                        u=nxt[mate[u]]
                        if u==st:
                            ok=tuple(sorted(t)) in totals
                            break
                    if not ok:break
                if ok:
                    result=rec(g,h,b)
                    if result:return result
                mate[i]=mate[j]=-1
    return rec([1],edges[1],faces[1])

def check(w,ff,mate):
    aa=[];ee=[]
    for f in ff:
        assert abs(f) in (1,2)
        b=5*(abs(f)-1)
        for k in range(5):
            aa.append(b+(k if f>0 else -k)%5)
            ee.append(w[b+(k if f>0 else -k-1)%5])
    assert len(aa)==len(mate)>0
    for i,j in enumerate(mate):
        assert 0<=j<len(aa) and j!=i and mate[j]==i and ee[i]==ee[j]
    used=set()
    out=set()
    for i in range(len(aa)):
        if i in used:continue
        j=i;t=[]
        while j not in used:
            used.add(j);t.append(aa[j])
            k=mate[j];j=k-k%5+(k+1)%5
        assert j==i
        out.add(tuple(sorted(t)))
    return sorted(out)


def model(w):
    k=4
    stars=set().union(*(ring_set(w,j) for j in range(3,k+1)))
    s=z3.Solver()
    m=z3.Real('q')
    s.add(m>0)
    a=z3.Reals(' '.join('a%d'%i for i in range(10)))
    for i,v in enumerate(a):
        s.add(0<v,v<1,v+a[i-i%5+(i-1)%5]!=1)
    s.add(sum(a[:5])==3,sum(a[5:])==3)
    for b in (0,5):
        for i in range(5):
            j,t,l,r,h=[b+(i+x)%5 for x in range(5)]
            if w[j]==w[h] and w[t]!=w[r]:
                s.add(z3.Or(a[t]!=a[h],a[l]!=a[r]))
            if w[j]==w[h] and w[t]==w[l]:
                s.add(z3.Or(a[j]+a[l]!=1,z3.And(2*a[j]!=1,3*a[j]!=2,3*a[l]!=2)))
            if w[j]==w[l]:
                s.add(a[j]+a[l]!=1,a[t]+a[r]!=1)
    d=defaultdict(list);b=defaultdict(list)
    var={}
    wt={}
    for j,wc in enumerate(sorted(stars)):
        v=z3.Real('w%d'%j)
        var[wc]=v
        u=amount(wc)
        wt.setdefault(u,[]).append(v)
        s.add(v>=0)
        for i,h in wc:d[i].append(v)
        for e in arcs(wc):b[e].append(v)
    for u,vs in wt.items():s.add(z3.Implies(sum(vs)>0,sum(a[i] for i in u)==2))
    hv=z3.Real('high');s.add(hv>=0,2*(hv+sum(var.values()))==3*(1+m))
    hh=z3.Reals(' '.join('h%d'%i for i in range(10)))
    for i in range(10):s.add(hh[i]>=0,sum(d[i])+hh[i]==(1 if i<5 else m))
    s.add(sum(hh)>=(k+1)*hv,z3.Implies(hv==0,sum(hh)==0))
    hf=defaultdict(list)
    for j,e in enumerate(sorted(b)):
        v=z3.Real('b%d'%j)
        s.add(v>=0);b[e].append(v)
        for (i,h),r in zip(e,(1,-1)):hf[i,h*r].append(v)
    for e in b:s.add(sum(b[e])==sum(b[opposite(e,5)]))
    for i,h in hf:s.add(sum(hf[i,h])==hh[i])
    return s,a,var


def certify(w):
    s,a,var=model(w)
    cells=[]
    while True:
        status=s.check()
        if status==z3.unsat:
            return cells
        assert status==z3.sat
        m=s.model()
        av=[m.eval(v).as_fraction() for v in a]
        support={amount(t) for t,v in var.items() if m.eval(v).as_fraction()}
        available={amount(t) for t in var if sum(av[i] for i,d in t)==2}
        gl=search(w,support,4,500) or search(w,available,8,4000)
        if not gl:
            raise ValueError((w,av,support))
        used=check(w,*gl)
        assert set(used)<=available
        cells.append(gl)
        s.add(z3.Or([sum(a[i] for i in u)!=2 for u in used]))


if __name__=='__main__':
    data={''.join(map(str,w)):certify(w) for w in words(6)}
    assert len(data)==127
    print(json.dumps(data,sort_keys=True,indent=1))
