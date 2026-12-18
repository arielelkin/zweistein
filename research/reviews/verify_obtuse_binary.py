"""Recompute the binary domain, check every formal quotient and reject the 24."""
from base64 import b64decode
from collections import Counter
from itertools import product
import json
from sage.all import CyclotomicField, PolynomialRing, QQ, matrix
from verify_obtuse_three import dihedral, normalize, crowns, transitions
from verify_obtuse_three_balance import quotient, CERT


def domain():
    seen=set()
    for tail in product('01',repeat=11):
        word='0'+''.join(tail)
        a,b=word[:5],word[5:]
        if '1' not in word or set(a).isdisjoint(b) or word in seen:
            continue
        images={normalize(x+y) for x,y in product(dihedral(a),dihedral(b))}
        assert min(images)==word and seen.isdisjoint(images)
        seen.update(images)
        yield crowns((a,b),0)*crowns((a,b),1),(a,b)


def reject24(code):
    signs,data=code.split('.')
    mate=b64decode(data)
    succ=[]
    corners=[]
    for i,hand in enumerate(signs):
        h=int(i>=12)
        start=len(succ)
        n=5+2*h
        for j in range(n):
            succ.append(start+(j+1)%n)
            corners.append(5*h+((j if hand=='+' else -j)%n))
    triples=set()
    for i in range(len(succ)):
        j=succ[mate[i]]
        k=succ[mate[j]]
        triples.add(tuple(sorted((corners[i],corners[j],corners[k]))))
    rows=[(tuple(range(5)),540),(tuple(range(5,12)),900)]+[(s,360) for s in sorted(triples)]
    m=matrix(QQ,[[s.count(i) for i in range(12)]+[v] for s,v in rows]).echelon_form()
    assert m.pivots()==tuple(range(11))
    # q_i = p_i * 60 + d_i * t/6 in degrees, t=q_6.
    q=[(6,-8),(1,3),(3,-3),(0,4),(2,0),(3,-2),(0,6)]
    for i,(p,d) in enumerate(q[:-1],5):
        assert m[i,12]==60*p and -6*m[i,11]==d
    u=v=0
    headings=[(0,0)]
    for p,d in q[1:]:
        u+=3-p
        v-=d
        headings.append((u,v))
    K=CyclotomicField(6)
    z=PolynomialRing(K,'z').gen()
    a,b=[sum(K.gen()**(sign*p)*z**(8+sign*d) for p,d in headings) for sign in (-1,1)]
    assert a.gcd(b)==1


if __name__=='__main__':
    assert transitions()==2312
    words=sorted(domain())
    assert len(words)==70
    first=json.loads((CERT/'obtuse-two-short.json').read_text())
    assert [(r['pairs'],tuple(r['words'])) for r in first]==[(n,w) for n,w in words if n<=105_000_000]
    assert sum(r['pairs'] for r in first)==277_250_048
    assert sum(r['counts'].get('visit',0) for r in first)==164_582
    data=sorted(map(json.loads,(CERT/'obtuse-binary-axis.jsonl').read_text().splitlines()),
                key=lambda r:r['index'])
    assert [r['index'] for r in data]==list(range(7,70))
    sizes=Counter()
    for i,r in enumerate(data,7):
        assert tuple(r['words'])==words[i][1]
        assert r['counts'].get('pending',0)==len(r['pending'])
        assert (r['status']=='crowns')==(r['largest']>8192)
        assert r['counts'].get('visit',0)<=24000
        assert r['status']!='nodes' or r['counts']['visit']==24000
        checked=Counter()
        for code in r['quotients']:
            n=quotient(r['words'],code,False)
            checked[n]+=1
            if n==24:
                assert r['words']==['00001','0000000']
                reject24(code)
        assert {int(k):v for k,v in r['counts'].items() if k.isdecimal()}==checked
        sizes.update(checked)
    assert [r['index'] for r in data if r['status']=='finished']==[33,40,51]
    assert sizes=={4:253,6:7,8:232,12:3,16:18,24:1}
    print('Seven pilot rows, 63 prefixes',sum(r['counts'].get('visit',0) for r in data),
          Counter(r['status'] for r in data),sizes)
