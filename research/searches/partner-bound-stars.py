"""Finite exact cover by angle charges. See ../lemmas/partner-bound.md."""
from collections import Counter
from fractions import Fraction
from math import gcd
import sys

# (five numerators, common positive denominator)
ROOT = [(3, 3, 3, 3, 3, 5), (1, 1, 1, 1, 2, 2), (1, 1, 1, 3, 3, 3),
        (0, 0, 1, 1, 1, 1), (0, 1, 1, 2, 2, 2), (0, 2, 2, 2, 3, 3),
        (0, 3, 3, 3, 3, 4)]
# (five coefficients, RHS) for each row.
OPEN = [(1, 0, 0, 0, 0, 0), (0, 0, 0, 0, -1, -1)]
WALLS = OPEN + [tuple(int(j == i+1) - int(j == i) for j in range(6))
                for i in range(4)]


def gap(v, row):
    return (v[0]*row[0] + v[1]*row[1] + v[2]*row[2] +
            v[3]*row[3] + v[4]*row[4] - v[5]*row[5])


def section(vertices, row, equality, walls):
    """Cut by row >= 0 (in gap convention), or by row == 0."""
    good, bad, zero = [], [], []
    for v in vertices:
        f = gap(v, row)
        if f > 0:
            good.append((v, f))
        elif f < 0:
            bad.append((v, -f))
        else:
            zero.append(v)
    if not good or not bad:
        if equality or not good:
            return zero
        return vertices
    flags = {v: sum(1 << j for j, t in enumerate(walls) if gap(v, t) == 0)
             for v in vertices}
    out = set(zero)
    for v, f in good:
        if not equality:
            out.add(v)
        for w, g in bad:
            # Their smallest common face is an edge iff no third vertex lies on it.
            mask = flags[v] & flags[w]
            if any(mask & ~flags[t] == 0 for t in vertices if t != v and t != w):
                continue
            z = tuple(g*i + f*j for i, j in zip(v, w))
            divisor = gcd(*z)
            out.add(tuple(i // divisor for i in z))
    return sorted(out)


def tests(u, L):
    """Generate all rows that can fail at u."""
    def under(i, x, budget):
        for j in range((budget-1)//u[i] + 1):
            if i == 4:
                yield x + (j,)
            else:
                yield from under(i+1, x + (j,), budget-u[i]*j)

    for rhs, budget in ((1, u[5]+(u[5]+L-1)//L), (2, 2*u[5])):
        for z in under(0, (), budget):
            if sum(z) > rhs:
                yield z + (rhs,)


def exceptions(L):
    seen, failures = set(), set()
    counts = Counter()

    def visit(vertices, strict, walls):
        key = tuple(sorted(vertices)), tuple(sorted(strict))
        if key in seen:
            return
        seen.add(key)
        counts[len(walls)-len(WALLS)] += 1
        trial = vertices
        bounds = list(walls)
        for s in strict[2:]:
            t = tuple(i*L for i in s[:5]) + (L+1,)
            trial = section(trial, t, False, bounds)
            bounds.append(t)
        if not trial or all(L*v[0] < 2*v[5] for v in trial):
            assert len(vertices) == 1
            failures.add(vertices[0])
            return
        u = max(trial, key=lambda v: (Fraction(v[0], v[5]), -v[5]))
        assert 0 < 2*u[5] <= L*min(u[:5]) and sum(u[:5]) == 3*u[5]
        assert all(gap(u, t) >= 0 for t in bounds)

        def extend(y, equality):
            new = section(vertices, y, equality, walls)
            req = strict if equality else strict + [y]
            if new and all(any(gap(v, s) > 0 for v in new) for s in req):
                if equality:
                    assert len(new) > 0 and gap(u, y) < 0
                    assert any(gap(v, y) != 0 for v in vertices)
                else:
                    assert y not in strict
                visit(new, req, walls+[y])

        for y in tests(u, L):
            if y[5] == 1 and max(gap(v, y) for v in vertices) > 0:
                extend(y, False)
            if gap(u, y) < 0 and max(gap(v, y) for v in vertices) >= 0:
                extend(y, True)

    visit(ROOT, OPEN, WALLS)
    print("Distinct cells", len(seen), "by first-visit depth", dict(sorted(counts.items())), file=sys.stderr)
    return sorted(failures)


if __name__ == "__main__":
    for p in exceptions(39):
        print(p)
