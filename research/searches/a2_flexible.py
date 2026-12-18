"""Variable delivery counts."""
import a2_seam_exchange as a
import itertools as it
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def specs(d,ng):
    forw=[]
    for r in range(d+1):
        for own in it.combinations(range(d),2):
            for other in it.combinations(range(d),r):
                patterns = [[("+-","-+"),("+",)][i not in other] if i in own
                         else [("-" if i in other else "")] for i in range(d)]
                for states in it.product(*patterns):
                    word = "".join("." + s for s in states)
                    x,y=word.index("+"),word.rindex("+")
                    h=y-x
                    lens=(h,len(word)-h)
                    if any(l not in (4,ng-1) for l in lens):continue
                    kinds=tuple(int(l>4) for l in lens)
                    for flips in it.product((0,1),repeat=2):
                        tokens=[[] for _ in word]
                        for i,j,n,hand,k in zip((x,y),(y,x+len(word)),lens,flips,kinds):
                            inds=list(range(5*k,5*k+n+1))[::(1,-1)[hand]]
                            for t,u in enumerate(inds,i):tokens[t%len(word)].append(u)
                        arcs=[]
                        ix=0
                        for st in states:
                            n=len(st)+1
                            arcs.append(tuple(tuple(sorted(t)) for t in tokens[ix:ix+n]))
                            ix+=n
                        forw.append((sum(kinds),tuple(arcs)))
    return sorted(set(forw))

def words(d,ng):
    out=set()
    for nq,arcs in specs(d,ng):
        for snd in set(it.permutations(('P',)*nq+('Q',)*(2-nq))):
            g=iter(snd)
            out.add((nq,tuple(''.join(next(g) if len(t)==2 else 'pq'[t[0]>=5] for t in arc[1:]) for arc in arcs)))
    return sorted(out)

def solve(depth,ng,select):
    patch,cells,_=a.scaffold(depth)
    table={d:words(d,ng) for d in (4,5,6)}
    abc=sorted(set(t for row in table.values() for _,word in row for t in word))
    m=a.cp_model.CpModel()
    items={}
    groups={}
    for i,(js,nbrs) in cells.items():
        w=[m.new_int_var(0,len(abc)-1,'') for j in nbrs]
        g=select(i,js,nbrs,patch)
        if g not in groups:groups[g]=m.new_int_var(0,2,'')
        m.add_allowed_assignments([groups[g]]+w,[[nq]+[abc.index(t) for t in r] for nq,r in table[len(w)]])
        for x,j in zip(w,nbrs):
            if j in items:
                y=items[j][cells[j][1].index(i)]
                m.add_allowed_assignments([x,y],[(a,abc.index(t[::-1].swapcase())) for a,t in enumerate(abc) if t[::-1].swapcase() in abc])
        items[i]=w
    e=a.cp_model.CpSolver()
    e.parameters.num_search_workers=1
    e.parameters.max_deterministic_time=10
    s=e.solve(m)
    print(depth,ng,len(groups),e.status_name(s))
    if s==a.cp_model.OPTIMAL:
        print(Counter(e.value(k) for k in groups.values()))
        return {i:[abc[e.value(x)] for x in w] for i,w in items.items()}
