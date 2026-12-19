"""Generate abstract orbits of six-bit lists and test all masks in parallel."""
from itertools import product
from functools import reduce
from operator import or_

def options(C):
    result = {}
    codes = {}
    for d, flip, *w in product(range(2),repeat=8):
        u,v = tuple(w[:3]),tuple(w[3:])
        a,b = sum(u)+u[1],sum(v)+v[1]
        if (a+b != C if flip else a != b): continue
        if not flip and u[0]==u[2] and (len(set(u))==1 or u!=v): continue
        k = min((d,u,v),(1-d,u[::-1],v[::-1]),
                (d^1^flip,v,u),(d^flip,v[::-1],u[::-1]))
        category = 2 if not flip else (d^(u[0]^v[0]) if C==3 else 0)
        code = codes.setdefault((category,k),len(codes))
        result.setdefault((d,u),[]).append((d^flip,v,code))
    assert len(codes)==11+C
    groups=[sum(1<<j for (c,k),j in codes.items() if c==g)
            for g in range(C-1)]
    return result,[m for m in range(1<<len(codes)) if all(m&g for g in groups)]

def test(C, tests):
    rules,masks=options(C)
    counts=[len(masks)]
    for width,wrap in tests:
        allbits=(1<<len(masks))-1
        accepted=[sum(1<<i for i,m in enumerate(masks) if m>>j&1) for j in range(11+C)]
        edges={}
        for d,h in product(range(2),repeat=2):
            for u in product(range(2),repeat=width):
                def join(i,lower,hand,s):
                    if i >= (width if wrap else width-2):
                        if wrap and lower[width:]!=lower[:len(lower)-width]: return
                        for tail in product(range(2),repeat=max(0,width-len(lower))):
                            yield (hand,h^1,(lower+tail)[:width]),s
                        return
                    for e,v,c in rules.get((d,(u+u)[i:i+3]),[]):
                        if hand!=None and (hand!=e or lower[i]!=v[0]): continue
                        if s&accepted[c]:
                            yield from join(i+2,lower[:i]+v,e,s&accepted[c])
                edges[d,h,u]=[a for prefix in product(range(2),repeat=h)
                              for a in join(h,prefix,None,allbits)]
        live={p:allbits for p in edges}
        while True:
            new={p:reduce(or_,(s&live[q] for q,s in arcs),0) for p,arcs in edges.items()}
            if live==new: break
            live=new
        possible=reduce(or_,live.values(),0)
        masks=[m for i,m in enumerate(masks) if ((possible>>i)&1)!=wrap]
        counts.append(len(masks))
    print(C,counts,flush=True)
    assert not masks

test(2,[(2,1),(4,1),(7,0),(6,1)])
test(3,[(4,1),(7,0),(8,1),(12,1),(9,0)])
