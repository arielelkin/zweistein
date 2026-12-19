"""Exploration of same-role contacts between hexagons with opposite marks."""
from itertools import product
from collections import Counter
import importlib
m=importlib.import_module("opposite-cut-axis-swap")
S=range(8)

def mates(z, rel):
    # z and rel commuting involutions on color classes
    if len(rel)==len(z):
        yield rel
        return
    i=next(i for i in z if i not in rel)
    for j in z:
        if j in rel: continue
        if i==z[i] and j!=z[j] or i!=z[i] and j==z[j]: continue
        yield from mates(z,rel|{i:j,j:i,z[i]:z[j],z[j]:z[i]})

def kill(x,z):
    tri={(a,b,c) for a,b,c in product(S,repeat=3)
        if x[a^1]==x[b] and x[b^3]==x[c^2] and z[a^1]>>c&1}
    while tri:
        ab={(b^1,a^1) for a,b,c in tri}
        bc={(c^1,b^1) for a,b,c in tri}
        ac={(c^1,a^1) for a,b,c in tri}
        kept={(a,b,c) for a,b,c in tri if (a,b) in ab and (b,c) in bc and (a,c) in ac}
        if kept==tri: return tri
        tri=kept

def run():
    pats=tuple(m.partitions())
    group=[tuple((i ^ (q if i & 4 else p)) ^ swap for i in S)
             for p,q,swap in product(range(4), range(4),(0,4))]
    axial=[x for x in pats if x==min(m.canon(x[i] for i in g) for g in group)]
    zs=[]
    for z in pats:
        if z!=m.canon(z[i^2] for i in S): continue
        flip={z[i]:z[i^2] for i in S}
        for match in mates(flip,{}):
            if any((match[z[i]]==z[i])!=(match[z[i^1]]==z[i^1]) or
                    (match[z[i]]==z[i^2] and match[z[i]]!=z[i]) for i in S):
                continue
            zs.append(tuple(sum(1<<j for j in S if z[j]==match[z[i]]) for i in S))
    print(len(zs),len(set(zs)),flush=True)
    stats=Counter()
    for ix,x in enumerate(axial):
        for z in zs:
            t=kill(x,z)
            if not t: stats[0]+=1;continue
            w=m.find_period(t)
            if w is None:
                print('residue',x,z,len(t),flush=True)
                stats[-1]+=1
            else: stats[w[0]*w[1]]+=1
        if ix%20==0: print(ix,stats,flush=True)
    print(stats)
if __name__=='__main__': run()
