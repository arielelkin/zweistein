"""Star and neighbor counts when two indexed corners meet every triple."""
from collections import defaultdict
import json

import z3

from pentagon_high_partner import arcs, opposite, rev, shift
from pentagon_six_lengths import amount, check, ring_set, search, words


def candidates(w):
    triples=ring_set(w,3)
    marks=[(i,j) for i in range(5) for j in range(5,10) if all(any(a in (i,j) for a,d in t) for t in triples)]
    if not marks:return None
    return {t for t in triples|ring_set(w,4) if all(sum(a in m for a,d in t)==4-len(t) for m in marks) and
             not (len(t)==4 and any(sum(a==i for a,d in t)==2 and sum(a==(i-i%5+(i+1)%5) for a,d in t)==2 for i in range(10)))}

def prune(stars):
    while True:
        if len({a for t in stars for a,d in t})<10:return set()
        found={e for t in stars for e in arcs(t)}
        kept={t for t in stars if all(opposite(e,5) in found for e in arcs(t))}
        if stars==kept:return stars
        stars=kept


def balance(stars,w):
    ss=sorted(stars)
    s=z3.Solver()
    m=z3.Real('q')
    s.add(m>0)
    a=z3.Reals(' '.join('a%d'%i for i in range(10)))
    for i,v in enumerate(a):
        s.add(0<v,v<1,v+a[i-i%5+(i-1)%5]!=1)
    s.add(sum(a[:5])==3,sum(a[5:])==3)
    for b in (0,5):
        for i in range(5):
            j,k,l,r,h=[b+(i+x)%5 for x in range(5)]
            if w[j]==w[h] and w[k]!=w[r]:
                s.add(z3.Or(a[k]!=a[h],a[l]!=a[r]))
            if w[j]==w[l]:
                s.add(a[j]+a[l]!=1,a[k]+a[r]!=1)
    d=defaultdict(list);b=defaultdict(list)
    var={}
    for j,w in enumerate(ss):
        v=z3.Real('w%d'%j)
        var[w]=v
        s.add(v>=0,z3.Implies(v>0,sum(a[i] for i,h in w)==2))
        for i,h in w:d[i].append(v)
        for e in arcs(w):b[e].append(v)
    for i in range(10):s.add(sum(d[i])==(1 if i<5 else m))
    for e in b:s.add(sum(b[e])==sum(b[opposite(e,5)]))
    return s,a,var


def coronas(s,var):
    # For each occurrence in a link, read previous neighbour and following
    # neighbour with the center face positive. Record the neighbour's state
    # at the start of each side of the center face.
    pairs=defaultdict(list)
    for t,v in var.items():
        for k,(i,h) in enumerate(t):
            prev,nxt=t[k-1],t[(k+1)%len(t)]
            if h<0:prev,nxt=rev((prev,nxt))
            j,d=prev
            pairs[i,(shift(j,d,5),d),nxt].append(v)
    # Enumerate all consistent cyclic lists of five edge neighbors.
    cnt=0
    for b in (0,5):
        supp=defaultdict(list)
        def walk(i,q):
            nonlocal cnt
            if i==b+5:
                if q[-1]!=q[0]:return
                f=z3.Real('co%d'%cnt);cnt+=1
                s.add(f>=0)
                for k in range(5):supp[b+k,q[k],q[k+1]].append(f)
                return
            for j,u,v in pairs:
                if i==j and (not q or q[-1]==u):
                    walk(i+1,q+[v] if q else [u,v])
        walk(b,[])
        for r in pairs:
            if b<=r[0]<b+5:s.add(sum(pairs[r])==sum(supp[r]))
    return cnt


def run(w):
    stars=prune(candidates(w))
    if not stars:return ('empty',0,[])
    s,a,var=balance(stars,w)
    cells=[]
    co=0
    while True:
        status=s.check()
        if status==z3.unsat:return ('ok',co,cells)
        if status==z3.unknown:return ('timeout',co,cells)
        m=s.model()
        av=[m.eval(v).as_fraction() for v in a]
        support={amount(t) for t,v in var.items() if m.eval(v).as_fraction()}
        use={amount(t) for t in stars if sum(av[i] for i,d in t)==2}
        gl=search(w,support,4,500) or search(w,support,8,4000) or search(w,use,8,4000)
        if not gl:
            if not co and len(stars)<100:
                co=coronas(s,var)
                if co==0:co=-1
                continue
            gl=search(w,support,14,23000) or search(w,use,14,23000)
        if not gl:return ('bad',co,cells)
        used=check(w,*gl)
        cells.append(gl)
        assert set(used)<=use
        s.add(z3.Or([sum(a[i] for i in u)!=2 for u in used]))
        if len(cells)>=50:return ('stop',co,cells)


if __name__ == '__main__':
    data = {}
    for w in words(5):
        if candidates(w) is None:
            continue
        status, co, cells = run(w)
        assert status in ('ok', 'empty'), (status, w)
        data[''.join(map(str, w))] = dict(status=status, coronas=co, cells=cells)
    assert len(data) == 154
    print(json.dumps(data, sort_keys=True))
