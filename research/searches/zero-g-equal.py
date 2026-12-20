"""Equality in the mixed spoke bound."""
from itertools import product
import runpy
import z3
from pentagon_bank_more import here,b,ray_solver
base=runpy.run_path(str(here/'parity-five-one.py'))
P,Q=base['words']
w=P+Q

def init():
    b.tests=list(range(5))
    b.L={a: w[a[0] if a[1] == 1 else b.adj(a[0], -1)] for a in b.darts}
    b.H={(x,y):(1<<int(x))^(1<<int(y)) for x,y in product(P,repeat=2)}
    b.G={(x,y):b.H[b.L[x],b.L[y]] for x,y in product(b.darts,repeat=2)}
    b.rays={}
    for f in (0,1):
        for p in product(b.darts,repeat=2+f):
            r=[tuple(sorted((b.rev(a),c))) for a,c in zip(p,p[1:]+p[:f])]
            cnt=sum(b.G[e]!=0 for e in r)
            if cnt>1: continue
            if f:
                if any(b.budget(p)==tuple(sorted((i,b.adj(i,1),b.adj(i,2)))) for i in range(10)): continue
            else:
                if cnt and b.L[p[0]]==b.L[b.rev(p[-1])]:continue
                if any(p[0][0]==b.adj(p[1][0],d) for d in (-1,1)):continue
            if p==min(b.rings(p,f)):b.rays[f,p]=r
    for f in (0,1):
        for p in product(b.darts,repeat=3+f):
            r=[tuple(sorted((b.rev(a),c))) for a,c in zip(p,p[1:]+p[:f])]
            if any(b.G[e] for e in r):continue
            if not f and b.L[p[0]]==b.L[b.rev(p[-1])]:continue
            if p==min(b.rings(p,f)):b.rays[f,p]=r
    return b.keep(set(b.rays))

if __name__=="__main__":
    assert __debug__
    cells=base["systems"]()[0]
    stars=init()
    print(len(stars),flush=True)
    s,active,a=ray_solver(stars)
    base["tile_cycles"](s,active)
    s.add(z3.Or([active[st] for st in stars if st[0] and b.budget(st[1])==(0,1,8)
                 and not any(b.G[e] for e in b.rays[st])]))
    for eq in cells: s.add(z3.Or([sum(a[i] for i in p)!=q for q,p in eq]))
    status=s.check()
    print("stars",len(stars),"cells",len(cells),"uncovered",status)
    assert status==z3.unsat
