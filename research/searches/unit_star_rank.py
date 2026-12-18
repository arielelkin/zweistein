"""Finite gate for a common side length and positive star row rank at most six."""
from collections import Counter
from itertools import combinations as choose, combinations_with_replacement as multisets, product
from functools import lru_cache
import json
from pathlib import Path
import sys
from obtuse_four import (N, NEXT, PREV, Sweep, substitute, extend, either,
                         encode, stars_of, ROOT, equation, verify_torus)
from unrestricted_obtuse import corner_sets

TARGET = Path(__file__).resolve().parents[1]/'certificates'/'unit-star-rank.json'
WORDS = ((0,)*5,(0,)*7)
ALL = list(multisets(N,3))
G = [tuple((a+i*h)%5 for i in range(5))+tuple(5+(b+i*k)%7 for i in range(7))
     for a,b,h,k in product(range(5),range(7),(-1,1),(-1,1))]


def parts(slots):
    if not slots:
        yield ()
        return
    for i,j in choose(slots[1:],2):
        for rest in parts(tuple(x for x in slots[1:] if x!=i and x!=j)):
            yield ((slots[0],i,j),)+rest


def act(t, g):
    return tuple(sorted(g[i] for i in t))


def change(stars, g):
    return tuple(sorted(act(t,g) for t in stars))


def canonical_parts(k):
    for slots in choose(N,k):
        images = [(act(slots,g),g) for g in G]
        if min(images)[0]!=slots:
            continue
        stabilizer = [g for s,g in images if s==slots]
        for p in parts(tuple(i for i in N if i not in slots)):
            if all(change(p,g)>=p for g in stabilizer):
                yield slots+sum(p,())


def span(rows):
    s = ()
    for t in rows:
        s = extend(s,substitute(s,t))
        assert s is not None
    return s


def closure(s):
    # Recover all 3-multisets in the span by adding images of singletons
    # modulo the span. All rows have weight 3, hence the RHS follows.
    d = 1
    for i,r in s:
        d *= r[i]
    vectors = [d*1000000007**j for j in N]
    for i,r in s:
        vectors[i] = -sum(v*v0 for j,(v,v0) in enumerate(zip(r,vectors)) if j!=i)//r[i]
    possible = {}
    for i,v in enumerate(vectors):
        possible.setdefault(v,[]).append(i)
    return tuple((i,j,k) for i,j in multisets(N,2) for k in possible.get(-vectors[i]-vectors[j],())
                 if j<=k and not substitute(s,(i,j,k)))


def specifications(m):
    # First m rows are a candidate extreme cover. Additional rows
    # supplement it to the full span of the positive support.
    if m==4:
        root = next(parts(tuple(N)))
        yield 0,root
        small = []
        for p in parts(tuple(N)):
            common = len(set(p)&set(root))
            if common==4:
                continue
            if common==0 and not any(set(a+b)==set(c+d)
                    for a,b in choose(root,2) for c,d in choose(p,2)):
                continue
            rows = root+p
            if common==2:
                small.append(p)
            yield 0,rows
        for p,q in choose(small,2):
            yield 0,root+p+q
    if m==5:
        root = ((0,0,1),(1,2,2),(3,4,5),(6,7,8),(9,10,11))
        for g in ((0,1,2),(1,0,2),(0,2,1)):
            base = change(root,g+tuple(range(3,12)))
            yield 3,base
            for t in ALL:
                yield 3,base+(t,)
    if m==6:
        for k in (3,6):
            tails = next(parts(tuple(range(k,12))))
            for r in choose(multisets(range(k),3),6-len(tails)):
                if all(sum(r,()).count(i)>=2 for i in range(k)):
                    yield k,r+tails


@lru_cache(None)
def endpoint(t):
    # Necessary local test. Each star uses one of two sides on each
    # corner toward the next sector. Track the opposite-end slot pairs.
    def code(a,b):
        return 1 << (12*min(a,b)+max(a,b))
    a,b,c = t
    pairs = code(a,b)|code(b,c)|code(c,a)
    opts = []
    for h in product((NEXT,PREV),repeat=3):
        inv = tuple(PREV if k==NEXT else NEXT for k in h)
        opts.append(either(code(h[j][t[j]],inv[j-1][t[j-1]]) for j in range(3)))
    return pairs,opts


def endpoint_test(ts,needed):
    mask = either(endpoint(t)[0] for t in ts)
    return all(any(m & mask==m for m in endpoint(t)[1]) for t in needed)


def run(m):
    sweep = Sweep(WORDS)
    counts = Counter()
    for k,raw in specifications(m):
        s = span(raw)
        assert len(s)<=6
        ts = closure(s)
        assert set(raw)<=set(ts)
        counts['systems']+=1
        for g in maps(k):
            counts['placed']+=1
            needed = set(change(raw,g))
            stars = frozenset(change(ts,g))
            if not endpoint_test(stars,needed):
                continue
            counts['endpoint']+=1
            mask = sweep.reduce(either(sweep.eq[t] for t in stars))
            if not all(mask&sweep.eq[t] for t in needed):
                continue
            counts['reduced']+=1
            keep = sweep.crowns(mask)
            if not keep:
                continue
            occurs = set().union(*(corner_sets(WORDS,h,r) for h,cr in enumerate(keep) for r in cr))
            if not needed<=occurs:
                continue
            counts['crowns']+=1
            sp = ROOT
            for t in sorted(needed):
                sp = extend(sp,substitute(sp,t))
                if sp is None:
                    break
            if sp is None:
                continue
            if any(w<=stars for w in sweep.known):
                counts['reuse']+=1
                continue
            result = sweep.solve(stars,keep)
            if result:
                hands,partners = result
                verify_torus(WORDS,equation(stars),hands,partners)
                eq = stars_of(hands,partners)
                sweep.known[eq]=encode(hands,partners)
                counts[str(len(hands))]+=1
            else:
                sweep.pending.append([''.join(format(i,'x') for i in t) for t in sorted(needed)])
                counts['pending']+=1
    print('done',m,counts,flush=True)
    return dict(counts=dict(counts),quotients=list(sweep.known.values()),pending=sweep.pending)


@lru_cache(None)
def maps(k):
    return list(canonical_parts(k))


if __name__=='__main__':
    data = {}
    for m in (6,5,4):
        data[str(m)] = run(m)
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
