"""Independent audit of seven rows, extending the bank-parities review."""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import z3

LABELS = '0123456'

DATA = json.loads((Path(__file__).parent.parent / 'certificates/pentagon-bank-more.json').read_text())
CASES = {
    # Old representative, signature size, local size, projected size and number of cells
    '01243': ('XABCD', 402, 324, 324, 21),
    '01245': ('YABCD', 388, 310, 310, 12),
    '01325': ('YADBC', 138, 100, 100, 10),
    '01342': ('XABDC', 1031, 889, 373, 32),
    '01345': ('YCBAD', 242, 158, 158, 6),
    '01352': ('YABDC', 647, 537, 192, 20),
    '01452': ('YACDB', 402, 324, 134, 18),
}
assert set(DATA) == set(CASES)
blocks = Counter()
faces = Counter()


def corner(s, a, b):
    return s + min(a, b) + max(a, b)


def check_map(words, row):
    # A side end consists of a tile copy, the side label and its adjacent label.
    # Trace banks independently of the ray pairings, then pair them by their endpoints.
    through = {}
    seen = set()
    for s, w in words.items():
        for i, x in enumerate(w):
            through[s + x + w[i-1]] = s + x + w[(i+1) % 5]
            through[s + x + w[(i+1) % 5]] = s + x + w[i-1]
    across = {}
    continuation = {}
    constraints = set()
    for desc, copies in row:
        sectors = desc[1:].split()
        assert desc[0] in 'FT' and len(copies) == len(sectors)
        half = desc[0] == 'T'
        assert len(copies) >= 3 - half
        walk = []
        cs = []
        for (s, a, b), t in zip(sectors, copies):
            c = corner(s, a, b)
            assert (t, c) not in seen and s+a+b in through
            seen.add((t, c))
            cs.append(c)
            walk.extend([(t, s+a+b), (t, s+b+a)])
        constraints.add((2 - half, tuple(sorted(cs))))
        for i in range(0, len(walk), 2):
            graph = continuation if half and i == 0 else across
            x, y = walk[i-1], walk[i]
            assert x != y and x not in graph and y not in graph
            graph[x] = y
            graph[y] = x
    n = len({(t, c[0]) for t, c in seen})
    assert n > 0 and len(seen) == 5*n
    faces[n] += 1
    banks = {}
    used = set()
    for start in sorted(across):
        if start in banks:
            continue
        t, d = start
        path = []
        while True:
            side = (t, d[:2])
            assert side not in used
            used.add(side)
            path.append(d[1])
            e = (t, through[d])
            if e in across:
                assert e != start and e not in banks
                banks[start] = e, path
                banks[e] = start, path[::-1]
                break
            t, d = continuation[e]
    assert len(used) == 5*n
    for start, (end, p) in banks.items():
        other, q = banks[across[start]]
        assert other == across[end] and len({start, end, other, across[start]}) == 4
        assert Counter(p) == Counter(q)
        for i, j in product(range(1, len(p)), range(1, len(q))):
            assert Counter(p[:i]) != Counter(q[:j])
        if start == min(start, end, other, across[start]):
            blocks[len(p)] += 1
    return constraints


def normalize(q):
    def transforms(v):
        return [w[i:] + w[:i] for w in (v, v[::-1]) for i in range(5)]
    p = "AXBCD"
    return min(''.join(str(u.index(c)) if c in u else "5" for c in v)
               for a, b in [(p, q), (q, p)] for u in transforms(a) for v in transforms(b))


def audit(key):
    old, all_count, local_count, projected_count, n = CASES[key]
    assert normalize(old) == key
    ids, cells = DATA[key]
    assert len(cells) == n
    words = {"A": "01234", "B": key}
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
    angular = z3.Solver()
    angular.add(solver.assertions())
    cuts = [set(subset) for k in (1, 2, 3) for subset in combinations(LABELS, k)]
    tests = [t for t in cuts if all(sum((a in t) != (b in t) for a, b in zip(w, w[1:]+w[0])) == 4
                                  for w in words.values())]
    assert len(cuts) == 63 and tests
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
            for t in tests:
                score = sum((x in t) == (y in t) for _, x, y in seq)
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

    # Unique conversion to the producer's cyclic index order for projection IDs.
    def number(d):
        s, a, b = d
        w = words[s]
        left = w[(w.index(a)+1)%5] == b
        return (5*(s == 'B') + w.index(b if left else a), -1 if left else 1)

    def index_order(st):
        full, seq = st
        rev = tuple(mirror[d] for d in seq[::-1])
        return full, min(tuple(map(number, w[i:]+w[:i])) for w in (seq, rev)
                         for i in range(len(seq) if full else 1))

    starlist = sorted(stars, key=index_order)
    assert len(set(map(index_order, starlist))) == len(starlist)
    projection = {starlist[i] for i in ids} if ids else stars
    assert len(prune(projection)) == projected_count
    print(key, len(tests), all_count, len(stars), len(projection), n, flush=True)

    implied = []
    masses = {}
    native = defaultdict(list)
    whole = defaultdict(list)
    mismatch, outside = [], []
    for i, (full, seq) in enumerate(sorted(stars)):
        mass = z3.Real('v'+str(i))
        solver.add(mass >= 0)
        cs = [corner(*d) for d in seq]
        masses[full, seq] = mass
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
            for r in required:
                joins[r].append(-x)
    for res in list(ends.values()) + list(joins.values()):
        solver.add(sum(res) >= 0)
    solver.add(sum(v for a, b, v in outside)+2*sum(used) >= 2*sum(v for a, b, v in mismatch))

    if ids:
        solver.push()
        solver.add(z3.Or([masses[st] > 0 for st in sorted(stars - projection)]))
        result = solver.check()
        print(key, "outside", result, flush=True)
        assert result == z3.unsat
        solver.pop()
        for st in sorted(stars - projection):
            solver.add(masses[st] == 0)
    if key != "01342":
        solver.add(implied)
        angular = solver
    for row in cells:
        equations = check_map(words, row)
        angular.add(z3.Or([sum(angles[c] for c in cs) != n for n, cs in sorted(equations)]))
    if angular is solver:
        result = solver.check()
    else:
        # Construct support constraints independently from grouped dart incidence.
        present = {st:z3.Bool("can" + str(i)) for i, st in enumerate(sorted(projection))}
        covers = defaultdict(list)
        for (f, seq), b in present.items():
            cs = [corner(*d) for d in seq]
            angular.add(z3.Implies(b, sum(angles[c] for c in cs) == 1+f))
            for c in cs:
                covers[c].append(b)
            if f and len(seq) == 3:
                covers["triple"].append(b)
            for typ, (a, d) in rays((f, seq)):
                if typ == "W":
                    covers[a, d].append(b)
                else:
                    if typ == "M":
                        covers["mismatch"].append(b)
                    g = differences(a[1], d[1])
                    covers[typ, a, g].append(b)
                    covers[typ, d, g].append(b)
        for c in list(angles)+["triple", "mismatch"]:
            angular.add(z3.Or(covers[c]))
        for term, options in list(covers.items()):
            if isinstance(term, str):
                continue
            if len(term) == 2:
                target = covers[paired(*map(flip.get, term))]
            else:
                typ, a, g = term
                target = []
                for key2, choices in covers.items():
                    if isinstance(key2, str) or len(key2) != 3:
                        continue
                    t, d, h = key2
                    if d == flip[a] and ((typ == "M" and t == "T" and h <= g) or
                                       (typ == "T" and (t == "T" or g <= h))):
                        target.extend(choices)
            angular.add(z3.Implies(z3.Or(options), z3.Or(target)))
        # Count feasibility on subsets of a possible support. A conflict with
        # only zero-count assumptions discards every subset at once.
        for st, b in present.items():
            solver.add(z3.Implies(z3.Not(b), masses[st] == 0))
        rounds = 0
        while True:
            result = angular.check()
            if result != z3.sat:
                break
            model = angular.model()
            inactive = [z3.Not(b) for b in present.values() if not z3.is_true(model.eval(b))]
            subset_result = solver.check(*inactive)
            assert subset_result == z3.unsat
            angular.add(z3.Not(z3.And(list(solver.unsat_core()))))
            rounds += 1
        print(key, "subset cuts", rounds, flush=True)

    print(key, "uncovered", result, flush=True)
    assert result == z3.unsat


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for key in sys.argv[1:] or CASES:
        audit(key)
    if not sys.argv[1:]:
        print(faces, blocks)
        assert faces == {4:104, 6:15} and blocks == {1:880, 2:158, 3:23}
