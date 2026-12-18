"""Enumerate row spaces for positive rank-seven inventories with smaller extreme supports."""
from unit_seven import forms, representatives, relabel
from unit_star_rank import ALL, change, act, G, endpoint, span, closure, parts
from unit_star_crosscheck import endpoint as prune
from sage.all import QQ, matrix
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path
import sys
import json


def roots(m):
    if m==4:
        yield 0, tuple(tuple(range(i,i+3)) for i in range(0,12,3)), [()]
    if m==5:
        yield 3, ((0,0,1),(1,2,2),(3,4,5),(6,7,8),(9,10,11)), [(0,1,2),(2,1,0)]
    if m==6:
        for k,r in [(3,3),(6,4)]:
            for a,h in forms(k,r,Counter()):
                yield k,a,h


def proj(raw):
    A=matrix(QQ,[[t.count(i) for i in range(12)] for t in raw])
    assert 4<=A.rank()<=7
    dual=A.right_kernel_matrix().transpose()
    dual=dual*dual.denominator()
    v=list(dual.rows())
    return {t:tuple(map(int,v[t[0]]+v[t[1]]+v[t[2]])) for t in ALL}


def primitive(v):
    d=gcd(*v)
    return tuple(i//d for i in v) if d>1 else v


def neg(v):
    return tuple(-i for i in v)


def rays(raw):
    table=defaultdict(list)
    for t,b in proj(raw).items():
        table[primitive(b)].append(t)
    null=table.pop(next(p for p in table if not any(p)))
    return null,table


def wedge(a,b):
    return tuple(x*b[j]-y*a[j] for i,(x,y) in enumerate(zip(a,b)) for j in range(i))


def directions(r):
    # A finite set of directions must span its plane positively.
    if len(r)<3:
        return False
    a=next(iter(r))
    pair=next(((i,j) for i in range(len(a)) for j in range(i)
               if any(a[i]*b[j]!=a[j]*b[i] for b in r)),None)
    if pair is None:
        return False
    i,j=pair
    for a in r:
        d=[a[i]*b[j]-a[j]*b[i] for b in r]
        if min(d)>=0 or max(d)<=0:
            return False
    return True


def lines(raw,counts):
    null,r=rays(raw)
    for v in r:
        if v>neg(v) and neg(v) in r:
            counts['line']+=1
            yield raw,tuple(null+r[v]+r[neg(v)]),{v:r[v],neg(v):r[neg(v)]}


def planes(raw,counts):
    # Primitive nonzero wedges, up to sign, identify rational 2-planes.
    null,r=rays(raw)
    groups=defaultdict(set)
    for a,b in combinations(r,2):
        x=primitive(wedge(a,b))
        if any(x):
            groups[min(x,neg(x))].update([a,b])
    for g in groups.values():
        counts['plane']+=1
        g=sorted(g)
        if directions(g):
            counts['positive']+=1
            yield raw,tuple(null+[t for v in g for t in r[v]]),{v:r[v] for v in g}


def unions(raw,counts):
    # A second partition adds three dimensions, two, or one. If all
    # increases are at most one, three of the nontrivial ones suffice.
    small=[]
    for p in parts(tuple(range(12))):
        required=tuple(sorted(set(raw+p)))
        row=span(required)
        k=len(row)
        counts[f'union{k}']+=1
        if k==7:
            yield required,closure(row),{}
        if k==6:
            yield from lines(required,counts)
        if k==5:
            small.append(p)
    for a,b,c in combinations(small,3):
        required=tuple(sorted(set(raw+a+b+c)))
        row=span(required)
        if len(row)==7:
            counts['three']+=1
            yield required,closure(row),{}


def projections(m,group,present):
    active=[v for v,ts in group.items() if any(t in present for t in ts)]
    if not group:
        return True
    if m==5:
        return directions(active)
    return len(active)==2


def pentagon_conflict(allowed,g):
    return any(a<b<c and g[a]<5 and g[b]<5 and g[c]<5 for a,b,c in allowed)


def sweep(m,store):
    counts=Counter()
    slots=range(12)
    masks=[[[endpoint(tuple(sorted((i,j,h))))[0] for h in slots] for j in slots] for i in slots]
    requests=[[[endpoint(tuple(sorted((i,j,h))))[1] for h in slots] for j in slots] for i in slots]
    for k,raw,h in roots(m):
        places=[g for p in representatives(k,h) for g in relabel(p)]
        for need,legal,group in {4:unions,5:planes,6:lines}[m](raw,counts):
            counts['systems']+=1
            for g in places:
                counts['placed']+=1
                mask=0
                for a,b,c in legal:
                    mask|=masks[g[a]][g[b]][g[c]]
                for a,b,c in need:
                    for w in requests[g[a]][g[b]][g[c]]:
                        if w&mask==w:
                            break
                    else:
                        break
                else:
                    counts['endpoint']+=1
                    if pentagon_conflict(legal,g):
                        continue
                    counts['angle']+=1
                    required=change(need,g)
                    full=change(legal,g)
                    opts=prune(full,required)
                    if opts is None:
                        continue
                    counts['signed']+=1
                    inv=tuple(g.index(i) for i in slots)
                    active={act(t,inv) for t,_,_ in opts}
                    if not projections(m,group,active):
                        continue
                    counts['positive_signed']+=1
                    store(required,full)
        print(m,k,counts,flush=True)
    return dict(counts)


def fmt(stars):
    return ' '.join(''.join(format(i,'x') for i in t) for t in stars)


def parse(text):
    return tuple(tuple(int(i,16) for i in w) for w in text.split())


TARGET=Path(__file__).resolve().parents[1]/'certificates'


def run(m):
    # To reduce the stored size group equal legal sets before applying both dihedral actions.
    records=defaultdict(set)
    def remember(required,full):
        records[full].add(required)
    counts=sweep(m,remember)
    print('full',len(records),flush=True)
    merged=defaultdict(set)
    for full,needs in records.items():
        key,g=min((change(full,g),g) for g in G)
        merged[fmt(key)].update(fmt(change(need,g)) for need in needs)
    print('reduced',len(merged),sum(map(len,merged.values())),flush=True)
    data={'counts':counts,'survivors':{k:sorted(v) for k,v in sorted(merged.items())}}
    path=TARGET/f'unit-planes-{m}.json'
    if '--write' in sys.argv:
        path.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(path.read_text())


if __name__=='__main__':
    run(int(sys.argv[1]))
