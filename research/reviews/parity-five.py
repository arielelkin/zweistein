"""Independent parity-five audit. Adapted from the pentagon-bank-one review."""
from pathlib import Path
from itertools import product, combinations, combinations_with_replacement
from collections import defaultdict
import json
import runpy
import z3

prior = runpy.run_path(str(Path(__file__).with_name("bank-parities.py")))
corner, check_map, faces, blocks = (prior[k] for k in ("corner","check_map","faces","blocks"))
LABELS = '01234'
words = {'A': LABELS, 'B': '02413'}
SIZE = [(530,263),(810,262),(810,262),(560,466),(798,407),(3043,280),(560,470),(818,526),
        (546,456),(806,415),(806,415),(528,410),(818,526),(3043,280),(560,470),(798,407)]


def maps():
    data = json.loads((Path(__file__).parent.parent/'certificates/pentagon-bank-one.json').read_text())[1]
    assert len(data) == 39
    cells = {}
    # Modulo five, steps ±1 are A and ±2 are B.
    for scale, shift in product(range(1,5),range(5)):
        d = {x:str((scale*int(x)+shift)%5) for x in LABELS}
        d['5'] = d['3']
        if scale in (2,3):
            d.update({'A':'B', 'B':'A'})
        for row in data:
            candidate = [(desc.translate(str.maketrans(d)), copies) for desc,copies in row]
            try:
                eqs = check_map(words, candidate)
            except AssertionError:
                continue
            cells[tuple(sorted(eqs))] = candidate
    assert len(cells) == 85
    faces.clear()
    blocks.clear()
    for eqs, row in cells.items():
        assert check_map(words, row) == set(eqs)
    print(faces, blocks, flush=True)
    assert faces == {4:35, 6:50} and blocks == {1:740, 2:120, 3:40}
    return sorted(cells)


def audit(r, cells):
    all_count, local_count = SIZE[r//2]
    angles, flip, vertices = {}, {}, {}
    solver = z3.SolverFor('QF_LRA')
    for s, w in words.items():
        cs = [corner(s, a, b) for a, b in zip(w[-1:]+w[:-1], w)]
        for i, x in enumerate(w):
            t = w[i-1]
            u = w[(i+1) % 5]
            flip[s+x+t] = s+x+u
            flip[s+x+u] = s+x+t
            angles[cs[i]] = z3.Real(cs[i])
        vertices[s] = cs
        solver.add(sum(angles[c] for c in cs) == 3)
        for i, c in enumerate(cs):
            solver.add(angles[c] > 0, angles[c] < 1, angles[c]+angles[cs[i-1]] != 1)
    cuts = [set(subset) for k in (1, 2) for subset in combinations(LABELS, k)]
    potential = {x for x in LABELS if r & (1 << int(x))}
    tests = [potential ^ set("13"), potential ^ set("134")]
    # The unique agreeing corner on each species, independently of r.
    agrees = [{corner("A","4","0"), corner("B","4","1")},
              {corner("A","3","4"), corner("B","2","4")}]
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

    implied = []
    native = defaultdict(list)
    whole = defaultdict(list)
    mismatch, outside = [], []
    for i, (full, seq) in enumerate(sorted(stars)):
        mass = z3.Real('v'+str(i))
        solver.add(mass >= 0)
        cs = [corner(*d) for d in seq]
        implied.append(z3.Or(mass == 0, sum(angles[c] for c in cs) == 1+full))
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
    solver.add(p > 0, p < 1)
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

    solver.add(sum(v for a, b, v in mismatch)>0)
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

    solver.add(implied)
    for equations in cells:
        solver.add(z3.Or([sum(angles[c] for c in cs) != n for n, cs in equations]))
    result = solver.check()
    print(r, all_count, len(stars), result, flush=True)
    assert result == z3.unsat


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cells = maps()
    for r in range(0,32,2):
        audit(r, cells)
