"""Cut the common-side pentagon locus before trying heptagon orders."""
from itertools import combinations
from math import gcd
import json
from unit_census_run import target

def systems(k,d):
    for n,e in json.loads(target(k,d).read_text())[1]:
        yield tuple(n),tuple(map(tuple,e))

def vertices(n,e,d):
    # y=(angle-90)/30. Rows all give sum three.
    k=len(n)
    basis=[]
    for t in e:
        w=[t.count(i) for i in range(k)]+[-3]
        for p,r in basis:
            if w[p]: w=[r[p]*x-w[p]*y for x,y in zip(w,r)]
        if any(w):
            p=next(i for i,x in enumerate(w) if x)
            basis.append((p,w))
    assert len(basis)==k-d
    out=set()
    for active in combinations(range(k),d):
        tmp=basis.copy()
        for i in active:
            w=[int(a==i) for a in range(k+1)]
            for p,r in tmp:
                if w[p]: w=[r[p]*x-w[p]*y for x,y in zip(w,r)]
            if not any(w[:-1]): break
            p=next(i for i,x in enumerate(w) if x)
            tmp.append((p,w))
        else:
            v=[0]*k+[1]
            for p,r in reversed(tmp):
                val=-sum(x*y for x,y in zip(v,r))
                if val*r[p]<0: break
                if val%r[p]:
                    v=[x*abs(r[p]) for x in v]
                    v[p]=abs(val)
                else:
                    v[p]=val//r[p]
            else:
                h=gcd(*v)
                out.add(tuple(x//h for x in v))
    return [(v,sum(1<<j for j,x in enumerate(v) if not x)) for v in sorted(out)]

def combine(a,b,x,y):
    # a>0>b
    w=[a*j-b*i for i,j in zip(x,y)]
    h=gcd(*w)
    return tuple(i//h for i in w)

def cut(V,d,values,bit=0):
    # bit=0 equality, otherwise retain positive values
    pos=[]; neg=[]; out={}
    for (v,m),a in zip(V,values):
        if a>0: pos.append((a,v,m))
        elif a<0: neg.append((a,v,m))
        else: out[v]=m|bit
    if not pos or (not bit and not neg): return []
    if bit and not neg: return [(v,m if a else m|bit) for (v,m),a in zip(V,values)]
    for a,x,m in pos:
        if bit: out[x]=m
        for b,y,o in neg:
            if (m&o).bit_count()>=d-1:
                out[combine(a,b,x,y)]=(m&o)|bit
    return list(out.items())

def orders(V,p,d):
    # Increasing insertion, pruning infeasible strict inequalities.
    def insert(V,s,left,bit):
        if left:
            a=left[0]
            for j in range(len(s)+1):
                W=V
                if j: W=cut(W,d-1,[v[a]-v[s[j-1]] for v,_ in W],bit)
                if j<len(s) and W: W=cut(W,d-1,[v[s[j]]-v[a] for v,_ in W],2*bit)
                if W: yield from insert(W,s[:j]+(a,)+s[j:],left[1:],bit*4)
            return
        a,b,c,f,g=(i for i in s for _ in range(p.count(i)))
        if (a==b)!=(c==f) or (b==c)!=(f==g): return
        if a!=b: V=cut(V,d-1,[v[f]-v[c]-v[b]+v[a] for v,_ in V],bit)
        if g!=f and V: V=cut(V,d-1,[v[c]-v[b]-v[g]+v[f] for v,_ in V],2*bit)
        if V: yield (a,f,c,b,g),V
    yield from insert(V,(),sorted(set(p)),1<<12)
