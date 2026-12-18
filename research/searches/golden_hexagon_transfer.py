"""One arbitrary hexagon pose per local crossing state on an explicit honeycomb."""
from collections import Counter
from itertools import product
from sage.all import QQ, matrix
from golden_stripe_hexagons import bit, f, g, carry

DIRECTIONS = ((1, 0), (1, 1), (0, 1))
FOUR = [(1, 1, 0, e, 0, 1-e, z, z) for e in (0, 1) for z in (-1, 0)]


def symbol(i, j):
    return bit(i), bit(j), f(i,j), f(i+1,j), g(i,j), g(i,j+1), carry(i,j), carry(i+1,j+1)


def merge(labels, a, b):
    x, y = labels[a], labels[b]
    if x != y:
        for i, t in enumerate(labels):
            if t == y:
                labels[i] = x


def equations(radius):
    points = list(product(range(-radius, radius+1), repeat=2))
    symbols = sorted({symbol(i, j) for i, j in points})
    seen = {p: 6*symbols.index(symbol(*p)) for p in points}
    size = 6*len(symbols)
    # Interior angle minus 120 degrees in slot k, the corner between sides k,k+1.
    rows = {tuple(range(i, i+6)) for i in range(0, size, 6)}
    labels = list(range(size))
    for (i,j), a in seen.items():
        for k, (x, y) in enumerate(DIRECTIONS):
            other = seen.get((i+x, j+y))
            if other is not None:
                merge(labels, a+k, other+k+3)
        if (i+1, j+1) in seen:
            b, c, d = seen[i+1,j], seen[i+1,j+1], seen[i,j+1]
            rows.add((a, b+2, c+4))
            rows.add((a+1, d+5, c+3))
    M = matrix(QQ, len(rows), size, {(r,k):1 for r,row in enumerate(sorted(rows)) for k in row})
    kernel = M.right_kernel_matrix()
    print(radius, len(symbols), len(rows), len(set(labels)), kernel.nrows())
    return [6*symbols.index(s) for s in FOUR], labels, kernel


def force(labels, kernel, a, b, offset, sign):
    labels = labels[:]
    equations = []
    for k in range(6):
        merge(labels, a+k, b+(offset+sign*k)%6)
        corner = (offset+sign*k+(sign-1)//2)%6
        equations.append(kernel.column(a+k)-kernel.column(b+corner))
    return labels, matrix(QQ, equations).right_kernel_matrix()*kernel


def escape(labels, kernel):
    for i in range(0, len(labels), 6):
        equal = [labels[i+k]==labels[i+k+3] for k in range(3)]
        if all(equal) and not sum(kernel.column(i+k) for k in (0,2,4)):
            return "constant"
        for k in range(3):
            if equal[k] and not sum(kernel.column(i+l) for l in (k,k+1,k+2)):
                return "strip"


def check(radius):
    states, labels, kernel = equations(radius)
    counts = Counter()

    def extend(remaining, reps, labels, kernel):
        reason = escape(labels, kernel)
        if reason:
            counts[len(reps), 4-len(remaining), reason] += 1
            return
        if not remaining:
            raise ValueError("unexcluded placement")
        a, *tail = remaining
        if len(reps) < 2:
            extend(tail, reps+[a], labels, kernel)
        for b, offset, sign in product(reps, range(6), (-1, 1)):
            extend(tail, reps, *force(labels, kernel, a, b, offset, sign))
    extend(states, [], labels, kernel)
    print(sorted(counts.items()))


if __name__ == "__main__":
    check(64)
