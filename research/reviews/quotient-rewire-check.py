"""Independent integer and combinatorial replay for quotient-rewire.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd

S = range(6)
# Reading forward walks 012 or 354, depending on the hand.
NEXT = (1, 2, 0, 5, 3, 4)
PREV = (2, 0, 1, 4, 5, 3)
REV = (4, 5, 3, 2, 0, 1)  # reverse the side *after* this gap


def tag_relations():
    # Incidence of ordered side tags and their mates. Orbits under
    # transpose and simultaneous reversal admit independent binary flags.
    orbits = sorted({tuple(sorted({(i, j), (j, i), (REV[i], REV[j]),
                                   (REV[j], REV[i])})) for i in S for j in S})
    assert len(orbits) == 12
    for flags in product((False, True), repeat=12):
        rows = [set() for _ in S]
        for flag, orbit in zip(flags, orbits):
            if flag:
                for i, j in orbit:
                    rows[i].add(j)
        if all(rows) and all(a == b or a.isdisjoint(b) for a, b in combinations(rows, 2)):
            if all(len(rows[i]) == len(rows[j]) for i in S for j in rows[i]):
                yield rows


def primitive(row):
    d = gcd(*row) or 1
    return tuple(t // d for t in row)


def eliminate(r, p, k):
    # p[k] positive. Preserve the sign of r on p=0.
    return primitive([p[k]*u - r[k]*v for u, v in zip(r, p)])


def basis(rows):
    # Primitive reduced row echelon basis.
    out = []
    for r in rows:
        for i, p in out:
            r = eliminate(r, p, i)
        if any(r):
            k = next(i for i, x in enumerate(r) if x)
            p = primitive(r if r[k] > 0 else [-x for x in r])
            out = [(i, eliminate(q, p, k)) for i, q in out] + [(k, p)]
    return tuple(p for _, p in sorted(out))


A, B, P, Q = ((1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1))
AB, QP = (1,-1,0,0), (0,0,-1,1)


def feasible(rows, ab, pq):
    # Strict inequalities. A forbidden a=b hyperplane can be avoided
    # in any relatively open feasible region unless already implied.
    if not ab and basis(rows+(AB,)) == rows:
        return False
    inequalities = {A, B, P, Q if pq else QP}
    for p in rows:
        k = next(i for i, x in enumerate(p) if x)
        inequalities = {eliminate(r, p, k) for r in inequalities}
    for k in range(4):
        # Fourier-Motzkin on the remaining free variables
        inequalities = ({r for r in inequalities if not r[k]} |
                        {eliminate(r, p, k) for p in inequalities if p[k] > 0
                         for r in inequalities if r[k] < 0})
    return not inequalities


def boundary(w, ab, pq):
    pair = (A, A if ab else B)
    single = ((P,), (P if pq else Q,))
    pieces = (pair, *single, pair[::-1], *single)
    gaps = tuple(pieces[x] for x in w)
    back = tuple(g[::-1] for g in gaps[::-1])
    return min(g[i:]+g[:i] for g in (gaps, back) for i in S)


def closure(gaps):
    dx, dy = 1, 0
    x, y = [0]*4, [0]*4
    for gap in gaps:
        for side in gap:
            for k, t in enumerate(side):
                x[k] += dx*t
                y[k] += dy*t
            dx, dy = dy, -dx  # right turn
        dx, dy = -dx, -dy  # replace the last right turn by left
    assert (dx, dy) == (1, 0)
    return basis((x, y))


def patterns(keys, ab, pq):
    eq = basis(tuple(row for use, row in ((ab, AB), (pq, QP)) if use))
    forms = {key: closure(key) for key in keys}
    spaces = {eq}
    for f in set(forms.values()):
        spaces |= {b for old in spaces if feasible(b := basis(old+f), ab, pq)}
    # Generic points on these spaces attain every simultaneous truth pattern.
    return {frozenset(key for key, f in forms.items() if basis(b+f) == b)
            for b in spaces}


def across(w, i):
    return PREV[w[(i+1) % 6]], NEXT[w[i]]


def reduce_words(words):
    while True:
        valid = set(words)
        for i in S:
            j = (i+3) % 6
            adjacent = {(w[j], w[(j+1) % 6]) for w in valid}
            valid = {w for w in valid if across(w, i) in adjacent}
        if len(valid) == len(words):
            return frozenset(valid)
        words = valid


def cases(groups, groups_key, pats, tags):
    result = set()
    for pat in pats:
        for tag in tags:
            initial = reduce_words([w for key in pat for w in groups[key]
                                    if all(PREV[w[i]] in tag[w[i-1]] for i in S)])
            by_key = defaultdict(list)
            for w in initial:
                by_key[groups_key[w]].append(w)
            for n in range(1, len(by_key)+1):
                for sub in combinations(by_key.values(), n):
                    result.add(reduce_words([w for group in sub for w in group]))
    return result - {frozenset()}


def boards(n):
    # For n>0 use all surjections onto groups of order n.
    # Otherwise use the open square, retaining only positive directions.
    if n < 0:
        yield tuple(tuple((k, (x+i)*3+y+j)
                          for k, (i,j) in enumerate(((1,0),(0,1),(-1,1)))
                          if 0 <= x+i < 3 and y+j < 3)
                    for x, y in product(range(3), repeat=2))
        return
    seen = set()
    for binary in ([False, True] if n == 4 else [False]):
        for a, b in product(range(n), repeat=2):
            def move(t, k):
                if binary:
                    return t ^ (a, b, a^b)[k]
                return (t+(a, b, b-a)[k]) % n
            order = [0]
            for t in order:
                for k in range(2):
                    if move(t, k) not in order:
                        order.append(move(t, k))
            if len(order) == n:
                seen.add(tuple(tuple((k, order.index(move(t, k))) for k in range(3))
                               for t in order))
    yield from sorted(seen)


def fits(words, board):
    # Assign in board order. Only check edges with both endpoints assigned.
    edges = [[] for _ in board]
    for u, row in enumerate(board):
        for i, v in row:
            edges[max(u,v)].append((u,i,v))
    assignment = []

    def visit(t):
        if t == len(board):
            return True
        for w in words:
            assignment.append(w)
            if all(across(assignment[u], i) == (assignment[v][i+3], assignment[v][(i+4)%6])
                   for u, i, v in edges[t]) and visit(t+1):
                return True
            assignment.pop()
        return False

    return visit(0)


if __name__ == "__main__":
    tags = list(tag_relations())
    sizes = [1,2,3,4,-3]
    grids = {n:list(boards(n)) for n in sizes}
    assert [len(tags), *map(len, grids.values())] == [108,1,3,4,7,1]
    expected = [(8,180,65,1,0,3), (1,10,4,0,0,0), (2,95,16,7,1,4), (1,18,4,0,0,0)]
    for (ab, pq), row in zip(product((False, True), repeat=2), expected):
        groups = defaultdict(list)
        groups_key = {}
        for indices in combinations(S, 2):
            for w in product(*[(0,3) if j in indices else (1,2,4,5) for j in S]):
                groups_key[w] = boundary(w, ab, pq)
                groups[groups_key[w]].append(w)
        assert len(groups_key) == 15360
        pats = patterns(groups, ab, pq)
        counts = Counter()
        for words in cases(groups, groups_key, pats, tags):
            for n in sizes:
                if any(fits(words, board) for board in grids[n]) == (n > 0):
                    counts[n] += 1
                    break
            else:
                raise AssertionError(words)
        answer = (len(pats), *(counts[n] for n in sizes))
        print(ab, pq, answer)
        assert answer == row
