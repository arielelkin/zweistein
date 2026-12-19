"""Variable hub assignments on the square fan, with Cairo angles."""
from collections import Counter
from itertools import product
from functools import lru_cache

def partitions(w=()):
    if len(w)==8:
        yield w
        return
    for i in range(max(w,default=-1)+2):
        yield from partitions(w+(i,))

def solve(p,same):
    sectors=[]
    for i in (0,1):
        a,b,c,d=p[4*i:4*i+4]
        sectors.extend([(a,b,c,i*(1-same),d),(b,a,d,i*(1-same),c)])
    tiles=set()
    for w in product(sectors,repeat=4):
        pairs=list(zip(w,w[1:]+w[:1]))
        if all(x[4]==y[0] for x,y in pairs):
            tiles.add(tuple((x[2],x[3],y[1]) for x,y in pairs))
    while tiles:
        bands={s for t in tiles for s in t}
        new={t for t in tiles if all(s[::-1] in bands for s in t)}
        if new==tiles:
            break
        tiles=new
    if not tiles: return 'core'
    tiles=sorted(tiles)
    @lru_cache(None)
    def grid(L,wrap):
        adj=[]
        for i in range(L*L):
            row=[]
            for d,(a,b) in enumerate(((1,0),(0,1),(-1,0),(0,-1))):
                x,y=i%L+a,i//L+b
                if wrap or (0<=x<L and 0<=y<L):
                    row.append((d,x%L+L*(y%L)))
            adj.append(row)
        @lru_cache(None)
        def supports(t,d):
            colors={tiles[i][d][::-1] for i in t}
            return frozenset(i for i,v in enumerate(tiles) if v[(d+2)%4] in colors)
        def rec(state,queue):
            while queue:
                i=queue.pop()
                for d,j in adj[i]:
                    new=state[j]&supports(state[i],d)
                    if not new: return False
                    if new!=state[j]:
                        state[j]=new
                        queue.append(j)
            ix=[i for i,t in enumerate(state) if len(t)>1]
            if not ix: return True
            i=min(ix,key=lambda i:len(state[i]))
            for k in state[i]:
                new=state.copy()
                new[i]=frozenset([k])
                if rec(new,[i]): return True
            return False
        return rec([frozenset(range(len(tiles)))]*len(adj),list(range(len(adj))))
    for L in range(2,7):
        if grid(L,True): return ('torus',L)
        if not grid(L,False): return ('empty',L)
    return 'left'
if __name__=='__main__':
    stats=Counter()
    for p in partitions():
        for same in (0,1):
            result=solve(p,same)
            if result=='left': print(p,same)
            stats[result]+=1
    print(stats)
