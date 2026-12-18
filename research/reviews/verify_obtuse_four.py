"""Cross-check palette completeness, signed triples, and every four-length quotient.

The angular recursion is replayed by the producer. This script checks the inputs,
local transition conventions, and output objects without using its quotient search.
"""
from base64 import b64decode
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
import sys
from sage.all import QQ, matrix, stirling_number2

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'searches'))
from obtuse_four import TARGET, all_stars, stars_of
from unrestricted_obtuse import palettes, count

NAMES=(tuple(range(5)),tuple(range(5,12)))


def transitions():
    """Enumerate two indexed neighbors at every host corner, ignoring lengths."""
    def native(h,i):
        return NAMES[h][i%len(NAMES[h])]
    options=[(h,i,d) for h,row in enumerate(NAMES) for i in range(len(row)) for d in (-1,1)]
    found={}
    for h,row in enumerate(NAMES):
        for i in range(len(row)):
            for a,b in product(options,repeat=2):
                p,j,s=a
                q,k,t=b
                u,v=native(p,j+int(s==1)),native(q,k+int(t==-1))
                # Seen from p, side j meets the host's previous side and
                # side j+s meets q. From q, side k-t meets p and k meets h.
                left=((h,(i-1)%len(row),s),(q,(k-t)%len(NAMES[q]),-s*t))
                right=((p,(j+s)%len(NAMES[p]),-s*t),(h,i,t))
                wedges={(row[i],a,b),(u,*left[::s]),(v,*right[::t])}
                found[tuple(sorted(wedges))]=tuple(sorted((row[i],u,v)))
    assert sorted(found.items())==all_stars()
    return len(found)


def check_palettes():
    def dihedral(w):
        return [v[i:]+v[:i] for v in (w,w[::-1]) for i in range(len(w))]
    seen=set()
    mixed=set()
    total=raw=0
    for a,b in palettes(4):
        if len(set(a+b))!=4:
            continue
        assert set(a)&set(b)
        images=set()
        for x,y in product(dihedral(a),dihedral(b)):
            d={}
            images.add(tuple(d.setdefault(k,len(d)) for k in x+y))
        assert a+b==min(images) and a+b not in seen
        total+=len(images)
        seen.add(a+b)
        # Explicit cyclic reachability, without counting or choosing a rare side.
        possible=[]
        for host,w in enumerate((a,b)):
            chains={(i,i,False) for i in range(4)}
            for letter in w:
                choices=[(v[(j-s)%len(v)],v[(j+s)%len(v)],t!=host)
                         for t,v in enumerate((a,b))
                         for j,c in enumerate(v) if c==letter for s in (-1,1)]
                chains={(first,z,m or differs) for first,end,m in chains
                        for q,z,differs in choices if end==q}
            possible.append(any(x==y and m for x,y,m in chains))
        words=tuple(''.join(map(str,w)) for w in (a,b))
        n=count((a,b),0)*count((a,b),1)
        assert bool(n)==all(possible)
        raw+=n
        if n: mixed.add(words)
    assert total==stirling_number2(12,4)-sum(stirling_number2(5,j)*stirling_number2(7,4-j)
                                             for j in (1,2,3))
    assert (len(seen),len(mixed),raw)==(6355,3275,4423026625)
    return mixed


def check_quotient(a,b,code):
    signs,encoded=code.split('.')
    n=len(signs)
    assert n in (4,6,8,12,16) and set(signs)<={'+','-'}
    data=b64decode(encoded,validate=True)
    corners={}
    labels={}
    side=[]
    for i,hand in enumerate(signs):
        h=i//(n//2)
        w=(a,b)[h]
        for j in range(len(w)):
            side.append((i,j))
            labels[i,j]=w[j if hand=='+' else -1-j]
            corners[i,j]=NAMES[h][j if hand=='+' else -j]
    assert sorted(data)==list(range(len(side)))
    parent={s:s for s in side}
    links=[set() for _ in signs]
    def root(s):
        while parent[s]!=s:s=parent[s]
        return s
    partners=[[] for _ in signs]
    for k,m in enumerate(data):
        i,j=side[k]
        t,u=side[m]
        assert k!=m and data[m]==k and labels[i,j]==labels[t,u]
        links[i].add(t)
        partners[i].append([t,u])
        parent[root((i,j))]=root((t,(u+1)%len(NAMES[t//(n//2)])))
    active={0}
    for _ in range(n):
        active|=set().union(*(links[i] for i in active))
    assert len(active)==n
    stars=defaultdict(list)
    for s,c in corners.items():
        stars[root(s)].append(c)
    assert all(len(entry)==3 for entry in stars.values())
    requirements=frozenset(tuple(sorted(x)) for x in stars.values())
    assert requirements==stars_of([1 if d=='+' else -1 for d in signs],partners)
    rows=[[z.count(i) for i in range(12)]+[r] for z,r in
          [(NAMES[0],540),(NAMES[1],900)]+[(s,360) for s in requirements]]
    assert 12 not in matrix(QQ,rows).pivots()
    return n


if __name__=='__main__':
    print(transitions(),'distinct signed triples')
    mixed=check_palettes()
    print(len(mixed),'palettes with both mixed crowns')
    data=json.loads(TARGET.read_text())
    tally=Counter()
    for a,b,certs in data['solutions']:
        mixed.remove((a,b))
        for cert in certs:
            tally[str(check_quotient(a,b,cert))]+=1
    assert tally=={str(k):data['counts'][str(k)] for k in (4,6,8,12,16)}
    print(sum(tally.values()),'flat quotients',dict(tally))
