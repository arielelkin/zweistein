"""Rebuild the differing-parity coverage test independently, without endpoint pruning."""
import json
from itertools import product, combinations
from collections import defaultdict, Counter
from pathlib import Path
import z3

LABELS = '0123456'
CASES = ['01234 01526', '01234 02516', '03142 05126']
DATA = json.loads((Path(__file__).parent.parent / 'certificates/bank-parities.json').read_text())
assert len(DATA) == 31 and set(k for k, _ in DATA) == set(CASES)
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


def audit(key):
    words = dict(zip("AB", key.split()))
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
    cuts = [set(subset) for k in (1, 2, 3) for subset in combinations(LABELS, k)]
    tests = [t for t in cuts if all(sum((a in t) != (b in t) for a, b in zip(w, w[1:]+w[0])) == 4
                                  for w in words.values())]
    assert len(cuts) == 63 and len(tests) == [8, 4, 5][CASES.index(key)]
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
    assert len(stars) == [126, 390, 388][CASES.index(key)]
    native = defaultdict(list)
    whole = defaultdict(list)
    mismatch, outside = [], []
    for i, (full, seq) in enumerate(sorted(stars)):
        mass = z3.Real('v'+str(i))
        solver.add(mass >= 0)
        cs = [corner(*d) for d in seq]
        solver.add(z3.Or(mass == 0, sum(angles[c] for c in cs) == 1+full))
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
    solver.add(sum(v for a,b,v in mismatch) <= sum(v for a,b,v in outside))
    for t in cuts:
        def changes(pairs):
            return sum(v for a,b,v in pairs if (a[1] in t) != (b[1] in t))
        solver.add(changes(mismatch) <= changes(outside))
    def differences(a,b):
        return frozenset(i for i,t in enumerate(tests) if (a in t) != (b in t))
    for d in flip:
        allowed = {differences(d[1], b) for b in LABELS if b != d[1]}
        allowed.add(frozenset(range(len(tests))))
        for testset in sorted(allowed, key=sorted):
            def endpoints(x, pairs):
                return sum(v for a,b,v in pairs if differences(a[1], b[1]) <= testset
                           for e in (a,b) if e == x)
            solver.add(endpoints(d, mismatch) <= endpoints(flip[d], outside))
    maps = 0
    for label, row in DATA:
        if label == key:
            equations = check_map(words, row)
            solver.add(z3.Or([sum(angles[c] for c in cs) != n for n, cs in sorted(equations)]))
            maps += 1
    result = solver.check()
    print(key, len(tests), len(stars), maps, result, flush=True)
    assert result == z3.unsat


if __name__ == '__main__':
    for key in CASES:
        audit(key)
    print(faces, blocks)
    assert faces == {4:26, 6:5} and blocks == {1:221, 2:48, 3:6}
