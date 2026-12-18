"""Check the terminal interval records by exact angular and endpoint equations."""
from collections import Counter
from itertools import combinations_with_replacement,product
import json
from pathlib import Path
from fractions import Fraction
from unit_star_crosscheck import endpoint
from unit_projection_motif import TURNS,CODE,BETA_P,BETA
from unit_seven import quotient
from unit_planes_verify import NEXT,Vertices,union,peel,rank
from unit_seven_shape import bound_pi

TARGET=Path(__file__).resolve().parents[1]/'certificates'/'unit-projection.json'


def verify(A,g,D,P,Q):
    word=P+Q
    assert Counter(word)=={i:n for i,(_,_,n) in enumerate(A)}
    assert all(sum(g[i][k] for i in P)==(-D,0)[k] for k in (0,1))
    assert all(sum(g[i][k] for i in Q)==(D,0)[k] for k in (0,1))
    stars=[s for s in combinations_with_replacement(range(12),3)
           if all(sum(g[word[i]][k] for i in s)==0 for k in (0,1))]
    if not endpoint(stars,()):
        return 'endpoint'
    # Match the exterior turn polynomials symbolically, including all
    # rotations and reversals of Q. The motif verifier checks each gluing.
    d,e=g[P[0]]
    assert e
    for name,p,q,x,y,m in [('alpha',*TURNS,-d,-e,1)]+[
            (f'beta_{n}',BETA_P,f,D+d,e,2) for n,(f,code) in BETA.items()]:
        def match(labels,turns):
            return all((m*(D-g[i][0]),-m*g[i][1])==(m*D*u+v*x,v*y)
                       for i,(u,v) in zip(labels,turns,strict=True))
        if match(P,p) and any(match(t[j:]+t[:j],q)
                              for t in (Q,Q[::-1]) for j in range(7)):
            V=Vertices('0'*12)
            mask=V.prune(union(V.eq[t] for t in stars))
            rings=list(peel(V.crowns(mask)))[-1]
            present={tuple(sorted(x%12 for x in (a,b,NEXT[d])))
                     for r in rings for a,b,d,e in r}
            assert rank(present)==dict(alpha=10,beta_4=8,beta_6=9,beta_8=6)[name]
            return name
    raise AssertionError((A,P,Q))


if __name__=='__main__':
    lo,hi=bound_pi()
    assert 314159265358979<lo*10**14<hi*10**14<314159265358980
    data=json.loads(TARGET.read_text())
    c=Counter()
    for A,g,D,P,l,h,tail in data['groups']:
        assert Fraction(l)<Fraction(h)
        for Q in tail:
            c[verify(A,g,D,P,Q)]+=1
    assert sum(c.values())==data['shape']['cases']
    assert c==dict(endpoint=7,alpha=2,beta_4=2,beta_6=2,beta_8=2)
    def mirror(i):
        return (3-i)%5 if i<5 else 5+((5-i)%7)
    expanded={tuple(sorted(w)) for s in quotient(CODE)
              for w in product(*[(i,mirror(i)) for i in s])}
    assert len(expanded)==34 and rank(expanded)==10
    print(c)
