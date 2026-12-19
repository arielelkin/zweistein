"""Enumerate row-restricted edge systems for opposite-cut hexagons."""
from itertools import product
from collections import Counter
import importlib
m=importlib.import_module("opposite-cut-axis-swap")
S=range(16)
def mask(it):
    return sum(1<<s for s in it)
def bits(w):
    while w:
        b=w&-w
        yield b.bit_length()-1
        w-=b

def prune(r):
    # r[d][i] gives possible j^1 at i+Dd. This makes each matrix symmetric.
    while True:
        t=[]
        for d in range(3):
            # j along d and k along d+1, k-j along d+2
            # R[d][i][j^1], R[d+1][i][k^1], R[d+2][j][k^1].
            def row(i):
                a=r[d][i]
                return mask(j for j in bits(a) if
                    r[d+1][i]&r[d+2][j^1] and
                    r[d+1][j]&r[d+2][i^1])
            t.append(tuple(map(row,S)))
        if not any(t[0]): return
        if tuple(t)==r[:3]: return r
        r=tuple(t)
        r+=tuple(tuple(sum(1<<(j^1) for j in bits(u[i^1])) for i in S) for u in t)

def rel(x,l,a):
    # bottom lengths and angle for pose i, top for i^1
    f=[(x[i^2],l[i&5],a[i]) for i in range(8)]
    f+=[(v,u,b) for u,v,b in f[:]]
    r=[tuple(mask(j for j in S if i//8==j//8 and x[(i&7)^(i>>3)^1]==x[(j&7)^(j>>3)^1]) for i in S)]
    for d in range(2):
        r.append(tuple(mask(j for j in S if f[i][d]==f[j][d] and
            (i//8==j//8==d or f[i][2]==f[j][2])) for i in S))
    return tuple(tuple(mask(j^1 for j in bits(u[i^1])) for i in S) for u in r)+tuple(r)

def lens(k,word=()):
    if len(word)==4:
        yield word[:2]*2+word[2:]*2
        return
    for v in range(k+1):
        yield from lens(max(k,v+1),word+(v,))

def mixed(t):
    return t and any(t[d][i]>>8 for d in (1,2) for i in range(8))

def solve(q,m,n,r=None):
    pending=[[] for _ in range(m*n)]
    for y,x in product(range(n),range(m)):
        for d,(dx,dy) in enumerate(((1,0),(0,1),(-1,1))):
            i=y*m+x
            if r is None and (x+dx<0 or x+dx>=m or y+dy>=n):
                continue
            j=((y+dy)%n)*m+(x+dx+(r or 0)*((y+dy)//n))%m
            pending[max(i,j)].append((i,j,d))
    w=[]
    def visit(i):
        if i==m*n: return tuple(w)
        for k in S:
            w.append(k)
            if all(q[d][w[a]]>>(w[b]^1)&1 for a,b,d in pending[i]):
                v=visit(i+1)
                if v: return v
            w.pop()
    return visit(0)

def run():
    pats=tuple(m.partitions())
    group=[tuple((i ^ (q if i & 4 else p)) ^ swap for i in range(8))
             for p,q,swap in product(range(4), range(4),(0,4))]
    axial=[x for x in pats if x==min(m.canon(x[i] for i in g) for g in group)]
    angles=[a for a in pats if a==m.canon(a[i^2] for i in range(8))]
    c=Counter()
    gates=[rel((0,)*8,(0,)*8,a) for a in angles]
    seen=set()
    for ix,x in enumerate(axial):
        if m.kill(x,tuple(range(8))): continue
        for l in lens(max(x)+1):
            c['pairs']+=1
            if len(set(x)&set(l))==0: continue
            c['eligible']+=1
            t=prune(rel(x,l,(0,)*8))
            if t:
                c['live']+=1
                if not mixed(t): continue
                c['mixed']+=1
                for a,g in zip(angles,gates):
                    v=tuple(tuple(i&j for i,j in zip(u,w)) for u,w in zip(t,g))
                    if v in seen: continue
                    seen.add(v)
                    q=prune(v)
                    if not mixed(q): continue
                    c['active']+=1
                    area=next((area for area in range(1,13)
                        for u in range(1,area+1) if area%u==0
                        for b in range(u) if solve(q,u,area//u,b)),None)
                    if area is None:
                        assert solve(q,5,5) is None, (x,l,a)
                        c['empty']+=1
                    else: c[area]+=1
        if ix%5==0: print(ix,c,flush=True)
    print(c)
    assert c == dict(pairs=150574,eligible=148924,live=54178,mixed=2176,
                     active=1532,empty=8) | {2:305,4:1092,6:86,8:40,12:1}
if __name__=='__main__': run()
