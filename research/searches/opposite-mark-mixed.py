"""Exploration: arbitrary opposite marked angles, mixed rows."""
from itertools import combinations_with_replacement,product
from collections import Counter
import importlib
r=importlib.import_module("opposite-cut-rows")
m=r.m
S=range(16)
pairs=list(combinations_with_replacement(range(8),2))
def flats():
    # Coordinates on the two zero-sum subspaces
    v=[tuple((i==j)-(i//4==j//4 and i%4==3) for j in (0,1,2,4,5,6)) for i in range(8)]
    def add(a,b):
        return tuple(x+y for x,y in zip(a,b))
    seen=set()
    def walk(w):
        code=sum(1<<i for i,u in enumerate(w) if not any(u))
        if code in seen: return
        seen.add(code)
        for t in set(w):
            if not any(t): continue
            j=next(j for j,b in enumerate(t) if b)
            walk([tuple(t[j]*x-u[j]*y for x,y in zip(u,t)) if u[j] else
                  tuple(t[j]*x for x in u) for u in w])
    walk([add(v[i],v[j]) for i,j in pairs])
    return sorted(seen)
def lengths():
    pats=tuple(m.partitions())
    group=[tuple((i ^ (q if i & 4 else p)) ^ swap for i in range(8))
             for p,q,swap in product(range(4), range(4),(0,4))]
    axial=[x for x in pats if x==min(m.canon(x[i] for i in g) for g in group)]
    seen=set()
    for ix,x in enumerate(axial):
        for l in r.lens(max(x)+1):
            if not set(x)&set(l): continue
            t=r.prune(r.rel(x,l,(0,)*8))
            if not r.mixed(t) or t in seen: continue
            seen.add(t)
            yield x,l,t
        if ix%10==0: print('lengths',ix,len(seen),flush=True)

def gates():
    fs=flats()
    allbits=(1<<len(fs))-1
    eq={p:sum(1<<j for j,f in enumerate(fs) if f>>b&1) for b,p in enumerate(pairs)}
    def gate(d,i,j):
        if not d: return allbits
        u,v=i//8==d-1,j//8==d-1
        a,b=(i&7)^1,(j&7)^1
        w=allbits
        if not v: w &= eq[tuple(sorted((a,b^2)))]
        if not u: w &= eq[tuple(sorted((b,a^2)))]
        return w
    return allbits,{(d,i,j):gate(d,i,j) for d,i,j in product(range(3),S,S)}

def run():
    full,G=gates()
    ctr=Counter()
    for x,l,q in lengths():
        edges={(d,i,j):G[d,i,j] for d in range(3) for i in S for j in r.bits(q[d][i])}
        def key(d,i,j):
            return (d,i,j) if d<3 else (d-3,i^1,j^1)
        def supports(d,i,j):
            return [(key(d+1,i,k),key(d+2,j^1,k)) for k in r.bits(q[d+1][i]&q[d+2][j^1])]
        tests={e:(supports(*e),supports(e[0],e[2],e[1])) for e in edges}
        while True:
            changed=False
            for e in edges:
                s=edges[e]
                for pairs_ in tests[e]:
                    valid=0
                    for a,b in pairs_: valid|=edges[a]&edges[b]
                    s&=valid
                if s!=edges[e]:
                    changed=True
                    edges[e]=s
            if not changed: break
        todo=0
        for (d,i,j),s in edges.items():
            if (i^j)&8: todo|=s
        ctr['tables']+=1
        ctr['cases']+=todo.bit_count()
        while todo:
            b=todo&-todo
            t=tuple(tuple(r.mask(j for j in r.bits(q[d][i]) if edges[d,i,j]&b) for i in S) for d in range(3))
            sol=next(((u,v,h,w) for area in range(1,13) for u in range(1,area+1) if area%u==0
                for v in [area//u] for h in range(u) if (w:=r.solve(t,u,v,h))),None)
            if sol:
                u,v,h,w=sol
                ok=full
                for y,i in product(range(v),range(u)):
                    for d,(dx,dy) in enumerate(((1,0),(0,1),(-1,1))):
                        a=y*u+i
                        j=((y+dy)%v)*u+(i+dx+h*((y+dy)//v))%u
                        ok &= edges[d,w[a],w[j]^1]
                assert ok&b
                ctr[u*v]+=(todo&ok).bit_count()
            else:
                ok=full
                for e,s in edges.items():
                    if not s&b: ok&=~s
                if r.solve(t,5,5):
                    ctr['residue']+=(todo&ok).bit_count()
                    print('residue',x,l,b.bit_length()-1,t,flush=True)
                else: ctr['empty']+=(todo&ok).bit_count()
            todo &= ~ok
        if ctr['tables']%50==0: print(ctr,flush=True)
    print(ctr)
if __name__=="__main__": run()
