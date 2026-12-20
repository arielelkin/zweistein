"""One alternating equilateral hexagon. Verify exact angle systems and cuts."""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

import z3

from hexall import D, shift, gluing


def reduced_patch(x, root, radius):
    # All lengths agree, so labels giving the same six angles are interchangeable.
    labels = sorted({tuple(x[shift(i, h*k)] for k in range(6))
                     for i in range(12) for h in (1, -1)})
    state = {(0, 0): tuple(x[shift(root, k)] for k in range(6))}
    pending = {(u, v) for u, v in product(range(-radius, radius+1), repeat=2)
               if abs(u+v) <= radius} - state.keys()

    def extend():
        if not pending:
            return True

        def neighbors(p):
            return [(p[0] + a, p[1] + b) for a, b in D]

        p = max(pending, key=lambda p: sum(q in state for q in neighbors(p)))
        nbr = neighbors(p)
        conditions = {}
        for d in range(6):
            q, r = nbr[d], nbr[(d+1) % 6]
            if q in state and r in state:
                conditions[d] = -state[q][(d+2) % 6] - state[r][(d+4) % 6]
        pending.remove(p)
        for t in labels:
            if all(t[d] == value for d, value in conditions.items()):
                state[p] = t
                if extend():
                    return True
                del state[p]
        pending.add(p)
        return False

    return extend()


def system(mode, cells, cuts):
    s = z3.Solver()
    s.set('smt.arith.solver', 2)
    p = z3.Real('p')
    a = [p, -p] * 3 + list(z3.Reals('b0 b1 b2 b3 b4 b5'))
    even, odd = a[6::2], [a[9], a[11], a[7]]
    t = sum(even) / 2
    s.add(p > 0, t > 0, sum(a[6:]) == 0)
    for e, o in zip(even, odd):
        s.add(e - o > t, e - o < 2*t)
    for j in (0, 1):
        gap = even[j] - even[j+1]
        other = odd[j] - odd[j+1]
        if mode == j+1:
            s.add(gap == 0, other == 0)
        else:
            s.add(gap > 0, gap < other)
    for triple in combinations(range(6, 12), 3):
        s.add(sum(a[i] for i in triple) != 0)

    # At A, record parity only. At B, record which native side follows.
    letters = [(i, 0) for i in (0, 1)] + list(product(range(6, 12), (1, -1)))
    rays, occurrences = defaultdict(list), defaultdict(list)
    m = z3.Real('m')
    s.add(m > 0)
    scalar = {}
    count = 0

    def invert(x):
        return x[0], -x[1]

    def opposite(x):
        i, h = x
        return (shift(i, h), -h) if h else (1-i, 0)

    for word in product(letters, repeat=3):
        rev = tuple(map(invert, word[::-1]))
        if word != min(t[j:] + t[:j] for t in (word, rev) for j in range(3)):
            continue
        indices = tuple(sorted(i for i, h in word))
        if indices not in scalar:
            s.push()
            s.add(sum(a[i] for i in indices) == 0)
            scalar[indices] = s.check() != z3.unsat
            s.pop()
        if not scalar[indices]:
            continue
        v = z3.Real('v%d' % count)
        count += 1
        s.add(v >= 0, z3.Implies(v > 0, sum(a[i] for i in indices) == 0))
        for i in indices:
            occurrences[i].append(v)
        for x, y in zip(word, word[1:] + word[:1]):
            rays[tuple(sorted((x, invert(y))))].append(v)
    for i in (0, 1):
        s.add(sum(occurrences[i]) == 3)
    for i in range(6, 12):
        s.add(sum(occurrences[i]) == m)
    for r in list(rays):
        far = tuple(sorted(map(opposite, r)))
        s.add(sum(rays[r]) == sum(rays[far]))

    for cell in cells:
        triples = gluing((0,) * 12, *cell)
        s.add(z3.Or([sum(a[i] for i in triple) != 0 for triple in triples]))
    for (root, radius), test in cuts:
        x = tuple(map(Fraction, test))
        assert x[:6] == x[:2] * 3 and root in (0, 6)
        assert not reduced_patch(x, root, radius)
        s.add(z3.Or([sum(a[i] for i in ids) == 0
                     for ids in scalar if sum(x[i] for i in ids) != 0]))
    assert s.check() == z3.unsat
    print(mode, count, len(cells), len(cuts), 'unsat', flush=True)


if __name__ == '__main__':
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-alternating.json').read_text())
    assert len(data) == 3
    for i, row in enumerate(data):
        system(i, *row)
