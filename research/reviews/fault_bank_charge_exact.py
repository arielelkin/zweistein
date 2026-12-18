"""Independent integer check of the adjacent-repeat calculation in pentagon-fault-budget."""

from collections import Counter
from itertools import product
from math import gcd


# Length indices 0 and 4 coincide. A path through corner i uses one edge
# on each side of the corner. Keep edge indices, even when lengths agree.
def length(edge):
    return edge % 4


def other(edge, corner):
    return (2*edge + 1 - corner) % 5


def equation(corners, total):
    return tuple(corners.count(i) for i in range(5)) + (total,)


def tests():
    directions = [(i, (i-1) % 5, i) for i in range(5)]
    directions += [(i, y, x) for i, x, y in directions]
    for (i, _, x), (j, y, _) in product(directions, repeat=2):
        if length(x) == length(y):
            yield (equation((i,j), 180),), (i,j), 0
    for (i, x, u), (j, v, r), (k, s, y) in product(directions, repeat=3):
        if length(u) != length(v) or length(r) != length(s):
            continue
        triple = (i,j,k)
        full = equation(triple, 360)
        if length(x) == length(y):
            yield (full,), tuple(sorted(triple)), -3
            continue
        for (m, f, _), (n, g, _) in product(directions, repeat=2):
            if length(f) == length(y) and length(g) == length(x):
                first = (other(x, i), m)
                second = (other(y, k), n)
                yield (full, equation(first, 180), equation(second, 180)), \
                      tuple(sorted(2*triple + first + second)), 6


def reduce_row(row, basis):
    for p, vec in basis:
        if row[p]:
            row = tuple(x*vec[p] - y*row[p] for x,y in zip(row,vec))
    return row


def add_equations(basis, rows):
    for row in rows:
        row = reduce_row(row, basis)
        if any(row[:-1]):
            p = next(i for i, x in enumerate(row) if x)
            if row[p] < 0:
                row = tuple(-x for x in row)
            d = gcd(*row)
            basis += ((p, tuple(x//d for x in row)),)
        elif row[-1]:
            return None
    return basis


def possible(basis):
    # These are only rejection tests. Keeping a spurious flat is safe.
    for i in range(5):
        row = reduce_row(equation((i,), 0), basis)
        if not any(row[:-1]) and (row[-1] >= 0 or
                                  reduce_row(equation((i,), 180), basis)[-1] <= 0):
            return False
        if not any(reduce_row(equation((i,(i+1)%5), 180), basis)):
            return False
    return True


def check():
    rows = sorted(set(tests()))
    profiles = Counter(bound for _,_,bound in rows)
    print("Flat, full, swap", profiles[0], profiles[-3], profiles[6])
    assert profiles == {0:17, -3:3, 6:231}
    weights = [w for w in product(range(-3,2), repeat=5) if sum(w) == 0]
    assert len(weights) == 121
    # Merge all rules with identical activation, marking every invalidated weight.
    conflicts = {}
    for test, slots, limit in rows:
        mask = sum(1 << i for i,w in enumerate(weights)
                   if sum(w[k] for k in slots) > limit)
        if mask:
            conflicts[test] = conflicts.get(test, 0) | mask
    counts = Counter()
    exceptions = set()

    def visit(basis):
        counts["visited"] += 1
        pending = []
        allowed = (1 << len(weights)) - 1
        for equations, rejected in conflicts.items():
            expanded = add_equations(basis, equations)
            if expanded is None:
                continue
            if len(expanded) == len(basis):
                allowed &= ~rejected
            else:
                pending.append((expanded, rejected))
        if not allowed:
            assert len(basis) == 5
            values = {}
            for p, row in reversed(basis):
                c = row[-1] - sum(row[j]*v for j,v in values.items())
                assert c % row[p] == 0
                values[p] = c // row[p]
            word = tuple(values[i] for i in range(5))
            assert word in [(120,120,90,120,90),(120,90,120,90,120)], word
            exceptions.add(word)
            return
        live = [1 << i for i in range(len(weights)) if allowed & (1 << i)]
        best = min(live, key=lambda bit: sum(bool(b & bit) for _, b in pending))
        # A counterexample on this flat must activate at least one such rule.
        for child in sorted(set(a for a, b in pending if b & best)):
            if possible(child):
                visit(child)
            else:
                counts["discarded"] += 1

    visit(add_equations((), [equation((0,1,2,3,4), 540)]))
    assert len(exceptions) == 2
    print(dict(counts), "exceptions", sorted(exceptions))


if __name__ == "__main__":
    check()
