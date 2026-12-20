"""Exact sign, ray, swap and gluing tests with at least four shared labels."""
from collections import defaultdict
import importlib.util
import json
from pathlib import Path
import runpy
import sys

import z3

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('b', here/'bank-parities.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
check = runpy.run_path(str(here/'bank-parities-check.py'))['check']


def swaps(s,vs):
    M=defaultdict(list);T=defaultdict(list)
    for (f,p),wt in vs.items():
        if not f:T[tuple(sorted((p[0],b.rev(p[-1]))))].append(wt)
        for e in b.rays[f,p]:
            if b.L[e[0]]!=b.L[e[1]]:M[e].append(wt)
    m=defaultdict(list);t=defaultdict(list);cnt=0
    for x,y in sorted(M):
        for u,v in sorted(M):
            if (u,v)<(x,y):continue
            if (b.L[u],b.L[v])==(b.L[x],b.L[y]):i,j=v,u
            elif (b.L[u],b.L[v])==(b.L[y],b.L[x]):i,j=u,v
            else:continue
            a=tuple(sorted((b.flip(x),b.flip(i))))
            c=tuple(sorted((b.flip(y),b.flip(j))))
            if a not in T or c not in T:continue
            q=z3.Real('sw%d'%cnt);cnt+=1
            s.add(q>=0);m[x,y].append(q);m[u,v].append(q);t[a].append(q);t[c].append(q)

    unswapped_ends=[]
    unswapped_joins=[]
    for e,terms in M.items():
        d=sum(terms)-sum(m[e]);s.add(d>=0);unswapped_ends.append(d)
    for e,terms in T.items():
        d=sum(terms)-sum(t[e]);s.add(d>=0);unswapped_joins.append(d)
    s.add(sum(unswapped_joins)>=2*sum(unswapped_ends))


def ray_solver(stars):
    s=z3.Solver()
    a=z3.Reals(' '.join('a%d'%i for i in range(10)))
    for i,x in enumerate(a):s.add(x>0,x<1,x+a[b.adj(i,1)]!=1)
    s.add(sum(a[:5])==3,sum(a[5:])==3)
    v={st:z3.Bool('z%d'%n) for n,st in enumerate(sorted(stars))}
    full=defaultdict(list); outer=defaultdict(list); miss=defaultdict(list)
    for (f,p),x in v.items():
        s.add(z3.Implies(x,sum(a[i] for i,d in p)==f+1))
        for e in b.rays[f,p]:
            if b.L[e[0]]==b.L[e[1]]:full[e].append(x)
            else:
                for d in e:miss[d,b.G[e]].append(x)
        if not f:
            e=p[0],b.rev(p[-1])
            for d in e:outer[d,b.G[e]].append(x)
    for i in range(10):
        s.add(z3.Or([x for (f,p),x in v.items() if i in b.budget(p)]))
    for e,x in list(full.items()):
        s.add(z3.Implies(z3.Or(x),z3.Or(full[tuple(sorted(map(b.flip,e)))])))
    for (d,g),x in miss.items():
        s.add(z3.Implies(z3.Or(x),z3.Or([q for (e,h),y in outer.items() if b.flip(d)==e and h&~g==0 for q in y])))
    for (d,g),x in outer.items():
        s.add(z3.Implies(z3.Or(x),z3.Or([q for (e,h),y in outer.items() if b.flip(d)==e for q in y]+[q for (e,h),y in miss.items() if b.flip(d)==e and g&~h==0 for q in y])))
    s.add(z3.Or([q for e,y in miss.items() for q in y]))
    s.add(z3.Or([q for (f,p),q in v.items() if f and len(p)==3]))
    return s,v,a


def separated(stars, maps, kw):
    # The Boolean variables record the exact support of the counts.
    s, active, angles = ray_solver(stars)
    h, counts = b.model(stars, angle=False)
    swaps(h, counts)
    for st, flag in active.items():
        h.add(flag == (counts[st] > 0))
    for row in maps:
        equations, _, _ = check(kw, row)
        s.add(z3.Or([sum(angles[i] for i in p) != q for q, p in sorted(equations)]))
    cuts = 0
    while True:
        status = s.check()
        if status != z3.sat:
            print(kw[1], 'support cuts', cuts, 'cells', len(maps), 'uncovered', status)
            assert status == z3.unsat
            break
        m = s.model()
        terms = [y if z3.is_true(m[y]) else z3.Not(y) for y in active.values()]
        status = h.check(*terms)
        assert status == z3.unsat, (status, [b.fmt(st) for st,y in active.items() if z3.is_true(m[y])])
        s.add(z3.Or([z3.Not(u) for u in h.unsat_core()]))
        cuts += 1


def validate(t, ids, maps):
    kw = '01234', t
    b.setup(kw)
    stars = b.keep(b.legal)
    print(t, 'stars', len(b.legal), len(stars), flush=True)
    if ids:
        ordered = sorted(stars)
        support = {ordered[i] for i in ids}
        s, v = b.model(stars, angle=False)
        swaps(s, v)
        s.add(sum(v[x] for x in sorted(stars-support)) > 0)
        status = s.check()
        print(t, 'outside',len(support),status,flush=True)
        assert status == z3.unsat
        stars = b.keep(support)
    if t == "01342":
        return separated(stars, maps, kw)
    s, v = b.model(stars)
    swaps(s, v)
    for row in maps:
        equations, _, _ = check(kw, row)
        s.add(z3.Or([sum(b.a[i] for i in p) != q for q, p in sorted(equations)]))
    status = s.check()
    print(t, 'retained',len(stars),'cells',len(maps),'uncovered',status,flush=True)
    if status == z3.sat:
        m = s.model()
        print([(b.fmt(st),str(m[q])) for st,q in v.items() if m[q].as_fraction()])
    assert status == z3.unsat


if __name__ == '__main__':
    data = json.loads((here.parent/'certificates/pentagon-bank-more.json').read_text())
    assert set(data) == {'01243','01245','01325','01342','01345','01352','01452'}
    for word in sys.argv[1:] or data:
        validate(word, *data[word])
