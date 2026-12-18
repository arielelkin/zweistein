"""Variable delivery acute angles."""
from a2_flexible import *
import json
from pathlib import Path
@lru_cache(None)
def board(depth):
    p,c,s=a.scaffold(depth)
    sigs={i:tuple(len(s[a.corners(p[i])[x]]) for x in js) for i,(js,ns) in c.items()}
    edge=[(i,k,j,c[j][1].index(i)) for i,(_,ns) in c.items() for k,j in enumerate(ns) if j in c]
    return sigs,edge
def test(X,depth,strict=True,h=12):
    sigs,edges=board(depth)
    pool=tuple(set(X[1:4]+X[6:-1]))
    ok={d:{2*h-sum(row) for row in it.product(pool,repeat=d-1)} for d in (3,4)}
    sums={d:{2*h-sum(row) for row in it.product(pool,repeat=d-2)} for d in (3,4)}
    pal=[set(X[1:4]),set(X[6:-1])]
    cap=max(2*h-X[0]-X[0],2*h-X[5]-X[5])
    def local(d):
        for nq,arcs in specs(d,6):
            corners=tuple(X[arc[0][0]] for arc in arcs)
            if any(w not in ok[3] and w not in ok[4] for w in corners):continue
            if any(X[x[0]]>cap for arc in arcs for x in arc[1:] if len(x)==1):continue
            gaps=tuple(2*h-X[u[0]]-X[u[1]] for arc in arcs for u in arc[1:] if len(u)==2)
            if any(x not in pool for x in gaps):continue
            for send in (set(it.permutations([0]*nq+[1]*(2-nq))) if strict else [(0,0)]):
                if strict and any(x not in pal[k] for x,k in zip(gaps,send)):continue
                g=iter(zip(gaps,send))
                yield tuple((corners[j],tuple(next(g) if len(x)==2 else (-X[x[0]],int(strict and x[0]>=5)) for x in arc[1:]),corners[(j+1)%d]) for j,arc in enumerate(arcs))
    sets={}
    for d in (4,6,5):
        rows=set(local(d))
        for sig in set(sigs.values()):
            if len(sig)!=d:continue
            sets[sig]={t for t in rows if all(x[0] in ok[k] for x,k in zip(t,sig))}
            if not sets[sig]:return 'corner'
    live={i:sets[sig] for i,sig in sigs.items()}
    for full in (False,True):
        while True:
            change=False
            for i,k,j,h in edges:
                if full:
                    wanted=set()
                    ls=sums[sigs[i][k]]
                    rs=sums[sigs[i][(k+1)%len(sigs[i])]]
                    for l,t,r in {w[h] for w in live[j]}:
                        rev=tuple((-x,y) for x,y in t[::-1])
                        wanted.update((u-r,rev,v-l) for u in ls for v in rs)
                    rem={w for w in live[i] if w[k] in wanted}
                else:
                    wanted={tuple((-x,y) for x,y in w[h][1][::-1]) for w in live[j]}
                    rem={w for w in live[i] if w[k][1] in wanted}
                if not rem:return 'paired' if full else 'trace'
                if len(rem)!=len(live[i]):
                    change=True
                    live[i]=rem
            if not change:break
    return 'survive'
if __name__=='__main__':
    data=json.loads((Path(__file__).resolve().parents[1]/'certificates'/'a2-acute.json').read_text())
    for strict in (True,False):
        stats=Counter()
        for row,_ in data['metrics']:
            r=test(tuple(int(x,16) for x in row),9,strict)
            stats[r]+=1
            if r=='survive':print(row)
        print(strict,stats)
