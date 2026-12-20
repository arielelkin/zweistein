"""Incidence linear tests on all partial Hat dissections of orders 4 and 5."""
from pathlib import Path
from runpy import run_path
from collections import defaultdict, Counter
from itertools import product
from math import gcd
from functools import cache
import sys
flow=run_path(Path(__file__).with_name('switch-flow.py'))

def norm(row):
    d=gcd(*row)
    if not d:return row
    if next(u for u in row if u)<0:d=-d
    return tuple(x//d for x in row) if d!=1 else row

def reduce(r,a,i):
    if not r[i]:return r
    return norm(tuple(u*a[i]-v*r[i] for u,v in zip(r,a)))

def basis(state,rows):
    data=dict(state)
    for r in rows:
        for i,a in data.items():r=reduce(r,a,i)
        if not any(r[:-1]):
            if r[-1]:return None
            continue
        i=next(i for i,v in enumerate(r) if v)
        r=norm(r)
        for j,c in data.items():data[j]=reduce(c,r,i)
        data[i]=r
    return tuple(sorted(data.items()))

def vec(n,d):
    v=[0]*n
    for i,w in d:v[i]+=w
    return tuple(v)

def vector(n,ids,target):
    return vec(n,[(i,1) for i in ids]+[(-1,target)])

def geometry(fs,flat):
    # Every boundary step occurs only once among all directed fragments.
    edges={(p,f[(j+1)%len(f)]) for f in fs for j,p in enumerate(f)}
    boundary={a:b for a,b in edges if (b,a) not in edges}
    assert len(boundary)>=13
    na=len(boundary)
    assert set(boundary)==set(range(na))
    slot={tuple(sorted(e)):i for i,e in enumerate(sorted(set(tuple(sorted(e)) for e in edges)))}
    ae=[]
    le=[]
    reduced=[]
    stars=defaultdict(list)
    for i,f in enumerate(fs):
        pts=[p for p in f if p not in flat[i]]
        reduced.append(pts)
        for j,a in enumerate(pts):
            b=pts[(j+1)%len(pts)]
            stars[a].append((i,j))
            t=f.index(a)
            parts=[]
            while True:
                u,v=f[t],f[(t+1)%len(f)]
                parts.append(slot[tuple(sorted((u,v)))])
                if v==b:break
                t=(t+1)%len(f)
            le.append((parts,(i,j),0))
    for j in range(13):
        parts=[]
        a=j
        while True:
            b=boundary[a];parts.append(slot[tuple(sorted((a,b)))])
            if b<13:break
            a=b
        assert b==(j+1)%13
        le.append((parts,(-1,0) if j in (0,4,5,8,9,12) else None,0 if j in (0,4,5,8,9,12) else 2 if j==2 else 1))
    # projection with one variable for each indexed outgoing length, one b
    all_slots=sorted({e for _,e,_ in le if e is not None})
    symbols={e:len(slot)+i for i,e in enumerate(all_slots)}
    n=1+len(slot)+len(all_slots)
    matrix=[vec(n,[(j,1) for j in parts]+([(symbols[e],-1)] if e is not None else [])+[(-1,c)]) for parts,e,c in le]
    table=basis((),matrix)
    if table is None:return
    relations=[]
    positive=[]
    for j,row in table:
        cols=tuple((u,v,row[symbols[u,v]]) for u,v in all_slots if row[symbols[u,v]])
        if j>=len(slot):relations.append((cols,row[-1]))
        elif not any(row[j+1:len(slot)]):positive.append((cols,row[-1]))
    for p,w in stars.items():
        target=(240,90,120,120,270,120,90,120,270,120,90,240,90)[p] if p<13 else 180 if p<na else 360
        drift=(0,1,0,0,-1,0,1,0,-1,0,1,0,-1)[p] if p<13 else 0
        target-=180*sum(p in g for g in flat)
        ae.append((tuple((i,t,1) for i,t in w)+(((-1,0,-drift),) if drift else ()),target))
    return ae,relations,positive

@cache
def expressions(A,n):
    if A is None:return None
    d=dict(A)
    out=[]
    for i in range(n-1):
        if i not in d:
            out.append(vec(n,[(i,1)]))
        else:
            r=d[i]
            if r[i]!=1:return None
            out.append(tuple(-v if j<n-1 and j!=i else v if j==n-1 else 0 for j,v in enumerate(r)))
    return tuple(out)

def good(A,L,q):
    # Unit pivots give integral affine formulas for many early passes.
    if A is None or L is None:return False
    n=q+7
    for i,r in A:
        if sum(bool(x) for x in r[:-1])==1:
            if i==n-2:
                if abs(r[-1])>=90*r[i]:return False
            elif r[-1]<=0 or r[-1]>=180*r[i]:return False
    for i,r in L:
        if all(v>=0 for v in r[:-1]) and r[-1]<=0:return False
    a=expressions(A,n)
    l=expressions(L,n)
    if a is None:return True
    def summ(i,j,t):
        return a[i][-1]+a[j][-1]==t and all(u+v==0 for u,v in zip(a[i][:-1],a[j][:-1]))
    for off,m in ((0,5),(5,q)):
        for j in range(m):
            if m==5:
                if summ(off+j,off+(j-1)%m,180):return False
                if l and summ(off+j,off+(j-2)%m,180):
                    if l[off+j]==l[off+(j-2)%m] or l[off+(j-1)%m]==l[off+(j-3)%m]:return False
                    if l[off+j]==l[off+(j-1)%m] and l[off+(j-2)%m]==l[off+(j-3)%m] and a[off+j][-1] in (60,90,120) and not any(a[off+j][:-1]):return False
            if m==6 and l:
                if l[off+j]==l[off+(j-3)%m] and all(sum(xx)==t for xx,t in zip(zip(*(a[off+(j-g)%m] for g in range(3))),vec(n,[(-1,360)]))):return False
                if all(l[off+i]==l[off+(i-1)%m] and a[off+i]==vec(n,[(-1,120)]) for i in (j,(j-2)%m,(j-4)%m)):return False
    return True

def scans(fs,fl,sz,data,drift):
    q=max(sz)
    N=q+7
    kinds=[tuple(int(s!=5) for s in sz)] if q>5 else [(0,)+s for s in product((0,1),repeat=len(sz)-1) if any(s)]
    ae,le,positive=data
    # Assign longer boundary arcs first.
    weights=[sum(1 for c,t in ae if len([1 for i,j,z in c if i>=0])==1 and any(i==h for i,j,z in c)) for h in range(len(fs))]
    order=sorted(range(len(fs)),key=lambda i:(-weights[i],i))
    rounds={i:k for k,i in enumerate(order)}
    rounds[-1]=-1
    def schedule(eqs):
        out=[[]for _ in fs]
        for c,t in eqs:
            k=max(rounds[i] for i,j,z in c)
            out[max(0,k)].append((c,t))
        return out
    aeq=schedule(ae);leq=schedule(le)
    base=[vector(N,range(5),540),vector(N,range(5,5+q),180*(q-2))]
    if not drift:base.append(vector(N,[-2],0))
    A0=basis((),base)
    for col in kinds:
        lookup_a={-1:(N-2,)};lookup_l={-1:(N-2,)}
        variants=[]
        visited=set()
        for i in order:
            m=sz[i];b=5*col[i]
            opts=[]
            for j,h in (product(range(m),(1,-1)) if col[i] in visited else [(0,1)]):
                opts.append((tuple(b+(j+h*t)%m for t in range(m)),tuple(b+(j+h*t-(h<0))%m for t in range(m))))
            variants.append(opts)
            visited.add(col[i])
        def convert(rows,lookup):
            return [vec(N,[(lookup[i][j],z) for i,j,z in c]+[(-1,t)]) for c,t in rows]
        def branch(k,A,L):
            if k==len(order):
                for v in convert(positive,lookup_l):
                    for i,r in L:
                        if v[i]:v=tuple(u*r[i]-w*v[i] for u,w in zip(v,r))
                    if all(z>=0 for z in v[:-1]) and v[-1]<=0:return
                yield col,dict(lookup_a),A,L
                return
            i=order[k]
            for a,l in variants[k]:
                lookup_a[i]=a;lookup_l[i]=l
                A1=basis(A,convert(aeq[k],lookup_a))
                if A1 is None:continue
                L1=basis(L,convert(leq[k],lookup_l))
                if good(A1,L1,q):yield from branch(k+1,A1,L1)
        yield from branch(0,A0,())

def main(n,drift):
    counts=Counter()
    for z,(_,fs,f,t) in enumerate(flow['maps'](n)):
        data=geometry(fs,f)
        if not data:continue
        for col,l,A,L in scans(fs,f,t,data,drift):
            counts[z]+=1
            if True:
                print(z,fs,f,col,l,A,L,flush=True)
        if z%100==0:print("status",z,sum(counts.values()),len(counts),flush=True)
    print("summary",n,z+1,counts,sum(counts.values()),flush=True)
if __name__=='__main__':
    for n in sys.argv[2:]:main(int(n),int(sys.argv[1]))
