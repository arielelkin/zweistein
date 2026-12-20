"""Reconstruct the zero-metric certificate using directed label pairs and exterior angles."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, combinations_with_replacement
from pathlib import Path
import json
import runpy

import z3

root = Path(__file__).resolve().parent
prior = runpy.run_path(str(root / "parity-five-one.py"))
cells = prior["systems"]()
corner = prior["corner"]
words = prior["words"]
cert = json.loads((root.parent / "certificates/zero-metric.json").read_text())

# A dart is a sector with its incident labels ordered. Its first label
# specifies the ray. Use the certificate's index order only to serialize.
darts, through, forbidden = [], {}, set()
angles, cycles = {}, []
for s, w in words.items():
    cycle = [corner(s, x, w[i-1]) for i, x in enumerate(w)]
    cycles.append(cycle)
    for i, x in enumerate(w):
        angles[cycle[i]] = z3.Real(cycle[i])
        for k in (2, 3):
            forbidden.add(tuple(sorted((cycle + cycle)[i:i+k])))
        a, b = s+x+w[i-1], s+x+w[(i+1) % 5]
        through[a], through[b] = b, a
        darts.extend([a, s+w[i-1]+x])

def turn(d):
    return d[0] + d[2] + d[1]

def key(d):
    return darts.index(turn(d))

def ray(a, b):
    return tuple(sorted((a, b), key=key))

def labels(p):
    return frozenset(d[1] for d in p)

def budget(seq):
    return tuple(sorted(corner(*d) for d in seq))

def order(seq):
    return len(seq), tuple(map(key, seq))

stars = set()
for k in (2, 3):
    for seq in product(darts, repeat=k):
        if budget(seq) in forbidden:
            continue
        if k == 3 and sum(seq[i-1][2] == seq[i][1] for i in range(k)) < 2:
            continue
        reverse = tuple(map(turn, reversed(seq)))
        stars.add(min((p[i:]+p[:i] for p in (seq, reverse)
                       for i in range(k if k == 3 else 1)), key=order))

groups, whole = defaultdict(list), defaultdict(list)
outs, misses, centers = {}, {}, {}
for st in sorted(stars, key=order):
    if len(st) == 2:
        outs[st] = (st[0], turn(st[-1]))
    for i, d in enumerate(st):
        if i == 0 and st in outs:
            continue
        p = ray(turn(st[i-1]), d)
        if len(labels(p)) == 1:
            whole[p].append(st)
        else:
            assert st not in misses
            misses[st] = p
    if st in outs:
        group = "U" if st in misses else ("L" if len(labels(outs[st])) == 2 else "V")
    elif st in misses:
        group = "S"
    else:
        group = "Z"
        d, = [x for i, x in enumerate(st) if x[0] == st[i-1][0]]
        centers[st] = ("P" if d[0] == "A" else "Q") + d[1]
    groups[group].append(st)
assert len(stars) == 300 and len(set(map(budget, stars))) == 175
assert len(set(centers.values())) == len(centers) == 10
print({g:len(v) for g,v in groups.items()})

# Derive all legal nonempty supports and check coverage by the seven codes.
supports = set()
for mask in range(1, 1 << 10):
    support = frozenset(t for i, t in enumerate(centers.values()) if mask & (1 << i))
    if len({d[1] for d in support}) < len(support):
        continue
    if all((int(x[1])-int(y[1])) % 5 in ([1, 4] if x[0]=='P' else [2, 3])
           for x in support for y in support if x != y and x[0] == y[0]):
        supports.add(support)
covered = set()
for code in cert:
    active = {code[j:j+2] for j in range(0,len(code),2)}
    for scale, shift in product(range(1,5),range(5)):
        covered.add(frozenset((s if scale in (1,4) else ('P' if s=='Q' else 'Q'))
                              + str((scale*int(x)+shift)%5) for s,x in active))
assert covered == supports
print(len(supports), "supports")

# Each row represents sum(positive terms) >= sum(negative terms), or equality.
# A distinguished constant column represents 1. No signed column indices.
le, eq = [], []
def row(pos, neg=()):
    r = Counter(pos)
    r.subtract(neg)
    return r

z, l, u, v, s = (groups[i] for i in "ZLUVS")
n = ["A", "B"]
h = list(outs) + ["largeT"]
m = list(misses) + ["bad", "excess", "other"]
le.extend([row(["J"], ["largeT"]), row(["excess"], ["bad"]),
           row(z*6 + ["e"]*16, n), row(n*2, z*3), row(h+["e"]*2, m+v)])
eq.extend([row(h+["largeF","K","J"]*2,n), row(z+s+["bad"],n+["K","J"])])
pairs = sorted((p for p in combinations_with_replacement(sorted(darts,key=key),2)
                if len(labels(p)) == 1), key=lambda p: tuple(map(key,p)))
assert len(pairs) == 50 and set(pairs) == set(whole)
for p in pairs:
    le.append(row([("ray",p)], whole[p]))
    eq.append(row([("ray",p)], [("ray",ray(*map(through.get,p)))]))
out = {d:'out'+d for d in darts}
miss = {d:'miss'+d for d in darts}
double = []
for d in darts:
    le.extend([row([out[d]], [t for t,p in outs.items() for x in p if x==d]),
               row([miss[d]], [t for t,p in misses.items() for x in p if x==d]),
               row([out[through[d]],"e","e"], [miss[d]])])
    eq.append(row([out[d],miss[d]]+[("ray",p) for p in pairs for x in p if x==d], [d[0]]))
    if darts.index(d) % 2 == 0:
        double.append("double"+d[:2])
        le.append(row([double[-1],out[d],miss[d]], [t for t in l for x in outs[t] if x[:2]==d[:2]]))
le.append(row(z+l+["e","e"], n+["excess","other"]+double))
eq.extend([row(out.values(),h*2),row(miss.values(),m*2)])
for mask in range(1,16):
    cut = {str(i) for i in range(4) if (1<<i) & mask}
    def split(table):
        return [t for t,(x,y) in table.items() if (x[1] in cut) != (y[1] in cut)]
    le.append(row(split(outs)+["largeT","e","e"], split(misses)))
incompatible = []
for t in l:
    for d in outs[t]:
        incompatible.append(("bad",t,d))
        conflict = [q for q,p in misses.items() if through[d] in p and labels(p)!=labels(outs[t])]
        le.append(row([incompatible[-1],out[d],"e","e"],[t]+conflict))
le.extend([row(h*2+["e"]*8, (m+v)*2+incompatible),row(n, ["one"])])
assert len(set().union(*le,*eq)) == 451

def audit(code, lists):
    rows = le + eq + [row([t]) for t in z if centers[t] not in code]
    solver = z3.SolverFor("QF_LRA")
    # Exterior angles in units of pi. Every low star sums to 1.
    for cycle in cycles:
        solver.add(sum(angles[x] for x in cycle) == 2)
        for i, c in enumerate(cycle):
            solver.add(angles[c] > 0, angles[c] < 1, angles[c]+angles[cycle[i-1]] != 1)
    def total(cs):
        return sum(angles[x] for x in cs)
    for system in cells:
        solver.add(z3.Or([total(cs) != len(cs)-q for q,cs in system]))
    for st, center in centers.items():
        if center in code:
            solver.add(total(budget(st))==1)
    ratios = []
    for weights in lists:
        coeff = Counter()
        for i,w in weights:
            assert type(i) is int and type(w) is int and 0 <= i < len(rows)
            assert i >= len(le) or w >= 0
            for col,k in rows[i].items():
                coeff[col] += k*w
        rhs = -coeff.pop("one")
        assert rhs > 0
        ratios.append(Fraction(coeff.pop("e",0),rhs))
        assert ratios[-1] <= 11000
        support = {col for col in coeff if coeff[col] > 0}
        assert support <= stars
        solver.add(z3.Or([total(cs) == 1 for cs in sorted(set(map(budget,support)))]))
    result = solver.check()
    print(code, len(lists), max(ratios), result, flush=True)
    assert result == z3.unsat

if __name__ == "__main__":
    assert __debug__
    for name, lists in cert.items():
        audit(name, lists)
