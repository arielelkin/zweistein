"""Simultaneous endpoint checks for all heptagon orders."""
from functools import lru_cache
from itertools import product, permutations, combinations
from unit_census_places import vertices, cut, orders
from unit_census import support_low

def perm(n):
    return [(0,)+s for s in permutations(range(1,n)) if s[0]<s[-1]]
PS,QS=perm(5),perm(7)
PERMS=[p+tuple(i+5 for i in q) for p in PS for q in QS]
assert len(PERMS)==4320

def init():
    # For every native signed slot record, collect opposite-end masks
    # by destination index.
    arr=[[0]*12 for i in range(24)]
    for bit,u in enumerate(PERMS):
        for v in (u[:5],u[5:]):
            for x,y in zip(v,v[1:]+v[:1]):
                arr[2*x][y]|=1<<bit
                arr[2*y+1][x]|=1<<bit
    return arr

STEPS=init()

def slot(i,j):
    return 24*min(i,j)+max(i,j)

@lru_cache(None)
def options(t):
    out=[]
    for a,b,c in product(*(range(2*i,2*i+2) for i in t)):
        out.append((slot(a,b^1),slot(b,c^1),slot(c,a^1)))
    return out


class End:
    def __init__(self,active,G):
        self.M=[0]*576
        self.contributions={}
        for i,j in G:
            for a,b in product((2*i,2*i+1),(2*j,2*j+1)):
                p=slot(a,b)
                masks=[]
                v=0
                A,B=STEPS[a],STEPS[b]
                for x,y in G:
                    w=A[x]&B[y]
                    if w:
                        v|=w
                        masks.append((slot(2*x+(a%2^1),2*y+(b%2^1)),w))
                    if x!=y and (w:=A[y]&B[x]):
                        v|=w
                        masks.append((slot(2*y+(a%2^1),2*x+(b%2^1)),w))
                self.M[p]=v
                self.contributions[p]=masks
        self.group=active

    def prune(self,mask,bases):
        M=self.M
        groups=self.group
        while mask:
            S=[0]*576
            used=[0]*12
            rem=[]
            actual=[]
            for g in groups:
                present=0
                live=[]
                for t,opts in g:
                    sets=[]
                    for i,j,k in opts:
                        u=M[i]&M[j]&M[k]&mask
                        if u:
                            present|=u
                            S[i]|=u; S[j]|=u; S[k]|=u
                            for h in t: used[h]|=u
                            sets.append((i,j,k))
                    if sets: live.append((t,sets))
                actual.append(present)
                rem.append(live)
            v=0
            for bs in bases:
                z=mask
                for j in bs: z&=actual[j]
                v|=z
            mask&=v
            for u in used: mask &=u
            if not mask: break
            N=[0]*576
            same=True
            for i,ls in self.contributions.items():
                m=M[i]&mask
                if m:
                    v=0
                    for j,w in ls: v|=S[j]&w
                    N[i]=v
                    if m!=v&mask: same=False
            if same: return mask
            M=N; groups=rem
        return 0


def cycle(v):
    return min(w[i:]+w[:i] for w in (v,v[::-1]) for i in range(len(v)))

@lru_cache(1024)
def repmask(p,q):
    # Keep one dihedral representative even with repeated labels.
    def kept(p,ps):
        z={}
        for i,w in enumerate(ps):
            v=cycle(tuple(p[j] for j in w))
            z.setdefault(v,i)
        return z
    out={}
    a=kept(p,PS); b=kept(tuple(i for i,t in enumerate(q) for _ in range(t)),QS)
    z=sum(1<<j for j in b.values())
    for P,i in a.items(): out[P]=z<<(360*i)
    return out


def test(n,e,d,s):
    bases=[]
    for h in range(len(n)-d,len(e)+1):
        for r in combinations(range(len(e)),h):
            if any(set(bs)<=set(r) for bs in bases): continue
            if support_low(n,[e[j] for j in r],d): bases.append(r)
    if not bases: return
    V=vertices(n,e,d)
    assert V
    labels=tuple(i for i,a in enumerate(n) for _ in range(a))
    for p in sorted(set(combinations(labels,5))):
        if len(set(p)) not in (3,5) or any(p.count(i)>2 for i in p): continue
        a,b,c,f,g=p
        W=cut(V,d,[v[a]+v[b]+v[c]+v[f]+v[g]-3*v[-1] for v,m in V])
        if not W: continue
        s['sets']+=1
        q=tuple(i for i,x in enumerate(n) for _ in range(x-p.count(i)))
        ordermask=repmask(p,tuple(q.count(i) for i in sorted(set(q))))
        mask=0
        for P,U in orders(W,p,d):
            mask|=ordermask[cycle(P)]
        if not mask: continue
        s['ordered']+=mask.bit_count()
        t=p+q
        idx=[tuple(i for i,x in enumerate(t) if x==j) for j in range(len(n))]
        active=[[(row,options(row)) for row in sorted(set(tuple(sorted(r)) for r in product(*(idx[i] for i in star))))] for star in e]
        G=sorted({(a,b) for g0 in active for r,z in g0 for a,b in combinations(r,2)})
        B=End(active,G)
        live=B.prune(mask,bases)
        s['signed']+=live.bit_count()
        while live:
            x=(live&-live)
            live-=x
            u=PERMS[x.bit_length()-1]
            yield tuple(t[j] for j in u)
