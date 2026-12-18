"""Reconstruct the initial signed choices and verify every recorded gluing
and exceptional angle system of the final three palettes.

The signed and angular recursion within each part needs the producer.
"""
from collections import Counter
import itertools
from verify_obtuse_three_completion import (
    CERT, e, one, equations, json, matrix, QQ, symmetry, triples
)


WORDS={270:['00102','0000000'],271:['00000','0001002'],272:['00001','0000002']}


def initial(i):
    # Enumerate both neighbors at each corner using native seam indices.
    words=WORDS[i]
    sides=[(h,j,s) for h,w in enumerate(words) for j in range(len(w)) for s in (-1,1)]
    found={}
    for h,w in enumerate(words):
        for j,c in enumerate(w):
            for a,b in itertools.product(sides,repeat=2):
                k,l,s=a
                p,q,t=b
                u,v=words[k],words[p]
                if w[j-1]!=u[l] or c!=v[q] or u[(l+s)%len(u)]!=v[(q-t)%len(v)]:
                    continue
                prev=5*k+(l+(s>0))%len(u)
                nxt=5*p+(q+(t<0))%len(v)
                first=((h,(j-1)%len(w),s),(p,(q-t)%len(v),-s*t))
                last=((k,(l+s)%len(u),-s*t),(h,j,t))
                wedges={(5*h+j,a,b),(prev,*first[::s]),(nxt,*last[::t])}
                key=tuple(sorted(wedges))
                triple=tuple(sorted((5*h+j,prev,nxt)))
                assert found.setdefault(key,triple)==triple
    assert len(found)==752
    out=[]
    for index,(_,t) in enumerate(sorted(found.items())):
        if i==270 and t not in [(2,2,5),(2,3,5),(3,3,5)]: continue
        if i==271 and 5 not in t: continue
        if i==272:
            if 0 not in t: continue
            if t[2]<5 and len(set(t))==3: continue
            if t==(0,0,3): continue  # far endpoint requires 014 or 144
        out.append((index,t))
    return out


def impossible24(k):
    def form(a,b,c,d,f):
        u=a-30*one
        return all(v in k for v in (b-30*one,c+2*u-30*one,d-3*u+30*one,f-c))
    assert form(*e[:5]) or form(*e[:5][::-1])


def impossible_pending(k):
    def form(t):
        return [t/2,90*one-2*t,3*t-90*one,90*one-2*t,t/2,
                90*one-3*t/2,3*t-90*one,t/2,90*one-t,90*one-t,90*one-t,t]
    assert any(all(u-v in k for u,v in zip(e[:5]+x,form(x[-1]),strict=True))
               for x in (e[5:],e[5:][::-1]))


def verify():
    rows=list(map(json.loads,(CERT/'obtuse-three-final.jsonl').read_text().splitlines()))
    assert set(r['index'] for r in rows)==set(WORDS)
    seed=json.loads((CERT/'obtuse-three-additional.json').read_text())['272']
    for i,w in WORDS.items():
        group=sorted((r for r in rows if r['index']==i),key=lambda r:r['part'])
        assert list(range(len(group)))==[r['part'] for r in group]
        assert [(r['first'],tuple(r['triple'])) for r in group]==initial(i)
        raw=Counter()
        codes=set()
        spaces=Counter()
        total=Counter()
        for r in group:
            assert r['words']==w and r['status']=='finished'
            assert r['largest']<=65536 and r['counts']['visit']<=6_000_000
            total.update(r['counts'])
            assert len(r['pending'])==r['counts'].get('pending',0)
            for path in r['pending']:
                assert i==272
                k=equations(path).row_space().basis_matrix()
                spaces[tuple(map(tuple,k))]+=1
            prev=seed if i==272 else []
            assert r['quotients'][:len(prev)]==prev
            new=r['quotients'][len(prev):]
            assert Counter(c.index('.') for c in new)=={int(k):v for k,v in r['counts'].items() if k.isdecimal()}
            for code in r['quotients']:
                raw[code.index('.')]+=1
                codes.add(code)
        for code in sorted(codes):
            stars=triples(w,code)
            if code.index('.')==24:
                assert i==272
                impossible24(equations(stars).row_space())
            else:
                assert code.index('.') in {4,6,8,12,16}
        for k,m in spaces.items():
            span=symmetry(w,matrix(QQ,k).row_space())
            impossible_pending(span)
        print(i,'parts',len(group),'visits',total['visit'],'angular',sum(r['angular'] for r in group),
              'crowns',sum(r['crowns'] for r in group),'max',max(r['largest'] for r in group))
        print('raw',raw,'distinct',Counter(c.index('.') for c in codes))
        print('pending',sum(spaces.values()),'spaces',len(spaces))


if __name__=='__main__': verify()
