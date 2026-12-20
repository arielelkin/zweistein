"""Separate exact span, seam and word checks. Uses Sage and standard Python."""
from collections import Counter
from functools import cache
from itertools import product

from sage.all import QQ, matrix, SetPartitions

LABELS = range(4)


def trim(rows):
    rows = frozenset(rows)
    while rows:
        both = {e[:2] for e in rows} & {e[-2:] for e in rows}
        new = frozenset(e for e in rows if e[:2] in both and e[-2:] in both)
        if new == rows:
            break
        rows = new
    return rows


def equations(roof):
    # Keep all four roof angles. Probe the linear form on each coordinate axis.
    def form(axis, x, y, z, t=None):
        b, d = axis[-2:]
        if roof:
            return axis[x^1] + axis[z] - sum(axis[y//2*2:y//2*2+2]) + (d if y < 2 else -b)
        a = (axis[0], -axis[0]-d, axis[1], b-axis[1])
        return a[x^1] + a[y^1] + a[z] + a[t]
    axes = matrix.identity(QQ, 6 if roof else 4).rows()
    return {e: tuple(form(ax, *e) for ax in axes)
            for e in product(LABELS, repeat=(3 if roof else 4))}


def angular(roof):
    eq = equations(roof)
    rows = sorted(set(eq.values()))
    spaces = {()}
    for row in rows:
        for basis in list(spaces):
            M = matrix(QQ, basis + (row,)).echelon_form()
            if M.rank() == len(basis) or M.pivots()[-1] == M.ncols()-1:
                continue
            if M.pivots()[-1] == M.ncols()-2 and M[-1,-1] >= 0:
                continue
            spaces.add(tuple(tuple(v) for v in M.rows()))
    print('spaces', len(spaces), flush=True)
    graphs = set()
    for basis in spaces - {()}:
        M = matrix(QQ, basis)
        K = M.right_kernel_matrix()
        Z = K * matrix(QQ, rows).transpose()
        zero = {r for r, col in zip(rows, Z.columns()) if col.is_zero()}
        edges = trim(e for e, v in eq.items() if v in zero)
        if edges:
            assert M[-1,-2] == 1
            graphs.add((-M[-1,-1], edges))
    print('angular graphs', len(graphs), flush=True)
    return graphs


def support(r, a):
    while r and a:
        pairs = {(x, z) for x, _, z in r}
        pairs &= {(x, z) for x, y, z, t in a}
        pairs &= {(y, t) for x, y, z, t in a}
        nr = trim(e for e in r if (e[0], e[2]) in pairs)
        na = trim(e for e in a if e[::2] in pairs and e[1::2] in pairs)
        if (nr, na) == (r, a):
            return r, a
        r, a = nr, na


def graphs():
    partitions = [tuple(next(k for k, s in enumerate(part) if i in s) for i in LABELS)
                  for part in SetPartitions(set(LABELS))]
    roof, base = angular(True), angular(False)
    print('same ratio', sum(b == c for b, _ in roof for c, _ in base))
    raw = set()
    for X in partitions:
        def meets(i, j):
            return X[i^1] == X[j]
        R = {(b, trim((x, y, z) for x, y, z in r if meets(x, z) and Y[x^1] == Y[y]))
             for Y in partitions for b, r in roof}
        A = {(b, trim((x, y, z, t) for x, y, z, t in a if meets(x, z) and meets(y, t)
                      and (same or (x//2 == y//2 and z//2 == t//2))))
             for same in (True, False) for b, a in base}
        raw.update((r, a) for b, r in R if r for c, a in A if a and b == c)
    print('lengths', len(raw), flush=True)
    pairs = {support(r, a) for r, a in raw} - {None}
    print('support', len(pairs), flush=True)
    return pairs


def necklace(s):
    return min((s+s)[i:i+len(s)] for i in range(len(s)))


@cache
def factors(g, n):
    # A vertex is a pair of simultaneously read labels. Store the two
    # rows interleaved as one tuple, with a choice of row parity.
    if len(next(iter(g))) == 3:
        g = {e+(t,) for e in g for t in LABELS if e[1:]+(t,) in g}
    words = set(g)
    for _ in range(2, n):
        words = {w + e[2:] for w in words for e in g if w[-2:] == e[:2]}
    cyclic = {(necklace(w[::2]), necklace(w[1::2])) for w in words if w[-2:]+w[:2] in g}
    return words, cyclic


def extend(words, allowed):
    valid = {w for w in words if w[::2] in allowed and w[1::2] in allowed}
    both = {w[2:] for w in valid} & {w[:-2] for w in valid}
    return {w for w in valid if w[2:] in both and w[:-2] in both}


def classify(r, a, n):
    roof, R = factors(r, n)
    base, A = factors(a, n)
    # Compose two vertical moves before looking for a diagonal pair.
    two = {(x, z) for x, y in R for v, z in A if v == y}
    paths = two
    for i in range(1, 6//n + 1):
        if any(x == z for x, z in paths):
            return 2*i
        paths = {(x, z) for x, y in paths for v, z in two if v == y}
    while roof and base:
        common = set.intersection(*({w[i::2] for w in words} for words in (roof, base)
                                    for i in [0, 1]))
        new = extend(roof, common), extend(base, common)
        if new == (roof, base):
            return 'open'
        roof, base = new
    return 'excluded'


if __name__ == '__main__':
    todo = graphs()
    for n in range(2, 7):
        result = {g: classify(*g, n) for g in todo}
        print(n, Counter(result.values()), flush=True)
        todo = {g for g in result if result[g] == 'open'}
    assert not todo
