"""Independent audit of partner-bound.md. No imports from the search."""
import json
from fractions import Fraction
from itertools import permutations
from pathlib import Path

import ppl

X = tuple(ppl.Variable(i) for i in range(5))


def vertices(poly):
    # All polytopes are bounded. PPL handles strict feasibility separately.
    closed = ppl.NNC_Polyhedron(poly)
    closed.topological_closure_assign()
    result = []
    for g in closed.minimized_generators():
        assert g.is_point()
        result.append(tuple(map(int, g.coefficients())) + (int(g.divisor()),))
    return tuple(sorted(result))


def audit_cover():
    root = ppl.NNC_Polyhedron(5, "universe")
    root.add_constraint(sum(X) == 3)
    root.add_constraint(X[0] > 0)
    root.add_constraint(X[-1] < 1)
    for x, y in zip(X, X[1:]):
        root.add_constraint(x <= y)
    seen, missed = set(), set()

    def visit(region, strict):
        if region.is_empty():
            return
        hull = vertices(region)
        key = (hull, strict)
        if key in seen:
            return
        seen.add(key)
        charge = ppl.NNC_Polyhedron(region)
        charge.topological_closure_assign()
        for word in strict:
            charge.add_constraint(39*sum(X[i] for i in word) >= 40)
        us = [v for v in vertices(charge) if 39*min(v[:5]) >= 2*v[-1]]
        if not us:
            assert len(hull) == 1
            missed.add(hull[0])
            return
        u = min(us, key=lambda v: (-Fraction(v[0], v[-1]), v[-1], v))
        den = u[-1]
        assert sum(u[:5]) == 3*den

        # A word of sorted indices encodes a multiset. The sums on the
        # hull vertices bound the attainable angles, including strict faces.
        def extend(word, weight, sums):
            if word:
                if (39*weight < 40*den and
                        any(a > v[-1] for a, v in zip(sums, hull))):
                    sub = ppl.NNC_Polyhedron(region)
                    sub.add_constraint(sum(X[i] for i in word) > 1)
                    assert word not in strict
                    visit(sub, strict | {word})
                for s in (1, 2):
                    if (weight < s*den and
                            any(a >= s*v[-1] for a, v in zip(sums, hull))):
                        sub = ppl.NNC_Polyhedron(region)
                        sub.add_constraint(sum(X[i] for i in word) == s)
                        visit(sub, strict)
            for i in range(word[-1] if word else 0, 5):
                if weight + u[i] < 2*den:
                    extend(word+(i,), weight+u[i],
                           tuple(a+v[i] for a, v in zip(sums, hull)))

        extend((), 0, (0,)*len(hull))

    visit(root, frozenset())
    print(len(seen), "cells,", len(missed), "exceptions", flush=True)
    return missed


def audit_table(p, order, table):
    scale, (cap, *weights), entries = table
    assert all(type(v) is int for v in [scale, cap, *weights])
    assert scale > 0 and 0 <= cap <= 18*scale
    assert len(weights) == 5 and min(weights) >= 3*cap + 2*scale
    assert sum(weights) == 117*scale
    # Reverse the actual ordered pair of side endpoints.
    reverse = {30: 30}
    moves = []
    for i, index in enumerate(order):
        a, b = 5*i+(i-1)%5, 5*i+(i+1)%5
        for first, last in ((a, b), (b, a)):
            reverse[first] = 5*(first % 5) + i
            moves.append((p[index], weights[i], first, last))
    phi = {(a, b): 0 for a in reverse for b in reverse}
    for a, b, cost in entries:
        assert all(type(v) is int for v in (a, b, cost))
        assert phi[a, b] == 0 and 0 < abs(cost) <= cap
        phi[a, b] = phi[b, a] = cost
    for (a, b), value in phi.items():
        assert value == -phi[reverse[b], reverse[a]]
    # Directly enumerate every handed word through angle 2, including
    # every cut of a cyclic word. No state merging or optimality pruning.
    d = p[-1]

    def enumerate_words(total, score, first, last):
        count = int(total >= d)
        if total == 2*d:
            assert score + phi[last, first] >= 78*scale
            return count
        if total == d:
            assert score >= 39*scale + 2*cap
        if d < total < 2*d:
            assert score + phi[last, 30] + phi[30, first] >= 40*scale
        for delta, w, left, right in moves:
            if total+delta <= 2*d:
                count += enumerate_words(total+delta, score+w+phi[last, left], first, right)
        return count

    return sum(enumerate_words(*m) for m in moves)


def main():
    assert __debug__
    points = audit_cover()
    needed = {(p, order) for p in points for order in permutations(range(5))}
    tables = words = 0
    data = Path(__file__).resolve().parents[1] / "certificates/partner-bound-rays.jsonl"
    for line in data.read_text().splitlines():
        p, order, table = json.loads(line)
        assert all(type(x) is int for x in p+order)
        for indices in (order, order[::-1]):
            for j in range(5):
                needed.remove((tuple(p), tuple(indices[j:]+indices[:j])))
        tables += 1
        words += audit_table(p, order, table)
    assert not needed
    print(tables, "tables,", words, "handed words at totals in [1,2]")


if __name__ == "__main__":
    main()
