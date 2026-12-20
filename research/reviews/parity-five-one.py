"""Independent singleton parity check. Star and frequency counts adapted from parity-five.py."""
from pathlib import Path
from itertools import product, combinations, combinations_with_replacement
from collections import defaultdict
import runpy
import z3

prior = runpy.run_path(str(Path(__file__).with_name("parity-five.py")))
corner, words, LABELS = (prior[k] for k in ("corner", "words", "LABELS"))
SIZE = {0:(1454,1296), 2:(1250,1113), 4:(2617,1519), 6:(1357,857),
        20:(8868,1093), 28:(2006,1784)}


def systems():
    cells = set(prior["maps"]())
    for s, w in words.items():
        def triangle(i):
            x, y, z = w[i-1], w[i], w[(i+1) % 5]
            other = 'B' if s == 'A' else 'A'
            return 2, tuple(sorted((corner(s,x,y), corner(s,y,z), corner(other,x,z))))
        for i in range(5):
            cells.add(tuple(sorted((triangle(i), triangle((i+2)%5)))))
    assert len(cells) == 95
    return sorted(cells)


def orbits():
    groups = set()
    for r in range(0,32,2):
        potentials = [set(j for j in range(5) if t >> j & 1) for t in (r, r^8)]
        orbit = set()
        for scale in (1, -1, 2, -2):
            new = {(3 + scale*(j-3)) % 5 for j in potentials[abs(scale)-1]}
            if 0 in new:
                new = set(range(5)) - new
            orbit.add(sum(1 << j for j in new))
        groups.add(tuple(sorted(orbit)))
    assert set(SIZE) == {g[0] for g in groups}
    assert sorted(j for g in groups for j in g) == list(range(0,32,2))
    print(sorted(groups), flush=True)


def around(solver, active, mirror, flip, vertices, cut):
    # States for a side remember the opposite corner (whole), or the kind
    # of nonwhole endpoint and whether it crosses the ordinary cut.
    def state(a, b, outside):
        crosses = (a[1] in cut) != (b[1] in cut)
        if outside:
            return 'T' + str(int(crosses))
        return 'M' + str(int(crosses)) if a[1] != b[1] else b

    def follows(x, y):
        if x[0] in 'AB':
            return y == flip[x]
        if x[0] == 'M':
            return y[0] == 'T' and x[1] >= y[1]
        return y[0] == 'T' or (y[0] == 'M' and x[1] <= y[1])

    # Index each side by label in the native cycle, independently of
    # sector direction and of how the star was reflected.
    groups = defaultdict(lambda: defaultdict(list))
    for (full, seq), v in active.items():
        for i, d in enumerate(seq):
            incoming = state(d, mirror[seq[i-1]], not full and i == 0)
            outgoing = state(mirror[d], seq[(i+1)%len(seq)], not full and i+1 == len(seq))
            local = {d[1]: incoming, d[2]: outgoing}
            w = words[d[0]]
            j = vertices[d[0]].index(corner(*d))
            groups[corner(*d)][(local[w[j-1]],local[w[j]])].append(v)
    transitions = {c:{p:z3.Or(xs) for p,xs in tr.items()} for c,tr in groups.items()}

    # For every adjacent pair of states at a corner, compute all possible
    # length-four complementary paths simultaneously by relation composition.
    def compose(a, b):
        result = defaultdict(list)
        for (u,x), left in a.items():
            for (y,v), right in b.items():
                if follows(x,y):
                    result[u,v].append(z3.And(left,right))
        return {key:z3.Or(xs) for key,xs in result.items()}

    for cycle in vertices.values():
        matrices = [transitions.get(c, {}) for c in cycle]
        pairs = [compose(matrices[j-1], matrices[j]) for j in range(5)]
        for j, current in enumerate(matrices):
            complement = compose(pairs[j-3], pairs[j-1])
            for (x,y), expr in current.items():
                viable = [p for (u,v),p in complement.items() if follows(y,u) and follows(v,x)]
                solver.add(z3.Implies(expr, z3.Or(viable)))


def audit(r, cells):
    all_count, local_count = SIZE[r]
    angles, flip, vertices = {}, {}, {}
    angular = z3.SolverFor('QF_LRA')
    solver = z3.Solver()
    for s, w in words.items():
        cs = [corner(s, a, b) for a, b in zip(w[-1:]+w[:-1], w)]
        for i, x in enumerate(w):
            t = w[i-1]
            u = w[(i+1) % 5]
            flip[s+x+t] = s+x+u
            flip[s+x+u] = s+x+t
            angles[cs[i]] = z3.Real(cs[i])
        vertices[s] = cs
        angular.add(sum(angles[c] for c in cs) == 3)
        for i, c in enumerate(cs):
            angular.add(angles[c] > 0, angles[c] < 1, angles[c]+angles[cs[i-1]] != 1)
    cuts = [set(subset) for k in (1, 2) for subset in combinations(LABELS, k)]
    potential = {x for x in LABELS if r & (1 << int(x))}
    tests = [potential ^ set("24")]
    agrees = [{corner("A","0","1"), corner("B","2","4")}]
    # Enumerate ordered stars with both orientations of each corner.
    # Fold symmetries only after the sign and supplementary tests.
    bad = set()
    for cs in vertices.values():
        for i in range(5):
            for k in (2, 3):
                bad.add(tuple(sorted((cs+cs)[i:i+k])))
    mirror = {d: d[0]+d[2]+d[1] for d in flip}
    stars = set()
    for full, k in [(False, 2), (False, 3), (True, 3), (True, 4)]:
        required = 3 + full - k
        for seq in product(flip, repeat=k):
            for t, good in zip(tests, agrees):
                score = sum(corner(*d) in good for d in seq)
                score += sum((a[2] in t) != (b[1] in t) for a, b in zip(seq, seq[1:]))
                score += ((seq[-1][2] in t) != (seq[0][1] in t)) == full
                if score != required:
                    break
            else:
                if required and tuple(sorted(corner(*x) for x in seq)) in bad:
                    continue
                rev = tuple(mirror[d] for d in seq[::-1])
                stars.add((full, min(p[i:]+p[:i] for p in (seq, rev)
                                     for i in range(k if full else 1))))

    assert len(stars) == all_count

    def paired(x, y):
        return tuple(sorted((x, y)))

    def rays(st):
        full, seq = st
        for j, b in enumerate(seq):
            a = mirror[seq[j-1]]
            yield ('T' if j == 0 and not full else 'W' if a[1] == b[1] else 'M'), paired(a, b)

    def prune(stars):
        while True:
            pairs = set(pair for st in stars for pair in rays(st))
            possible = {k:{flip[x] for typ, p in pairs if typ == k for x in p} for k in 'MT'}
            def ok(typ, p):
                a, b = p
                if typ == 'W':
                    return ('W', paired(flip[a], flip[b])) in pairs
                return all(x in possible['T'] or typ == 'T' and x in possible['M'] for x in p)
            keep = {st for st in stars if all(ok(*r) for r in rays(st))}
            if keep == stars:
                return keep
            stars = keep

    stars = prune(stars)
    assert len(stars) == local_count

    active = {}
    native = defaultdict(list)
    whole = defaultdict(list)
    mismatch, outside = [], []
    for i, (full, seq) in enumerate(sorted(stars)):
        mass = z3.Real('v'+str(i))
        solver.add(mass >= 0)
        cs = [corner(*d) for d in seq]
        flag = active[full, seq] = z3.Bool('flag'+str(i))
        solver.add(flag == (mass > 0))
        angular.add(z3.Implies(flag, sum(angles[c] for c in cs) == 1+full))
        for c in cs:
            native[c].append(mass)
        for j, b in enumerate(seq):
            a = mirror[seq[j-1]]
            if j == 0 and not full:
                outside.append((a, b, mass))
            elif a[1] != b[1]:
                mismatch.append((a, b, mass))
            else:
                whole[tuple(sorted((a, b)))].append(mass)
    p = z3.Real('fractionA')
    solver.add(p >= 0, p <= 1)
    for c in angles:
        solver.add(sum(native[c]) == (p if c[0] == 'A' else 1-p))
    for (a, b), v in list(whole.items()):
        solver.add(sum(v) == sum(whole[tuple(sorted((flip[a], flip[b])))]))
    # Nonwhole dart balance is redundant by native counts and whole balance.
    solver.add(sum(v for a, b, v in mismatch) <= sum(v for a, b, v in outside))
    for t in cuts:
        def changes(pairs):
            return sum(v for a, b, v in pairs if (a[1] in t) != (b[1] in t))
        solver.add(changes(mismatch) <= changes(outside))
    def differences(a, b):
        return frozenset(i for i, t in enumerate(tests) if (a in t) != (b in t))
    for d in flip:
        allowed = {differences(d[1], b) for b in LABELS if b != d[1]}
        allowed.add(frozenset(range(len(tests))))
        for testset in sorted(allowed, key=sorted):
            def endpoints(x, pairs):
                return sum(v for a, b, v in pairs if differences(a[1], b[1]) <= testset
                           for e in (a, b) if e == x)
            solver.add(endpoints(d, mismatch) <= endpoints(flip[d], outside))


    # A two-side bank is uniquely recovered by following the same label
    # to the *other* bank at the far end, then crossing to its mate.
    ends, joins = defaultdict(list), defaultdict(list)
    for a, b, v in mismatch:
        ends[paired(a, b)].append(v)
    for a, b, v in outside:
        joins[paired(a, b)].append(v)
    count = 0
    used = []
    for e, f in combinations_with_replacement(sorted(ends), 2):
        if {d[1] for d in e} != {d[1] for d in f}:
            continue
        required = [paired(flip[d], flip[c]) for d in e for c in f if d[1] != c[1]]
        assert len(required) == 2
        if all(r in joins for r in required):
            x = z3.Real('block'+str(count))
            count += 1
            solver.add(x >= 0)
            used.append(x)
            ends[e].append(-x)
            ends[f].append(-x)
            for join in required:
                joins[join].append(-x)
    for res in list(ends.values()) + list(joins.values()):
        solver.add(sum(res) >= 0)
    solver.add(sum(v for a, b, v in outside)+2*sum(used) >= 2*sum(v for a, b, v in mismatch))

    angular.add(z3.Or([v for (f,seq),v in active.items() if f and len(seq) == 3]))
    around(angular, active, mirror, flip, vertices, tests[0])
    for equations in cells:
        angular.add(z3.Or([sum(angles[c] for c in cs) != n for n, cs in equations]))
    cuts = 0
    while True:
        result = angular.check()
        if result == z3.unsat:
            print(r, all_count, len(stars), result, 'cuts', cuts, flush=True)
            return
        assert result == z3.sat
        m = angular.model()
        flags = [v if z3.is_true(m.eval(v, model_completion=True)) else z3.Not(v)
                 for v in active.values()]
        assert solver.check(*flags) == z3.unsat
        core = list(solver.unsat_core())
        assert solver.check(*core) == z3.unsat
        angular.add(z3.Not(z3.And(core)))
        cuts += 1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    orbits()
    cells = systems()
    for r in SIZE:
        audit(r, cells)
