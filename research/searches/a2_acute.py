"""15-degree A2 chord search. Angles listed starting at the head of the unit edge."""
from collections import Counter
import itertools as it
import sys
import json
from pathlib import Path
from functools import lru_cache

def words(n):
    for w in it.product(range(5,12),repeat=n):
        if (min(w[0],w[-1])>=8 and w[0]+w[-1]<=19 and
                sum(w)==12*(n-2) and w<=w[::-1]):
            yield w

def options(p,q,receive):
    # receive is a pair of angle words. Flanks numbered 0..3 P / 4..8 Q.
    for reverse in (False,True):
        left,right=(0,len(p)-1)
        ends=(0,len(q)-1) if reverse else (len(q)-1,0)
        gaps=tuple(24-p[i]-q[j] for i,j in zip((left,right),ends))
        if all(g in w[1:-1] for g,w in zip(gaps,receive)):
            yield ends

def allowed(p,q):
    a=tuple(options(p,p,(q,q)))
    b=tuple(options(q,q,(p,p)))
    c=tuple((s,r) for r in ((p,q),(q,p)) for s in options(p,q,r))
    if a and b and c:
        return a,b,c

def offset(w):
    return 0 if len(w)==5 else 4

def restrictions(p,q,ends,r):
    for i,j,w in zip((0,len(p)-1),ends,r):
        g=24-p[i]-q[j]
        l=offset(p)+(i and i-1)
        h=offset(q)+(j and j-1)
        yield tuple(((l,offset(w)+k-(1-f)),(h,offset(w)+k-f))
                    for k in range(1,len(w)-1) if w[k]==g for f in (0,1))

def glue(blocks,restr):
    out=set()
    for b in blocks:
        for alt in restr:
            t=b
            for i,j in alt:
                if t[i]!=t[j]:
                    lo,hi=sorted((t[i],t[j]))
                    t=tuple(lo if x==hi else x for x in t)
            out.add(t)
    return out

def partitions(p,q,mode):
    a,b,c=mode
    allsets=set()
    for se,te,(ue,r) in it.product(a,b,c):
        rows=[*restrictions(p,p,se,(q,q)),*restrictions(q,q,te,(p,p)),*restrictions(p,q,ue,r)]
        blocks={tuple(range(9))}
        for row in sorted(set(rows),key=len):
            blocks=glue(blocks,row)
        allsets.update(blocks)
    # sparsest equalities first
    groups=[]
    for b in sorted(allsets,key=lambda t:(-len(set(t)),t)):
        if not any(all(b[i]==b[j] for i,j in enumerate(z)) for z in groups):
            groups.append(b)
    return groups

def scan(stats):
    n=stats['angles']
    for p,q in it.product(words(5),words(6)):
        n['pairs']+=1
        mode=allowed(p,q)
        if not mode:continue
        n['gaps']+=1
        parts=partitions(p,q,mode)
        stats['glued'].update(len(set(t)) for t in parts)
        yield p,q,parts

from sage.all import NumberField, PolynomialRing, QQ, AA, matrix, vector
z=PolynomialRing(QQ,"z").gen()
F=NumberField(z**4-4*z**2+1,"z",embedding=(2+AA(3).sqrt()).sqrt())
z=F.gen()
assert z>1 and z*z>3 and -F.one()<0
cos=[F.one(),z/2]
for k in range(2,24):
    cos.append(z*cos[-1]-cos[-2])
dirs=[(cos[i],cos[(6-i)%24]) for i in range(24)]

@lru_cache(None)
def rays(w):
    return tuple(dirs[k%24] for k in it.accumulate(12-t for t in w))

def det(v,w):
    return v[0]*w[1]-v[1]*w[0]

@lru_cache(None)
def zonotope(w,b):
    # unit included as last ray
    a=rays(w)
    r=[tuple(sum(a[i][k] for i,t in enumerate(b) if t==j) for k in (0,1))
       for j in sorted(set(b))]
    r=[v for v in r if any(v)]
    if not r:return False
    if all(det(r[0],x)==0 for x in r):
        if r[0][1]!=0:return False
        return abs(2+3*sum(x for x,y in r)) < sum(abs(x) for x,y in r)
    for v in r:
        vals=[det(v,x) for x in r]
        if abs(3*sum(vals)-2*v[1])>=sum(abs(x) for x in vals):return False
    return True

def simplify(b):
    return tuple(b.index(x) for x in b)

def step(stats):
    n=stats['projected']
    for p,q,parts in scan(stats):
        for b in parts:
            if not zonotope(p,b[:4]) or not zonotope(q,simplify(b[4:])):continue
            n[len(set(b))]+=1
            yield p,q,b

def interior(ineq):
    # each row is c0+c1*t1+...>0
    lower=[]
    upper=[]
    both=[]
    for row in ineq:
        if not any(row[1:]):
            if row[0]<=0:return None
            continue
        if row[-1]==0:
            both.append(row[:-1])
        else:
            (lower if row[-1]>0 else upper).append(-row[:-1]/row[-1])
    if len(ineq[0])==1:return vector(F,[1])
    assert lower and upper
    x=interior(both+[r-l for r in upper for l in lower])
    if x is None:return None
    y=(max(a.dot_product(x) for a in lower)+min(b.dot_product(x) for b in upper))/2
    return vector(F,[*x,y])

def affine(p,q,b):
    rows=[]
    for w in (p,q):
        o=offset(w)
        rows.extend([v[-1],*(sum(v[i] for i in range(len(w)-1) if b[i+o]==j) for j in sorted(set(b)))]
                    for v in zip(*rays(w)))
    ker=matrix(F,rows).right_kernel().basis_matrix()
    if not ker.nrows() or not ker[0,0]:return
    assert ker[0,0]==1 and not any(ker.column(0)[1:])
    e,*s=ker.columns()
    x=interior([a-e for a in s]+[2*e-a for a in s])
    if x is None:return
    vals=[s[sorted(set(b)).index(t)] for t in b]
    assert all(1<w.dot_product(x)<2 for w in vals)
    return vals,x

def metrics(stats):
    counts=stats['normalized_dimension']
    for p,q,b in step(stats):
        a=affine(p,q,b)
        if a is not None:
            v,x=a
            counts[len(x)-1]+=1
            yield p,q,b,v,x

from a2_seam_exchange import scaffold,SPEC,corners

@lru_cache(None)
def board(depth):
    patch,cells,stars=scaffold(depth)
    sigs={i:tuple(len(stars[corners(patch[i])[j]]) for j in js) for i,(js,nbrs) in cells.items()}
    checks=[(i,k,j,cells[j][1].index(i)) for i,(js,nbrs) in cells.items() for k,j in enumerate(nbrs) if i<j and j in cells]
    return sigs,checks

def valid(p,q,depth):
    sigs,checks=board(depth)
    a=p+q
    pal=set(p[1:-1]+q[1:-1])
    ok={d:{24-sum(t) for t in it.product(pal,repeat=d-1)} for d in (3,4)}
    def patterns(d):
        for states,flips,arcs in SPEC[d]:
            endpoints=tuple(a[arc[0][0]] for arc in arcs)
            trace=[]
            for arc in arcs:
                tr=tuple(24-a[x[0]]-a[x[1]] if len(x)==2 else -a[x[0]] for x in arc[1:])
                if any(t>0 and t not in pal for t in tr):break
                trace.append(tr)
            else: yield endpoints,tuple(trace)
    # chord angles <180, so both resulting gaps are always positive
    pool={}
    for d in (4,5,6):
        choices=set(patterns(d))
        for sig in set(sigs.values()):
            if len(sig)==d:
                arr=[t for v,t in choices if all(x in ok[y] for x,y in zip(v,sig))]
                if not arr:return 'corner'
                pool[sig]=set(arr)
    live={i:pool[s] for i,s in sigs.items()}
    while True:
        modified=False
        for i,k,j,h in checks:
            for x,r,y,s in ((i,k,j,h),(j,h,i,k)):
                right={tuple(-w for w in t[s][::-1]) for t in live[y]}
                sub={t for t in live[x] if t[r] in right}
                if not sub:return 'trace'
                if len(sub)<len(live[x]):
                    live[x]=sub
                    modified=True
        if not modified:return 'live'

def angular_pairs(p,q,depth):
    sigs,checks=board(depth)
    a=p+q
    pal=set(p[1:-1]+q[1:-1])
    ok={d:{24-sum(t) for t in it.product(pal,repeat=d-1)} for d in (3,4)}
    sums={d:{24-sum(t) for t in it.product(pal,repeat=d-2)} for d in (3,4)}
    def patterns(d):
        for states,flips,arcs in SPEC[d]:
            endpoints=tuple(a[arc[0][0]] for arc in arcs)
            trace=[]
            for i,arc in enumerate(arcs):
                tr=tuple(24-a[x[0]]-a[x[1]] if len(x)==2 else -a[x[0]] for x in arc[1:])
                if any(t>0 and t not in pal for t in tr):break
                trace.append((endpoints[i],tr,endpoints[(i+1)%d]))
            else: yield tuple(trace)
    pool={}
    for d in (4,5,6):
        choices=set(patterns(d))
        for sig in set(sigs.values()):
            if len(sig)==d:
                arr=[t for t in choices if all(x[0] in ok[y] for x,y in zip(t,sig))]
                if not arr:return 'corner'
                pool[sig]=set(arr)
    live={i:pool[s] for i,s in sigs.items()}
    while True:
        modified=False
        for i,k,j,h in checks:
            for x,r,y,s in ((i,k,j,h),(j,h,i,k)):
                right=set()
                for w,z,v in {t[s] for t in live[y]}:
                    opp=tuple(-k for k in z[::-1])
                    right.update((a-v,opp,b-w) for a in sums[sigs[x][r]] for b in sums[sigs[x][(r+1)%len(sigs[x])]])
                sub={t for t in live[x] if t[r] in right}
                if not sub:return 'trace'
                if len(sub)<len(live[x]):
                    live[x]=sub
                    modified=True
        if not modified:return 'live'

def add(p,q):
    return p[0]+q[0],p[1]+q[1]
def sub(p,q):
    return p[0]-q[0],p[1]-q[1]
def polygon(w,lengths):
    pts=[(F.one(),F.zero())]
    for (x,y),t in zip(rays(w),[*lengths,1],strict=True):
        pts.append(add(pts[-1],(x*t,y*t)))
    assert pts[0]==pts[-1]
    return pts[:-1]
def pose(poly,anchor,dest,hand,direction):
    x,y=direction
    return [add(dest,(x*u-hand*y*v,y*u+hand*x*v)) for u,v in (sub(t,poly[anchor]) for t in poly)]
def separated(p,q):
    return any(all(det(sub(b,a),sub(c,a))<=0 for c in y)
               for x,y in ((p,q),(q,p)) for a,b in zip(x,x[1:]+x[:1]))
def positive(poly):
    assert all(det(sub(b,a),sub(c,a))>0 for a,b in zip(poly,poly[1:]+poly[:1]) for c in poly if c not in (a,b))
    return poly
def acute():
    p=(8,5,10,5,8)
    q=(8,5,11,5,8,11)
    b=(0,0,2,3,0,5,6,3,0)
    v,x=affine(p,q,b)
    lengths=[e.dot_product(vector(F,[1,QQ(5)/4])) for e in v]
    assert all(1<u<2 for u in lengths) and len(set(lengths))==5 and lengths[0]==QQ(5)/4
    protos=[positive(polygon(w,h)) for w,h in ((p,lengths[:4]),(q,lengths[4:]))]
    patches=[]
    for i,j in ((0,0),(0,1),(1,1)):
        f=[protos[i],positive(pose(protos[j],0,(0,0),1,dirs[12]))]
        choices=[]
        for k,r in ((0,-1),(-1,0)):
            dest=f[0][k]
            assert dest==f[1][r]
            flanks={f[0][1 if k==0 else -2],f[1][1 if r==0 else -2]}
            options=[]
            for t,poly in enumerate(protos):
                for anchor,hand,turn in it.product(range(len(poly)),(-1,1),range(24)):
                    g=pose(poly,anchor,dest,hand,dirs[turn])
                    if {g[anchor-1],g[(anchor+1)%len(g)]}!=flanks:continue
                    g=positive(g[::hand])
                    if all(separated(x,g) for x in f):options.append((t,g))
            choices.append(options)
        count=0
        for (u,g),(v,h) in it.product(*choices):
            faces=f+[g,h]
            if not all(separated(a,b) for a,b in it.combinations(faces,2)):continue
            kinds=[i,j,u,v]
            assert sorted(kinds)==[0,0,1,1]
            patches.append(dict(kinds=kinds,faces=[[[str(x),str(y)] for x,y in poly] for poly in faces]))
            count+=1
        assert count
    return dict(angles=[p,q],lengths=list(map(str,lengths)),patches=patches)

def record():
    stats={k:Counter() for k in ('angles','glued','projected','normalized_dimension','rejected','metric_rejected')}
    survivors={}
    for p,q,b,v,x in metrics(stats):
        survivors.setdefault((p,q),[]).append(''.join(map(str,b)))
    cases=[]
    trace=[]
    for p,q in it.product(words(5),words(6)):
        if not allowed(p,q):continue
        reason=valid(p,q,8)
        if reason=='live':
            assert angular_pairs(p,q,8)=='trace'
            reason='paired'
        stats['rejected'][reason]+=1
        trace.append(reason[0])
        if (p,q) in survivors:
            stats['metric_rejected'][reason]+=1
            cases.append([''.join(format(t,'x') for t in p+q),survivors[p,q]])
    assert len(cases)==len(survivors)
    return dict(counts=stats,metrics=cases,rejection=''.join(trace),acute=acute())

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'certificates'/'a2-acute.json'
    result=record()
    raw=json.dumps(result,sort_keys=True,indent=1)+'\n'
    if sys.argv[1:]==['--check']:
        assert raw==path.read_text()
    else:
        assert not sys.argv[1:]
        path.write_text(raw)
    print(result['counts'])
    print(len(result['metrics']),'metric angle pairs,',len(result['acute']['patches']),'acute packings')
