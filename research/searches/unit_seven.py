"""Extreme supports with seven rows, on twelve common-length native slots."""
from collections import Counter
from itertools import combinations_with_replacement as multisets, permutations
from functools import lru_cache
from unit_star_rank import maps, span, closure
from sage.all import QQ, matrix, vector


def columns(k,r):
    # Transpose residual multiset matrix. Each column has >=2 indices.
    types=[[] for i in range(r)]
    for size in range(2,3*r-2*k+3):
        for t in multisets(range(r),size):
            types[t[0]].append((t,tuple(t.count(i) for i in range(r))))
    def make(caps,used,remaining,low):
        if not remaining:
            if not any(caps):
                yield used
            return
        a=next(i for i,c in enumerate(caps) if c)
        limit=sum(caps)-2*(remaining-1)
        for t,need in types[a]:
            if len(t)>limit:
                break
            if t<low:
                continue
            res=tuple(x-y for x,y in zip(caps,need))
            if min(res)>=0:
                yield from make(res,used+(t,),remaining-1,t)
    yield from make((3,)*r,(),k,())


def forms(k,r,counts):
    row_perms=list(permutations(range(r)))
    seen=set()
    for c in columns(k,r):
        counts['column_lists']+=1
        if c in seen:
            continue
        autos=[]
        for g in row_perms:
            img=tuple(tuple(sorted(g[i] for i in t)) for t in c)
            norm=tuple(sorted(img))
            seen.add(norm)
            if norm==c:
                autos.append(img)
        counts['abstract']+=1
        M=matrix(QQ,[[t.count(i) for t in c] for i in range(r)])
        if M.rank()!=r:
            continue
        try:
            w=M.transpose().solve_right(vector(QQ,[1]*k))
        except ValueError:
            continue
        if min(w)<=0:
            continue
        counts['positive']+=1
        # Enumerate column permutations mapping c to a row permutation of c.
        def indices(img,used=()):
            if len(used)==k:
                yield used
            else:
                for j,t in enumerate(c):
                    if j not in used and img[len(used)]==t:
                        yield from indices(img,used+(j,))
        sym=sorted({h for img in autos for h in indices(img)})
        rows=tuple(tuple(j for j,t in enumerate(c) for _ in range(t.count(i))) for i in range(r))
        yield rows+tuple(tuple(range(i,i+3)) for i in range(k,12,3)),sym
    assert len(seen)==counts['column_lists']


def representatives(k,group):
    # Put target labels onto columns, smallest label first. Choose one
    # remaining column per orbit under the pointwise stabilizer of the prefix.
    arr=[-1]*k
    def fill(H,j):
        if j==k:
            yield tuple(arr)
            return
        for i in range(k):
            if arr[i]<0 and all(g[i]>=i for g in H):
                arr[i]=j
                yield from fill([g for g in H if g[i]==i],j+1)
                arr[i]=-1
    yield from fill(group,0)


from math import factorial
from pathlib import Path
from unit_star_rank import endpoint, change, ALL, WORDS
from unit_star_crosscheck import endpoint as signed, missing_pentagon
from obtuse_four import extend, substitute, Sweep, either, encode
import json
import sys
from base64 import b64decode
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reviews'))
from obtuse_four_oriented import quotient as verify


def quotient(data):
    h,b=data.split('.')
    return verify('0'*12,[{'+':1,'-':-1}[i] for i in h],b64decode(b,validate=True))


TARGET=Path(__file__).resolve().parents[1]/'certificates'/'unit-seven.json'


def relabel(p):
    for g in maps(len(p)):
        yield tuple(g[i] for i in p)+g[len(p):]


def exact_closure(raw):
    A=matrix(QQ,[[t.count(i) for i in range(12)] for t in raw])
    assert A.rank()==7
    dual=A.right_kernel_matrix().transpose()
    v=list(dual.rows())
    allowed=tuple((a,b,c) for a,b,c in ALL if not v[a]+v[b]+v[c])
    assert allowed==closure(span(raw))
    return allowed


def sweep_form(k,raw,sym,counts,passed):
    allowed=exact_closure(raw)
    # P membership determines the polygon sum equations. Repeated
    # elimination only once per assignment of the five P labels.
    slots=range(12)
    @lru_cache(None)
    def feasible(p):
        if any(a<b<c and a in p and b in p and c in p for a,b,c in allowed):
            return False
        space=span(raw)
        row=[int(i in p) for i in slots]+[1]
        for j,r in space:
            row=[r[j]*x-row[j]*y for x,y in zip(row,r)]
        if any(row):
            space=extend(space,tuple(row))
        return space is not None
    bits=[[[endpoint(tuple(sorted((i,j,h))))[0] for h in slots] for j in slots] for i in slots]
    requests=[[[endpoint(tuple(sorted((i,j,h))))[1] for h in slots] for j in slots] for i in slots]
    cases=0
    for p in representatives(k,sym):
        cases+=1
        for g in relabel(p):
            counts['placed']+=1
            if not feasible(frozenset(i for i in slots if g[i]<5)):
                continue
            counts['angle']+=1
            mask=0
            for i,j,h in allowed:
                mask|=bits[g[i]][g[j]][g[h]]
            for i,j,h in reversed(raw):
                for demand in requests[g[i]][g[j]][g[h]]:
                    if demand&mask==demand:
                        break
                else:
                    break
            else:
                counts['endpoint']+=1
                needed=change(raw,g)
                legal=change(allowed,g)
                opts=signed(legal,needed)
                if opts:
                    counts['signed']+=1
                    passed.append([''.join(format(i,'x') for i in t) for t in needed])
                    if not missing_pentagon(opts,needed):
                        counts['pentagon']+=1
                        yield needed,legal
    assert cases*len(sym)==factorial(k)


def run(r,k,engine):
    counts=Counter()
    pending=[]
    passed=[]
    for raw,sym in forms(k,r,counts):
        for needed,legal in sweep_form(k,raw,sym,counts,passed):
            if any(w<=set(legal) for w in engine.known):
                counts['covered']+=1
                continue
            mask=engine.reduce(either(engine.eq[t] for t in legal))
            keep=engine.crowns(mask) if all(mask&engine.eq[t] for t in needed) else None
            if not keep:
                counts['nocrown']+=1
                continue
            result=engine.solve(legal,keep)
            if result:
                data=encode(*result)
                w=quotient(data)
                assert w<=set(legal)
                counts['covered']+=1
                engine.known[w]=data
            else:
                pending.append([''.join(format(i,'x') for i in t) for t in needed])
                counts['pending']+=1
        print(r,k,counts,flush=True)
    return dict(counts=dict(counts),pending=pending,passed=passed)


if __name__=='__main__':
    data={}
    engine=Sweep(WORDS)
    for r,k in [(4,3),(5,6),(6,9)]:
        data[str(k)]=run(r,k,engine)
    data['quotients']=list(engine.known.values())
    print('quotients',Counter(len(w.split('.')[0]) for w in data['quotients']))
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
