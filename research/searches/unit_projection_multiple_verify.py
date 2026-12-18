"""Verify terminal inclusion and test the gap solver on small oriented cones."""
from collections import Counter
from itertools import combinations, product
import json
from math import gcd
from unit_projection_multiple import forced_rays
from unit_projection_multiple_run import TARGET
from unit_projection_verify import TARGET as ORIGINAL, verify


def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def small_test():
    # Every mixed-sign row of length three in {-1,0,1}.
    rows = [r for r in product((-1,0,1), repeat=3) if min(r)<0<max(r)]
    assert len(rows)==12
    minus = lambda r:tuple(-x for x in r)
    witnesses = []
    for a,b in combinations(rows,2):
        v = cross(a,b)
        if max(v)<0:
            a,b = b,a
            v = minus(v)
        if min(v)<=0:
            continue
        ray = tuple(x//gcd(*v) for x in v)
        witnesses.append(({a,b,minus(a),minus(b)}, ray))
        for c in rows:
            if sum(x*y for x,y in zip(c,v)):
                continue
            if min(cross(b,c))>0 and min(cross(c,a))>0:
                witnesses.append(({a,b,c}, ray))
    hits = 0
    for bit in range(1<<len(rows)):
        subset = {r for i,r in enumerate(rows) if bit&(1<<i)}
        expected = {ray for support,ray in witnesses if support<=subset}
        got = {tuple(x//gcd(*v) for x in v) for v in forced_rays(3,subset.copy())}
        assert expected <= got
        hits += len(expected)
    print(1<<len(rows),'oriented row sets,',hits,'required rays')


def terminal():
    data = json.loads(TARGET.read_text())
    old = json.loads(ORIGINAL.read_text())['groups']
    assert all(r in old for r in data['groups'])
    counts = Counter(verify(A,g,D,P,Q) for A,g,D,P,a,b,qs in data['groups'] for Q in qs)
    assert counts=={'beta_4':2,'beta_8':2}
    assert sum(counts.values())==sum(s['shape'].get('cases',0) for s in data['sizes'].values())
    print(counts)


if __name__=='__main__':
    small_test()
    terminal()
