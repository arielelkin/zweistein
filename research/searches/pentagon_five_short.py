"""Replay the remaining five-length pentagon cases by exact linear arithmetic."""
import gzip
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import runpy
import sys
import z3

from pentagon_high_stars import model, shift
from pentagon_six_lengths import amount, check, words
from pentagon_marks import candidates

CERT=Path(__file__).parent.parent/'certificates'/'pentagon-five-short.json.gz'
Filter=runpy.run_path(str(Path(__file__).with_name('sparse-tori.py')))['Filter']

def geometry(w,a,mode=0):
    s=z3.Solver()
    for i in range(10):
        s.add(a[i]>0,a[i]<1,a[i]+a[shift(i,1,5)]!=1)
    lengths=z3.Reals(' '.join('side%d'%i for i in range(max(w)+1)))
    s.add(z3.Distinct(lengths))
    for l in lengths:s.add(l>0)
    diag=z3.Reals(' '.join('diag%d'%i for i in range(10)))
    for l in diag:s.add(l>0)
    def side(i,j):
        if shift(i,1,5)==j:return lengths[w[i]]
        if shift(j,1,5)==i:return lengths[w[j]]
        if shift(i,2,5)==j:return diag[i]
        assert shift(j,2,5)==i
        return diag[j]
    d={}
    for i in range(10):
        x,y=z3.Reals('sub%da sub%db'%(i,i))
        d[i,1]=z3.RealVal(0);d[i,2]=x;d[i,3]=y;d[i,4]=a[i]
        s.add(x>0,x<y,y<a[i])
    sas=defaultdict(list)
    for b in (0,5):
        s.add(sum(a[b:b+5])==3)
        for t in combinations(range(b,b+5),3):
            r=[d[i,(t[j-1]-i)%5]-d[i,(t[(j+1)%3]-i)%5] for j,i in enumerate(t)]
            l=[side(t[j-1],t[(j+1)%3]) for j in range(3)]
            s.add(sum(r)==1)
            for i,j in combinations(range(3),2):
                s.add((r[i]<r[j])==(l[i]<l[j]),(r[i]>r[j])==(l[i]>l[j]))
                k=3-i-j
                sas[tuple(sorted([str(l[i]),str(l[j])]))].append((r[k],l[k]))
                if mode:s.add(l[i]+l[j]>l[k])
    for pairs in sas.values():
        for (u,p),(v,q) in combinations(pairs,2):
            s.add((p<q)==(u<v),(p>q)==(u>v))
    return s


def extended(w,anchor=False):
    s,a,x,hh,rays,high=model(w,4,False,anchor,True)
    mates={i:[] for i in range(10)}
    assert all(rays[e][-1] is v for e,v in high.items())
    for ((i,d),(j,g)),lst in rays.items():
        p=shift(i,-1 if d==-1 else 0,5)
        q=shift(j,-1 if g==1 else 0,5)
        assert w[p]==w[q]
        if p!=q:
            mates[p]+=lst
            mates[q]+=lst
    for b in (0,5):
        for r in combinations(range(b,b+5),3):
            s.add(sum(v for i in r for v in mates[i])>0)
        for i in range(b,b+5):
            j=shift(i,-1,5)
            if w[j]==w[i]:s.add(a[i]+2*a[j]>1,a[i]+2*a[shift(i,1,5)]>1)
    return s,a,x,high

def term(t):
    return tuple(map(tuple,t))

def scope():
    return {''.join(map(str,w)) for w in words(5)
            if candidates(w) is None
            and min(len(set(v)) for v in (w[:5],w[5:]))<4
            and max(sum(w.count(i)==1 for i in v) for v in (w[:5],w[5:]))<3}

def linear_anchored(w):
    s,a,x,high=extended(w,True)
    h=z3.Solver()
    for c in s.assertions():
        if not any(('a%d'%i) in c.sexpr() for i in range(10)):h.add(c)
    return h,x,high

def certify(name,data):
    if 'project' in data:
        from pentagon_counts import projection
        return projection(name,data)
    w=tuple(map(int,name))
    if data.get('extra'):
        s,a,x,high=extended(w,data.get("anchor",False))
        allv={**x,**high}
    else:s,a,x,hh=model(w,4,False,False)
    for m in data['maps']:
        s.add(z3.Or([sum(a[i] for i in u)!=2 for u in check(w,*m)]))
    filt=None;h=None
    for step in data.get('cuts',[]):
        kind,row,*rest=step
        if kind=='g':
            g=geometry(w,a,1)
            g.add([sum(a[i] for i in u)==2 for u in row])
            assert g.check()==z3.unsat
            s.add(z3.Or([sum(a[i] for i in u)!=2 for u in row]))
        elif kind=='f':
            if filt is None:filt=Filter(set(x),set(high))
            missing={term(t) for t in row}
            target=term(rest[0])
            assert target not in filt.surviving(set(allv)-missing)
            s.add(z3.Or(sum(allv[t] for t in sorted(missing))>0,allv[target]==0))
        elif kind=='ang':
            assert not rest
            if h is None:h,y,_=linear_anchored(w)
            h.push()
            missing={t for t in y if amount(t) in set(map(tuple,row))}
            h.add([y[t]==0 for t in sorted(missing)])
            assert h.check()==z3.unsat
            h.pop()
            s.add(z3.Or([sum(a[i] for i in u)==2 for u in row]))
        else:raise ValueError(kind)
    status=s.check()
    print(name,len(data['maps']),status,flush=True)
    assert status==z3.unsat

if __name__=='__main__':
    data=json.loads(gzip.decompress(CERT.read_bytes()))
    names=scope()
    assert len(names)==128
    assert set(data)==names
    names=sorted(names)
    if len(sys.argv)>1:
        start,step=map(int,sys.argv[1:])
        assert 0<=start<step
        names=names[start::step]
    for name in names:
        certify(name,data[name])
