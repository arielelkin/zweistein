"""Check orbit sizes, partition intersections, signed circuits and D links."""
from itertools import permutations, product, combinations
from math import factorial, comb
from collections import Counter
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'searches'))
from unit_star_rank import maps, specifications
from regular_multiple import jobs, carriers, TARGET
from obtuse_four import all_stars
from obtuse_four_oriented import quotient, Vertices, INDEX, NEXT, PREV, union
import json


def placements():
    def perms(f):
        for g in (f,f[::-1]):
            for i in range(len(f)):
                yield g[i:]+g[:i]
    actions=[a+b for a in perms(tuple(range(5))) for b in perms(tuple(range(5,12)))]
    for k in (0,3,6,9):
        n=(12-k)//3
        seen=set()
        for u in maps(k):
            assert sorted(u)==list(range(12))
            for g in actions:
                seen.add((frozenset(g[x] for x in u[:k]),
                          frozenset(frozenset(g[x] for x in u[i:i+3]) for i in range(k,12,3))))
        assert len(seen)==comb(12,k)*factorial(3*n)//(6**n*factorial(n))
        print(k,len(maps(k)),len(seen))


def partitions():
    def fill(items):
        if not items:
            yield ()
            return
        a=min(items)
        for b,c in combinations(sorted(items-{a}),2):
            for rest in fill(items-{a,b,c}):
                yield ((a,b,c),)+rest
    all_p=list(fill(set(range(12))))
    root=all_p[0]
    def delta(p):
        # Union native root blocks linked by a block of p
        d=list(range(4))
        for t in p:
            a,b,c=(d[x//3] for x in t)
            d=[a if x in (b,c) else x for x in d]
        return 4-len(set(d))
    small=[p for p in all_p if delta(p)==1]
    expected={root}|{root+p for p in all_p if delta(p) in (1,2)}
    expected.update(root+p+q for p,q in combinations(small,2))
    assert {s for k,s in specifications(4)}==expected
    print(Counter(map(delta,all_p)),len(expected))


def stars():
    def neighbor(i,k):
        j=INDEX[k]
        return int(j>=5), j-5*(j>=5), 1 if (i<12)!=(k<12) else -1
    def wedge(i,j,k):
        a,b=neighbor(i,j),neighbor(i,PREV[k])
        return (i,a,b) if i<12 else (i-12,b,a)
    observed=set()
    for i,j,k in product(NEXT,repeat=3):
        data={wedge(i,k,j),wedge(j,i,k),wedge(k,j,i)}
        observed.add((tuple(sorted(data)),tuple(sorted(x%12 for x in (i,j,k)))))
    assert observed==set(all_stars())
    print('signed transitions',len(observed))


def regular():
    words={w[1] for i in range(1,7) for w in jobs(i)}
    def normalized(w):
        labels={}
        return tuple(labels.setdefault(a,len(labels)) for a in w)
    all_w={normalized((0,)+s+(0,)) for s in product(range(6),repeat=5)}
    assert words|{normalized(w[::-1]) for w in words}==all_w
    print('rooted',len(all_w),len(words))
    count=0
    for w in words:
        def code(face):
            return tuple(sorted(0 if i<0 else i+5 for i in face))
        p=-1
        templates=[
            ('000xxxx',[(p,p,1),(p,p,2),(p,0,3),(4,5,6)],[(3,6)]),
            ('0x0x0x0',[(p,p,0),(p,1,2),(p,3,4),(p,5,6)],[]),
            ('0x0x0x0',[(p,p,0),(p,1,3),(p,2,4),(p,5,6)],[(1,3)]),
            ('0x0x0x0',[(p,p,0),(p,1,5),(p,2,6),(p,3,4)],[(1,5)])]
        expected=set()
        for i,d in product(range(7),(-1,1)):
            corners=[(i+d*j)%7 for j in range(7)]+[p]
            edges=[w[b if d<0 else a] for a,b in zip(corners,corners[1:7]+[i])]
            for units,stars,pairs in templates:
                if all(t=='x' or not x for x,t in zip(edges,units)) and all(edges[a]==edges[b] for a,b in pairs):
                    expected.add(frozenset(code(corners[j] for j in star) for star in stars))
        assert set(carriers(((0,)*5,w)))==expected
        count+=len(expected)
    print('alternatives',count)
    drawing=json.loads(TARGET.read_text())['drawing']
    expected={(1,),(2,),(0,3),(4,5,6)}
    mate=[[0,5,10,17][i]+k for row in drawing['partners'] for i,k in row]
    q=quotient('000000001111',[1]*4,mate)
    assert {tuple(i-5 for i in t if i>=5) for t in q}==expected
    print('D',sorted(expected))


if __name__=='__main__':
    placements()
    partitions()
    stars()
    regular()
