"""Variable delivery routing certificates and a fixed-count contradiction."""
from a2_flexible import words,solve,a,Counter
from functools import lru_cache
from pathlib import Path
import json
import sys

@lru_cache(None)
def options(d,ng,fixed):
    return {w for nq,w in words(d,ng) if not fixed or nq==d-4}

def prune(cells,ng=6,fixed=True,split=()):
    live={i:options(len(ns),ng,fixed) for i,ns in cells.items()}
    for i,k,t in split:
        live[i]={w for w in live[i] if w[k]==t}
    track=[]
    if not all(live.values()):return True,track
    while True:
        t=0
        for i,ns in cells.items():
            for k,j in enumerate(ns):
                if j not in cells:continue
                h=cells[j].index(i)
                ok={w[h][::-1].swapcase() for w in live[j]}
                new={w for w in live[i] if w[k] in ok}
                if len(new)==len(live[i]):continue
                track.append((i,j,len(new)))
                if not new:return True,track
                t+=1
                live[i]=new
        if not t:return False,live

def eliminate(cells,ng,split=()):
    dead,live=prune(cells,ng,False,split)
    if dead:return len(live)
    labels=[]
    for i,ns in cells.items():
        for k,j in enumerate(ns):
            if j not in cells:continue
            ts={w[k] for w in live[i]}
            if len(ts)>1:
                labels.append((len(ts),len(live[i]),i,k,sorted(ts)))
    assert labels
    _,_,i,k,ts=min(labels)
    return [i,k,[[t,eliminate(cells,ng,split+((i,k,t),))] for t in ts]]

def core(d,ng,fixed):
    cells={i:ns for i,(_,ns) in a.scaffold(d)[1].items()}
    assert prune(cells,ng,fixed)[0]
    for i in sorted(cells):
        small={j:ns for j,ns in cells.items() if j!=i}
        if prune(small,ng,fixed)[0]:cells=small
    _,track=prune(cells,ng,fixed)
    print(ng,fixed,len(cells),len(track))
    return {'cells':cells,'reductions':track}

def verify_witness(d,sol):
    cells={i:ns for i,(_,ns) in a.scaffold(d)[1].items()}
    assert set(sol)==set(cells)
    census=Counter()
    for i,ns in cells.items():
        w=tuple(sol[i])
        assert w in options(len(ns),6,False)
        nq=''.join(w).count('P')
        census[nq]+=1
        for k,j in enumerate(ns):
            if j in cells:assert w[k]==sol[j][cells[j].index(i)][::-1].swapcase()
    print(census)
if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'certificates'/'a2-routing.json'
    if sys.argv[1:]==['--check']:
        sol={int(i):w for i,w in json.loads(path.read_text())['assignment'].items()}
    else:
        assert not sys.argv[1:]
        sol=solve(11,6,lambda i,j,n,p:i)
    verify_witness(11,sol)
    data={'assignment':sol,'fixed':core(9,6,True)}
    for ng in range(8,12):
        cells={i:ns for i,(_,ns) in a.scaffold(8)[1].items()}
        if prune(cells,ng,False)[0]:data[str(ng)]=core(8,ng,False)
    cells={i:ns for i,(_,ns) in a.scaffold(8)[1].items()}
    data['7']=eliminate(cells,7)
    print('branch string bytes',len(str(data['7'])))
    raw=json.dumps(data,sort_keys=True,indent=1)+'\n'
    if sys.argv[1:]:assert path.read_text()==raw
    else:path.write_text(raw)
