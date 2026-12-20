"""Partial-contact test for 01234 / 02415."""
from itertools import permutations
from pentagon_bank_more import *

kw = '01234', '02415'


def forbidden():
    # Discover automorphisms by the induced permutation on angle slots.
    lookup = {tuple(sorted((w[i - 1], x))): j*5+i
              for j, w in enumerate(kw) for i,x in enumerate(w)}
    assert len(lookup) == 10
    base = [(1,(0,4,5)),(2,(0,1,8)),(2,(1,2,6)),(2,(2,3,9)),(2,(3,4,7))]
    out = set()
    for perm in permutations('012345'):
        d = dict(zip('012345',perm))
        for order in [(0,1),(1,0)]:
            if not all(''.join(d[x] for x in w) in kw[j]*2 + ' ' + kw[j][::-1]*2
                       for w,j in zip(kw,order)):
                continue
            idx = {i:lookup[tuple(sorted(d[x] for x in pair))] for pair,i in lookup.items()}
            out.add(tuple(sorted((q,tuple(sorted(idx[i] for i in p))) for q,p in base)))
    assert len(out) == 4
    return sorted(out)


def evaluate(ids,maps):
    b.setup(kw)
    stars = b.keep(b.legal)
    ordered = sorted(stars)
    support = {ordered[i] for i in ids}
    print('stars',len(b.legal),len(stars),len(support))
    el, freq = b.model(stars,angle=False)
    swaps(el,freq)
    el.add(sum(freq[st] for st in sorted(stars-support))>0)
    status = el.check()
    print('outside projection',status)
    assert status == z3.unsat
    S = b.keep(support)
    s, active, angles = ray_solver(S)
    h, counts = b.model(S,angle=False)
    swaps(h,counts)
    for st, flag in active.items():
        h.add(flag == (counts[st] > 0))
    systems = [sorted(check(kw,row)[0]) for row in maps]+forbidden()
    for eq in systems:
        s.add(z3.Or([sum(angles[i] for i in p) != q for q, p in eq]))
    cuts = 0
    while True:
        status = s.check()
        if status != z3.sat:
            print('support cuts',cuts,'cells',len(maps),'uncovered',status)
            assert status == z3.unsat
            break
        m = s.model()
        terms = [y if z3.is_true(m[y]) else z3.Not(y) for y in active.values()]
        status = h.check(*terms)
        assert status == z3.unsat, (status, [b.fmt(st) for st,y in active.items() if z3.is_true(m[y])])
        s.add(z3.Or([z3.Not(u) for u in h.unsat_core()]))
        cuts += 1
        if cuts%10==0:print('cuts',cuts,flush=True)

if __name__ == '__main__':
    evaluate(*json.loads((here.parent/'certificates/pentagon-bank-one.json').read_text()))
