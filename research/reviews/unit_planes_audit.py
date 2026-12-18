"""Cross-check projected supports and terminal signed endpoint survivors."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
import json
from unit_seven_audit import expand, unsigned, ABC, ALL
from unit_planes import roots, unions, planes, lines, TARGET, fmt
from unit_seven import representatives, relabel
from unit_star_rank import G, change
from obtuse_four_oriented import Vertices, union
from sage.all import QQ, matrix


def dual(rows):
    a=matrix(QQ,[[s.count(i) for i in ABC] for s in rows])
    z=a.right_kernel_matrix().transpose()
    v=list((z*z.denominator()).rows())
    return {s:tuple(map(int,v[s[0]]+v[s[1]]+v[s[2]])) for s in ALL}


def rref(a,b):
    # Primitive echelon basis for a pair of rows, or empty for a line.
    i=next(i for i in range(len(a)) if a[i] or b[i])
    if not a[i]:
        a,b=b,a
    def clear(a,b,i):
        u=tuple(a[i]*y-b[i]*x for x,y in zip(a,b))
        g=gcd(*u)
        if g:
            if next(x for x in u if x)<0:
                g=-g
            return tuple(x//g for x in u)
    c=clear(a,b,i)
    if c:
        return clear(c,a,next(j for j,x in enumerate(c) if x)),c


def positive(d):
    # Directly project to two independent coordinates, allowing zero rows.
    v=list(set(d)-{(0,)*7})
    for i,j in combinations(range(7),2):
        test=[{(a[i]*b[j]>a[j]*b[i])-(a[i]*b[j]<a[j]*b[i]) for b in v} for a in v]
        if any(len(x)>1 for x in test):
            return all(len(x)==3 for x in test)
    return False


def planes5(root):
    d=dual(root)
    groups=defaultdict(set)
    nonzero=[t for t,v in d.items() if any(v)]
    zero={t for t,v in d.items() if not any(v)}
    for a,b in combinations(nonzero,2):
        key=rref(d[a],d[b])
        if key:
            groups[key].update((a,b))
    assert len(groups)==18453
    return {frozenset(ts|zero) for ts in groups.values() if positive(d[t] for t in ts)}


def partition_count(root):
    # In a pair of partitions a dependency is constant on each
    # connected component, with opposite signs in the two partitions.
    def gen(rest):
        if not rest:
            yield ()
        else:
            for a,b in combinations(rest[1:],2):
                for tail in gen([x for x in rest[1:] if x not in (a,b)]):
                    yield ((rest[0],a,b),)+tail
    count=Counter()
    for ps in gen(list(ABC)):
        components=[set(t) for t in root]
        for s in ps:
            neighbors=[p for p in components if p.intersection(s)]
            components=[p for p in components if p not in neighbors]+[set.union(*neighbors)]
        count[8-len(components)]+=1
    assert count=={4:1,5:54,6:1251,7:14094}


def audit(m):
    V=Vertices('0'*12)
    have,wants=unsigned()
    saved=defaultdict(set)
    counts=Counter()
    for k,root,H in roots(m):
        if m==4:
            partition_count(root)
        elif m==5:
            assert planes5(root)=={frozenset(u) for _,u,_ in planes(root,Counter())}
        else:
            d=dual(root)
            rays=defaultdict(set)
            for s,v in d.items():
                if any(v):
                    rays[tuple(x//gcd(*v) for x in v)].add(s)
            for v,ts in rays.items():
                neg=tuple(-x for x in v)
                if v<neg and neg in rays:
                    assert any(ts|rays[neg]<=set(legal) for _,legal,_ in lines(root,Counter()))
        places=[g for p in representatives(k,H) for g in relabel(p)]
        for need,legal,_ in {4:unions,5:planes,6:lines}[m](root,Counter()):
            ok5=dual(need) if m==5 else None
            if m==4:
                rank=matrix(QQ,[[t.count(i) for i in ABC] for t in need]).rank()
            else:
                rank=len(need)
            for g in places:
                mask=0
                for a,b,c in legal:
                    mask|=have[g[a]][g[b]][g[c]]
                for a,b,c in need:
                    for w in wants[g[a]][g[b]][g[c]]:
                        if w&mask==w:
                            break
                    else:
                        break
                else:
                    counts['endpoint']+=1
                    full=change(legal,g)
                    if any(len(set(t))==3 and t[-1]<5 for t in full):
                        continue
                    required=change(need,g)
                    mask=V.prune(union(V.eq[t] for t in full))
                    if not all(mask&V.eq[t] for t in required):
                        continue
                    counts['signed']+=1
                    if rank<7:
                        alive=[t for t in legal if mask&V.eq[tuple(sorted(g[x] for x in t))]]
                        if m==5:
                            if not positive(ok5[t] for t in alive):
                                continue
                        else:
                            d=dual(need)
                            entries=next((v for v in zip(*(d[t] for t in alive)) if any(v)),())
                            if not entries or min(entries)>=0 or max(entries)<=0:
                                continue
                    counts['projected']+=1
                    least,index=min((change(full,h),h) for h in G)
                    saved[fmt(least)].add(fmt(change(required,index)))
    target=json.loads((TARGET/f'unit-planes-{m}.json').read_text())
    assert {k:sorted(v) for k,v in saved.items()}==target['survivors']
    print(m,counts,len(saved),flush=True)


if __name__=='__main__':
    expand(3,3)
    expand(6,4)
    for m in (5,6,4):
        audit(m)
