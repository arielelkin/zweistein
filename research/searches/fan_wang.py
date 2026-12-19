"""Finite binary sector test. Python 3, no imports beyond the standard library."""
from itertools import product, combinations_with_replacement
from functools import lru_cache
from collections import Counter

def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit

def rotations(w):
    return [w[i:]+w[:i] for i in range(len(w))]

pairs=list(combinations_with_replacement(range(4),2))
def mates(m,x,y):
    return m >> pairs.index(tuple(sorted((x,y)))) & 1

def profiles(m):
    return all(not (mates(m,i,j) and mates(m,j,k) and mates(m,k,h)) or mates(m,h,i)
               for i,j,k,h in product(range(4),repeat=4))

@lru_cache(None)
def board(n,L,wrap):
    adj=[]
    if n==3:
        adj=[[] for i in range(2*L*L)]
        for i in range(L*L):
            for d,(x,y) in enumerate([(0,0),(1,0),(0,1)]):
                p=i%L+x
                q=i//L+y
                if wrap or (p<L and q<L):
                    j=p%L+L*(q%L)+L*L
                    adj[i].append((d,j))
                    adj[j].append((d,i))
        return adj
    for i in range(L*L):
        offsets=[(1,0),(0,1)] if n==4 else [(1,0),(0,1),(-1,1)]
        off=offsets+[(-x,-y) for x,y in offsets]
        moves=[]
        for d,(x,y) in enumerate(off):
            p=i%L+x
            q=i//L+y
            if wrap or (0<=p<L and 0<=q<L):
                moves.append((d,p%L+L*(q%L)))
        adj.append(moves)
    return adj

def trial(n,strict):
    words=list(product(range(2),repeat=n))
    necklaces=[w for w in words if w==min(rotations(w))]
    orbits=[sum(1<<words.index(v) for v in set(rotations(w))) for w in necklaces]
    def side(w,d):
        return 2*w[d]+w[(d+1)%n]
    valid=[m for m in range(1,1024) if not strict or profiles(m)]
    stats=Counter()
    left=[]
    for m in valid:
        supports=[[sum(1<<i for i,v in enumerate(words) if mates(m,x,side(v,(d+n//2)%n if n!=3 else d))) for x in range(4)] for d in range(n)]
        allowed=[[supports[d][side(w,d)] for w in words] for d in range(n)]
        @lru_cache(None)
        def neighbors(d,mask):
            result=0
            for i in bits(mask):
                result |= allowed[d][i]
            return result
        def grid(mask,L,wrap):
            adj=board(n,L,wrap)
            def dfs(state,queue):
                while queue:
                    i=queue.pop()
                    for d,j in adj[i]:
                        new=state[j]&neighbors(d,state[i])
                        if not new:
                            return False
                        if new!=state[j]:
                            state[j]=new
                            queue.append(j)
                if all(v.bit_count()==1 for v in state):
                    return True
                i=min((i for i,v in enumerate(state) if v.bit_count()>1),key=lambda i:state[i].bit_count())
                for k in bits(state[i]):
                    child=state.copy()
                    child[i]=1<<k
                    if dfs(child,[i]):
                        return True
                return False
            return dfs([mask]*len(adj),list(range(len(adj))))
        good=[]
        bad=[]
        for r in sorted(range(1,1<<len(orbits)),key=int.bit_count):
            if any(u&r==u for u in good):
                stats['superset']+=1
                continue
            if any(u&r==r for u in bad):
                stats['subset']+=1
                continue
            mask=sum(orbits[i] for i in bits(r))
            for L in range(2,7):
                if grid(mask,L,True):
                    stats['torus',L]+=1
                    good.append(r)
                    break
                if not grid(mask,L,False):
                    stats['empty',L]+=1
                    bad.append(r)
                    break
            else:
                left.append((r,m))
    print(n,strict,len(valid),stats,len(left),left[:20],flush=True)

if __name__=='__main__':
    trial(4,True)
    trial(4,False)
    trial(3,False)
