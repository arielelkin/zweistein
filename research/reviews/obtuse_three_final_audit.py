"""Audit the assembled ternary domain, all codes and final oriented seam tests.

The second stage compares independent oriented data to the actual input
masks and reciprocity function. Angular descent is replayed separately.
"""
from base64 import b64decode
from collections import Counter, defaultdict
from itertools import permutations, product
import json
import sys

from obtuse_four_oriented import (
    CERT, INDEX, PREV, Vertices, opposite, points, quotient, union,
)
from obtuse_three_last_metrics import CELLS
from sage.all import QQ, matrix


def entries(name):
    return list(map(json.loads, (CERT/f'obtuse-three{name}.jsonl').read_text().splitlines()))


def orbit(word):
    for w in (word, word[::-1]):
        for i in range(len(w)):
            yield w[i:]+w[:i]


def domain(words):
    # Cover all *labeled* 12-letter inputs by disjoint dihedral and
    # letter-permutation orbits. Check the cardinality by inclusion-exclusion.
    assert len(words)==len(set(words))==1239
    full=set()
    maps=[str.maketrans('012', ''.join(v)) for v in permutations('012')]
    for a,b in words:
        assert (len(a),len(b))==(5,7) and set(a+b)==set('012') and set(a)&set(b)
        images={(p+q).translate(m) for p,q,m in product(orbit(a),orbit(b),maps)}
        assert full.isdisjoint(images)
        full.update(images)
    assert len(full)==3**12-3*2**12+3-3*(2**7-2)-3*(2**5-2)
    print('Shared labeled pairs',len(full),'orbits',len(words))


def oversized(index, words, hands, data):
    # Take the reverse link walk, moving to the mate of the incoming edge.
    n=len(hands)
    assert n==24
    sides=[(i,j) for i in range(n) for j in range(len(words[i//12]))]
    mate=dict(zip(sides,(sides[q] for q in b64decode(data,validate=True)),strict=True))
    def prev(i,j):
        return i,(j-1)%len(words[i//12])
    def corner(i,j):
        return 5*(i//12)+hands[i]*j%len(words[i//12])
    def label(i,j):
        return words[i//12][j if hands[i]==1 else -j-1]
    def cross(p):
        return mate[prev(*p)]
    triples=set()
    for x,y in mate.items():
        assert x!=y and mate[y]==x and label(*x)==label(*y)
        u=cross(x)
        v=cross(u)
        assert cross(v)==x and len({x,u,v})==3
        triples.add(tuple(sorted(corner(*z) for z in (x,u,v))))
    if index==201:
        assert (1,2,3) in triples
        return
    rows=[[1]*5+[0]*7+[-90],[0]*5+[1]*7+[-270]]
    rows.extend([t.count(k) for k in range(12)]+[-90] for t in triples)
    y=matrix(QQ,rows).right_kernel_matrix().columns()
    one=y[-1]
    assert one
    if index==268:
        assert words==['00001','0000022']
        target=[v*one for v in (40,50,50,30,50,20,30)]
        assert y[5:12] in [target,target[:6][::-1]+target[6:]]
    else:
        assert index==272 and words==['00001','0000002']
        def form(a,b,c,d,e):
            u=a-30*one
            return b==30*one and c==e==30*one-2*u and d==3*u-30*one
        assert form(*y[:5]) or form(*reversed(y[:5]))


def assembly():
    first=entries('')
    tail=[r['words'].split('/') for r in json.loads((CERT/'obtuse-three-tail.json').read_text())]
    assert len(first)==965 and len(tail)==274
    domain([tuple(r['words']) for r in first]+list(map(tuple,tail)))
    assert not any(r['pending'] for r in first)
    all_codes=[(None,r['words'],c) for r in first for c in r['quotients']]
    extras=json.loads((CERT/'obtuse-three-additional.json').read_text())
    for i,c in CELLS.items():
        extras[str(i)]=[c]
    # Choose the latest completed records, refusing a partial prefix even
    # if it has no pending metric. Never use the original 217 record.
    rows=defaultdict(list)
    for name in ('balance','chain','simplex','order','rings','extended','final'):
        batch=entries('-'+name)
        keys=set()
        for r in batch:
            i=r['index']
            key=i,r.get('part')
            assert key not in keys and r['words']==tail[i]
            keys.add(key)
            if r['status']=='finished' and i!=217 and not (name=='balance' and r['pending']):
                rows[i].append((name,r))
    revised=json.loads((CERT/'obtuse-three-217.json').read_text())
    assert revised['index']==217 and revised['words']==tail[217]
    assert revised['status']=='finished' and not revised['quotients'] and not revised['pending']
    rows[217]=[('replacement',revised)]
    assert set(rows)==set(range(274))
    stats=Counter()
    pending=Counter()
    for i,rs in rows.items():
        names={n for n,_ in rs}
        assert len(names)==1
        stats[next(iter(names))]+=1
        n={270:4,271:24,272:17}.get(i,1)
        assert len(rs)==n and sorted(r.get('part',0) for _,r in rs)==list(range(n))
        codes=set(extras.get(str(i),[]))
        for _,r in rs:
            if r['pending']: pending[i]+=len(r['pending'])
            codes.update(r['quotients'])
        all_codes.extend((i,tail[i],c) for c in sorted(codes))
    assert set(pending)=={17,110,113,140,141,143,144,150,197,198,266,267,272}
    print('Completed tail palettes by pass',stats,'pending by index',sorted(pending.items()))
    sizes=Counter()
    over=Counter()
    for i,w,code in all_codes:
        s,b=code.split('.')
        h=[{'+':1,'-':-1}[a] for a in s]
        if len(h)==24:
            assert i in (201,268,272)
            oversized(i,w,h,b)
            over[i]+=1
            continue
        quotient(''.join(w),h,b64decode(b,validate=True))
        sizes[len(h)]+=1
    assert over=={201:3,268:4,272:4}
    print('Codes through 16',sizes,'separate 24 exclusions',over)


def oriented(case):
    # Each token is the initial vertex of a positively traversed side in
    # the plane. INDEX maps it to the native side even for negative hands.
    sys.path.insert(0,str(CERT.parent/'searches'))
    import obtuse_three_final as producer
    if case==217:
        import obtuse_three_217
        words=['00000','0012221']
        producer.F.check_box=producer.O.bound
        q=obtuse_three_217.Revised(producer.F.word_pair(*words))
    else:
        q,alive,options,words=producer.setup(case)
    v=Vertices(''.join(words))
    assert len(v.sectors)==q.n
    def native(p):
        return int(p>=5),p if p<5 else p-5

    def record(p,t):
        return (*native(INDEX[t]), 1 if (p<12)!=(t<12) else -1)

    def offer(r):
        p,left,k,right=r
        a,b,c=[record(p,x) for x in (left,k,right)]
        h,j=native(INDEX[p])
        if p>=12: a,c=c,a
        return h,j,a,b,c

    def window(r):
        h,j,a,b,c=offer(r)
        slots=[None]*len(words[h])
        slots[j-1],slots[j],slots[(j+1)%len(slots)]=a,b,c
        return h,j,slots

    translate={}
    outgoing=defaultdict(set)
    incoming=defaultdict(set)
    incidence=defaultdict(int)
    transitions=defaultdict(int)
    for t,sectors in v.sectors.items():
        m=(1 << q.n)-1
        for p,a,b in sectors:
            if p<12:
                m &= q.wedges[p].get((record(p,a),record(p,b)),0)
        assert m.bit_count()==1
        translate[t]=m
        for p,a,b in sectors:
            incidence[p,b] |= m
            incoming[p,b].add(a)
            outgoing[PREV[p],a].add(b)
            if p<12:
                transitions[p,record(p,a),record(p,b)] |= m
    assert len(set(translate.values()))==q.n
    assert transitions=={(i,a,b):m for i,d in enumerate(q.wedges) for (a,b),m in d.items()}

    def mask(s):
        return union(translate[t] for t in points(s))

    eq={k:mask(m) for k,m in v.eq.items()}
    assert eq==q.eq
    required=list(map(mask,v.cover))
    required.append(union(m for k,m in eq.items() if k[1]<5))
    if case==217: required.append(union(m for k,m in eq.items() if k[2]<5))
    if case==270: required.append(union(eq[a,b,5] for a,b in ((2,2),(2,3),(3,3))))
    assert q.covers==required

    def pair(a,b): return tuple(sorted((a,b)))
    ends={pair(incidence[i,j],incidence.get((j,i),0)) for i,j in incidence}
    assert all(set(q.ends[t])=={b for x,y in ends for a,b in ((x,y),(y,x)) if a&t and not b&t}
               for t in translate.values())
    tests=set(ends)
    for i in range(12):
        for j in range(i):
            tests.add(pair(union(m for k,m in eq.items() if k.count(i)>k.count(j)),
                           union(m for k,m in eq.items() if k.count(i)<k.count(j))))
    assert sorted(tests)==q.constraints
    count=0
    for p,k in incidence:
        for a,b in product(incoming[p,k],outgoing[p,k]):
            r=p,a,k,b
            rev=opposite(r)
            assert opposite(rev)==r
            h,j,slots=window(r)
            g,l,other=window(rev)
            expected=g,tuple((i,t) for i,t in enumerate(other) if t is not None)
            assert producer.F.requirements(words,h,slots,j)==expected
            count+=1
    if case!=217:
        candidates={270:required[-1],271:required[5],272:required[0]}[case]
        if case==272:
            candidates &= ~union(m for k,m in eq.items() if k==(0,0,3) or k[0]<k[1]<k[2]<5)
        assert union(options)==candidates==required[{270:-1,271:5,272:0}[case]]&alive
    print(case,'stars',q.n,'triples',len(eq),'oriented seam windows',count)


if __name__=='__main__':
    assembly()
    for case in (217,270,271,272):
        oriented(case)
