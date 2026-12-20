"""Audit the two-join projection using indexed corners and fixed supports."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import runpy

import z3

if not __debug__:
    raise RuntimeError("Enable assertions")

earlier = runpy.run_path(str(Path(__file__).with_name("parity-five-one.py")))
words = ["01234","02413"]
labels = "01234"
names = {}
sides = {}
cycles = []
for j,w in enumerate(words):
    c = []
    for i,k in enumerate(w):
        p = 5*j+i
        names[earlier["corner"]("AB"[j],w[i-1],k)] = p
        sides[p] = {w[i-1],k}
        c.append(p)
    cycles.append(c)

# Every join is one of four endpoint choices on each shared name.
incidence = {}
for j,k in product(range(2),labels):
    incidence[j,k] = [p for p in cycles[j] if k in sides[p]]
joins = {}
for k in labels:
    for p,q in product(incidence[0,k],incidence[1,k]):
        joins[p,q] = k
assert len(joins) == 20
# Build the matched triples as label triangles in the complete graph.
triangles = {}
for xyz in combinations(labels,3):
    cs = [p for p in sides if sides[p].issubset(xyz)]
    assert len(cs) == 3
    j = int(sum(p//5 for p in cs) >= 2)
    k, = set.intersection(*(sides[p] for p in cs if p//5 == j))
    triangles[j,k] = cs
assert len(triangles) == 10

# Enumerate all permitted center supports before any feasibility tests.
supports = []
for choices in product((-1,0,1), repeat=5):
    active = {(j,k) for k,j in zip(labels,choices) if j>=0}
    if active and all(a!=b or {x,y} in [sides[p] for p in cycles[a]]
                      for (a,x),(b,y) in combinations(active,2)):
        supports.append(active)
print("center sets",len(supports))

geometry = z3.SolverFor("QF_LRA")
angles = z3.Reals(" ".join(f"a{i}" for i in sides))
for cy in cycles:
    geometry.add(sum(angles[p] for p in cy)==3)
    for i,p in enumerate(cy):
        geometry.add(angles[p]>0, angles[p]<1, angles[p]+angles[cy[i-1]]!=1)
for cell in earlier["systems"]():
    geometry.add(z3.Or([sum(angles[names[c]] for c in cs)!=v for v,cs in cell]))
eq = {i:sum(angles[p] for p in cs)==2 for i,cs in triangles.items()}
supp = {(p,q):angles[p]+angles[q]==1 for p,q in joins}

def feasible(s, facts):
    result = s.check(*facts)
    assert result in (z3.sat,z3.unsat)
    return result == z3.sat

def audit(pair):
    # For a fixed support, only angles and the positive frequency test
    # remain. Solve these independently, with absent angle sums unrestricted.
    solver = z3.SolverFor("QF_LRA")
    r,u,v = z3.Reals("r u v")
    n = [r,1-r]
    solver.add(r>0,r<1,u>0,v>0)
    z = {i:z3.Real("z"+str(i[0])+i[1]) for i in triangles}
    Z = sum(z.values())
    gap = Z+u+v-1
    solver.add(Z>=z3.Q(1,6), gap>0)
    outside = defaultdict(list)
    mixed = defaultdict(list)
    used = defaultdict(list)
    for (p,q),x in [((4,7),u),(pair,v)]:
        mixed[p,q].append(x)
        for t in (p,q):
            used[t].append(x)
            k, = sides[t] - {joins[p,q]}
            outside[t,k].append(x)
    for idx,cs in triangles.items():
        for p in cs:
            used[p].append(z[idx])
        for p,q in combinations(sorted(cs),2):
            if p//5!=q//5:
                mixed[p,q].append(z[idx])
    for p in sides:
        solver.add(sum(used[p])<=n[p//5])
    # Each mixed edge has two possible contacts up to endpoint flip.
    # Take the least capacities, then the least forced numbers of
    # sides whose two ends are both outside at L joins.
    upper, forced = [], []
    def maximum(a,b):
        return z3.If(a>b,a,b)
    for k in labels:
        a,b = incidence[0,k]
        c,d = incidence[1,k]
        whole = (maximum(sum(mixed[a,c]),sum(mixed[b,d]))+
                 maximum(sum(mixed[a,d]),sum(mixed[b,c])))
        for j in (0,1):
            bound = n[j]-whole-z[j,k]
            upper.append(bound)
            totals = [sum(outside[p,k]) for p in incidence[j,k]]
            for total in totals:
                solver.add(total<=bound)
            forced.append(maximum(0,sum(totals)-bound))
    solver.add(sum(upper)>=2*(1-Z), sum(forced)<=gap)
    hits = []
    for active in supports:
        sign = [x>0 if i in active else x==0 for i,x in z.items()]
        if not feasible(solver,sign):
            continue
        if not feasible(geometry,[supp[4,7],supp[pair]]+[eq[i] for i in sorted(active)]):
            continue
        star = not feasible(solver,sign+[sum(forced)<gap])
        hits.append("".join("PQ"[j]+k for j,k in sorted(active))+("*" if star else ""))
    return sorted(hits)

expected = {
    (1,6): "P0P4* P0P4Q1* P0P4Q1Q3 P0P4Q3*",
    (1,8): "P1P2Q0Q3",
    (2,6): "P0P4Q1Q3",
    (2,8): "P1P2Q0Q3 P1Q0Q3 P2Q0Q3 P4Q0Q3 Q0Q3",
    (3,5): "P0P1 P0P1Q2 P0P1Q2Q4 P0P1Q3 P0P1Q4",
    (4,5): "P0P1Q3 P1P2Q4"
}
for t in sorted(joins):
    if t != (4,7):
        row = audit(t)
        print(t,*row,flush=True)
        assert row == expected.get(t,"").split()
