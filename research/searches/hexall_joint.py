"""Verification of equilateral cases using unsigned frequencies and supported side pairs."""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, combinations, product
from pathlib import Path
import z3

from hexall import D, shift, gluing, links, rays, far


def disk(x, root, radius):
    # For equal lengths every label is described by its six cyclic angles alone.
    labels = sorted({tuple(x[shift(i, h*k)] for k in range(6))
                     for i in range(12) for h in (1, -1)})
    state = {(0, 0): tuple(x[shift(root, k)] for k in range(6))}
    allowed = defaultdict(set)
    for t in labels:
        for i, a in enumerate(t):
            allowed[i, a].add(t)
    pending = {(u, v) for u, v in product(range(-radius, radius+1), repeat=2)
               if abs(u+v) <= radius} - state.keys()
    neighbors = {p: [(p[0]+x, p[1]+y) for x,y in D] for p in pending}

    def extend():
        if not pending:
            return True
        best = len(labels)+1
        for p in pending:
            choices = None
            nbr = neighbors[p]
            for d, j in enumerate(nbr):
                k = nbr[(d+1)%6]
                if j in state and k in state:
                    target = -state[j][(d+2)%6] - state[k][(d+4)%6]
                    opts = allowed[d, target]
                    choices = opts if choices is None else choices & opts
                    if not choices:
                        return False
            if choices is None:
                choices = labels
            if len(choices) < best:
                where, shortlist, best = p, choices, len(choices)
        pending.remove(where)
        for t in shortlist:
            state[where] = t
            if extend():
                return True
            del state[where]
        pending.add(where)
        return False

    return extend()


def angular(mode):
    s = z3.Solver()
    s.set('smt.arith.solver', 2)
    a = z3.Reals('a0 a1 a2 a3 a4 a5 b0 b1 b2 b3 b4 b5')
    T = []
    for k,b in zip(mode,(0,6)):
        e, o = a[b:b+6:2], [a[b+i] for i in (3,5,1)]
        T.append(sum(e)/2)
        s.add(T[-1] > 0, sum(e)+sum(o) == 0)
        for i in range(3):
            s.add(T[-1] < e[i]-o[i], e[i]-o[i] < 2*T[-1])
        for i in range(2):
            if k == i+1:
                s.add(e[i] == e[i+1], o[i] == o[i+1])
            else:
                s.add(e[i] > e[i+1], e[i]-e[i+1] < o[i]-o[i+1])
        for t in combinations(range(b,b+6),3):
            s.add(sum(a[i] for i in t) != 0)
    if mode[0] == mode[1]:
        s.add(T[0] >= T[1])
    s.add(sum(T) == 1)
    viable = {}
    for t in combinations_with_replacement(range(12),3):
        q = sum(a[i] for i in t) == 0
        s.push()
        s.add(q)
        if s.check() != z3.unsat:
            viable[t] = q
        s.pop()
    return s,a,viable


def verify(mode,cells,cuts):
    s,a,viable = angular(mode)
    terms = defaultdict(list)
    incidence = defaultdict(list)
    supported = {}
    for link in sorted(links((0,)*12)):
        t = tuple(sorted(i for i,h in link))
        if t not in viable:
            continue
        row = list(rays(link))
        flags = []
        for e in row:
            k = min(e,far(e))
            if k not in supported:
                supported[k] = z3.Bool('e%d'%len(supported))
            flags.append(supported[k])
        terms[t].append(z3.And(flags))
        for j,e in enumerate(row):
            incidence[e].append(z3.And(viable[t],flags[j-1],flags[j-2]))
    for e, v in supported.items():
        s.add(z3.Implies(v,z3.Or(incidence[e])))
        s.add(z3.Implies(v,z3.Or(incidence[far(e)])))
    count = defaultdict(list)
    mixed = []
    for j,(t,q) in enumerate(viable.items()):
        v = z3.Real('w%d'%j)
        s.add(v >= 0,z3.Implies(v>0,q),z3.Implies(v>0,z3.Or(terms[t])))
        if min(t)<6<=max(t):
            mixed.append(v)
        for i in t:
            count[i].append(v)
    m = z3.Real('m')
    s.add(m>0,sum(mixed)>0)
    for i in range(12):
        s.add(sum(count[i]) == (1 if i<6 else m))
    for f, mate in cells:
        equations = gluing((0,)*12,f,mate)
        s.add(z3.Or([sum(a[i] for i in t)!=0 for t in equations]))
    print('cells checked', mode, len(cells), flush=True)
    for (root,r), vector in cuts:
        x = tuple(map(Fraction,vector))
        assert root in (0,6) and len(x)==12 and not disk(x,root,r)
        s.add(z3.Or([q for t,q in viable.items() if sum(x[i] for i in t)!=0]))
    print('disks checked',mode,len(cuts),flush=True)
    assert s.check() == z3.unsat
    print(mode, len(viable), len(supported), len(cells), len(cuts), 'unsat')


if __name__ == '__main__':
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-joint.json').read_text())
    for code in ('10', '20', '00'):
        verify(tuple(map(int, code)), *data[code])
