"""Recheck equality of Z+L with label-based stars and no endpoint pruning."""
from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
import runpy
import z3

if not __debug__:
    raise RuntimeError("Enable assertions")
prior = runpy.run_path(str(Path(__file__).with_name("parity-five-one.py")))
words, corner = prior["words"], prior["corner"]
systems = prior["systems"]()
s = z3.SolverFor("QF_LRA")
vertices, flip, angles = {}, {}, {}
for species, w in words.items():
    cs = vertices[species] = [corner(species, w[i-1], x) for i,x in enumerate(w)]
    for i, x in enumerate(w):
        a,b = w[i-1], w[(i+1)%5]
        flip[species+x+a] = species+x+b
        flip[species+x+b] = species+x+a
        angles[cs[i]] = z3.Real(cs[i])
    s.add(sum(angles[c] for c in cs) == 3)
    for i,c in enumerate(cs):
        s.add(angles[c] > 0, angles[c] < 1, angles[c]+angles[cs[i-1]] != 1)
mirror = {d:d[0]+d[2]+d[1] for d in flip}

def rays(full, seq):
    for i,d in enumerate(seq):
        a = mirror[seq[i-1]]
        kind = "T" if not full and not i else "W" if d[1]==a[1] else "M"
        yield kind, a, d

# Enumerate all directed sequences, ensuring even zero-frequency stars
# never need to be regarded as positive in the support test.
support = {}
outer, mismatch = defaultdict(list), defaultdict(list)
whole, coverage = defaultdict(list), defaultdict(list)
centers = []
for f,k in ((False,2), (False,3), (True,3), (True,4)):
    for seq in product(flip, repeat=k):
        edges = list(rays(f,seq))
        n = sum(e[0]=="M" for e in edges)
        if n > 3+f-k:
            continue
        if not f and (k==3 or n) and seq[0][1] == seq[-1][2]:
            continue
        rev = tuple(mirror[t] for t in reversed(seq))
        if any(v[j:]+v[:j]<seq for v in (seq,rev) for j in range(k if f else 1)):
            continue
        x = support[f,seq] = z3.Bool(f"s{len(support)}")
        cs = [corner(*d) for d in seq]
        s.add(z3.Implies(x,sum(angles[c] for c in cs)==1+f))
        for c in cs:
            coverage[c].append(x)
        if f and not n and sorted(cs)==["A01","A04","B14"]:
            centers.append(x)
        for t,a,b in edges:
            if t=="W":
                whole[tuple(sorted((a,b)))].append(x)
            else:
                index = outer if t=="T" else mismatch
                index[a,b[1]].append(x)
                index[b,a[1]].append(x)

s.add(z3.Or(centers), z3.Or([v for vs in mismatch.values() for v in vs]))
for c in angles:
    s.add(z3.Or(coverage[c]))
for (a,b),vs in list(whole.items()):
    target = tuple(sorted((flip[a],flip[b])))
    s.add(z3.Implies(z3.Or(vs),z3.Or(whole.get(target,[]))))
for (a,label),vs in mismatch.items():
    at = flip[a]
    s.add(z3.Implies(z3.Or(vs),z3.Or(outer.get((at,label),[])+outer.get((at,a[1]),[]))))
for (a,label),vs in outer.items():
    at = flip[a]
    choices = [x for (d,b),xs in outer.items() if d==at for x in xs]
    choices.extend(x for (d,b),xs in mismatch.items()
                   if d==at and label in (a[1],b) for x in xs)
    s.add(z3.Implies(z3.Or(vs),z3.Or(choices)))

# The empty cut in the earlier verifier erases the sign component of
# the side states. First-join label checks are already imposed above.
prior["around"](s,support,mirror,flip,vertices,set())
for system in systems:
    s.add(z3.Or([sum(angles[c] for c in cs)!=n for n,cs in system]))
print(len(systems),len(support),Counter((f,len(seq)) for f,seq in support),flush=True)
result = s.check()
print(result)
assert result == z3.unsat
