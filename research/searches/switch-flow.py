"""Partial seam model at four and five children."""
from itertools import product, permutations, combinations, combinations_with_replacement
from collections import defaultdict, Counter
from functools import cache
from pathlib import Path
SPECIAL=(0,4,8,11)
OUT=tuple(i for i in range(13) if i not in SPECIAL)

def skeleton(n,r):
    # Outer walk and inner face maps of simple planar graph with n
    # vertices, all on the outer face, whose length is r.
    def walks(v):
        if len(v)==r:
            if max(v)==n-1 and v[0]!=v[-1]:
                path=list(zip(v,v[1:]+v[:1]))
                if len(set(path))==r:yield v
            return
        for a in range(min(n,max(v)+2)):
            if a==v[-1]:continue
            if a in v:
                i=len(v)-1-v[::-1].index(a)
                if set(v[:i]) & set(v[i+1:]):continue
            yield from walks(v+(a,))
    for v in walks((0,)):
        # Edges forced by walk, plus any of the missing edges.
        edge={tuple(sorted((v[j-1],z))) for j,z in enumerate(v)}
        free=sorted(set(combinations(range(n),2))-edge)
        for k in range(min(3*n-3-r-len(edge),len(free))+1):
            for chords in combinations(free,k):
                adj=[[] for _ in range(n)]
                for u,w in edge|set(chords):
                    adj[u].append(w); adj[w].append(u)
                # Rotation at i is counterclockwise in its polygon.
                rots=[]
                for i,nbr in enumerate(adj):
                    d=len(nbr)
                    forced=[(v[j-1],v[(j+1)%r]) for j,z in enumerate(v) if z==i]
                    rr=[]
                    for seq in permutations(sorted(nbr)):
                        if seq[0]!=min(seq):continue
                        if all(seq[(seq.index(x)+1)%d]==y for x,y in forced):rr.append(seq)
                    rots.append(rr)
                for rot in product(*rots):
                    # (i,j) labels the corner before crossing side to j.
                    # At an outer arc the corner expands to the full arc.
                    ids={(u,v[(j+1)%r]):j for j,u in enumerate(v)}
                    if len(ids)!=r:continue
                    nxt=r
                    for i,ns in enumerate(rot):
                        for j in ns:
                            if (i,j) in ids:continue
                            a,b=i,j
                            while (a,b) not in ids:
                                ids[a,b]=nxt
                                a,b=b,rot[b][(rot[b].index(a)+1)%len(rot[b])]
                            nxt+=1
                    if nxt-r==len(edge)+k-n+1:
                        yield tuple(tuple(ids[i,j] for j in ns) for i,ns in enumerate(rot))

def layouts(r):
    # Thirteen marked corners plus inserted vertices on original sides.
    for s in range(r-4+1):
        for cut in combinations_with_replacement(range(13),s):
            cycle=[]
            new=13
            mandatory=[]
            for j in range(13):
                if j in SPECIAL:mandatory.append(len(cycle))
                cycle.append(j)
                for _ in range(cut.count(j)):
                    mandatory.append(len(cycle))
                    cycle.append(new)
                    new+=1
            for extra in combinations_with_replacement(range(13+s),r-4-s):
                at=sorted(mandatory+list(extra))
                chains=[tuple(cycle[i:e]+[cycle[e%len(cycle)]]) for i,e in zip(at,at[1:]+[len(cycle)])]
                yield s,tuple(chains)
def maps(n):
    for r in range(n,2*n-1):
        skels=list(skeleton(n,r))
        for s,chains in layouts(r):
            lens=tuple(len(c) for c in chains)
            for sk in skels:
                sizes=[sum(lens[j] if j<r else 1 for j in f) for f in sk]
                if min(sizes)<5:continue
                fs=tuple(tuple(y for j in f for y in (chains[j] if j<r else (j-r+s+13,))) for f in sk)
                if any(len(set(f))<len(f) for f in fs):continue
                if any(len(set(a)&set(b))>2 for a,b in combinations(fs,2)):continue
                choices=[]
                for i,f in enumerate(fs):
                    free=[p for p in f if p in SPECIAL or p>=13+s]
                    options=[w for j in range(len(f)-5+1) for w in combinations(free,j)]
                    choices.append(options)
                for flat in product(*choices):
                    flats=sum(flat,())
                    if len(flats)!=len(set(flats)):continue
                    true=tuple(a-len(ff) for a,ff in zip(sizes,flat))
                    if min(true)!=5 or len(set(true))>2:continue
                    yield tuple(map(len,chains)),fs,flat,true

if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):
        print(n,[len(list(skeleton(n,r))) for r in range(n,2*n-1)])
        c=Counter()
        for lens,fs,f,t in maps(n):
            c[len(lens),max(t),t.count(5)]+=1
        print(n,sum(c.values()),sorted(c.items()))
