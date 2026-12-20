"""Finite stars of the exact five-step sun. No solver calls."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product, permutations
from fractions import Fraction
from pathlib import Path
from penrose_vertex_expand import board, rhombs

stars = list(board())
index = {x: k for k, s in enumerate(stars) for x in s}
assert len(rhombs) == 430 and Counter(map(len, stars)) == {3:215, 4:35, 5:101, 6:10, 7:25}
assert len(index) == sum(map(len, stars))
tags = {7: [(3,0), (3,1), (3,2), (3,3), (4,1), (4,2)],
        8: [(3,0), (3,1), (3,2), (4,0), (4,1)]}


def regions(k):
    if k == 2:
        return [(0,1,2,3)]
    return [(k, k+1, k+2), (k, k+2, (k+3) % 4)]


def witness(n, word):
    x = list(map(int, word))
    assert len(x) == len(rhombs) and set(x) == {0, 1, 2}
    degree = [len(s) + sum(x[i] == j % 2 for i, j in s) for s in stars]
    assert set(degree) == {5, n}
    seen = set()
    for i, k in enumerate(x):
        if all((i, j) in index for j in range(4)):
            for region in regions(k):
                seen.add((len(region), sum(degree[index[i, j]] == n for j in region)))
    assert seen == set(tags[n])
    print(n, 'witness', Counter(degree), 'unsplit', x.count(2))


def support(rows):
    # For each column and each domain mask, bits index rows with allowed entries.
    return tuple(tuple(sum(1 << j for j, r in enumerate(rows) if dom >> r[i] & 1)
                       for dom in range(8)) for i in range(len(rows[0]))) if rows else ()


@cache
def star_table(n, parities, restriction):
    shape, allowed = restriction
    rows = []
    d = len(parities)
    for row in product(range(3), repeat=d):
        sides = d + sum(a == b for a, b in zip(row, parities))
        if sides in (5, n) and (shape != sides or row.count(2) in allowed):
            rows.append(row + (int(sides == n),))
    return support(rows)


@cache
def rhomb_table(forbidden):
    return support([(k,) + row for k in range(3) for row in product(range(2), repeat=4)
                    if all((len(g), sum(row[j] for j in g)) != forbidden for g in regions(k))])


def contradiction(n, restriction=(0, ()), forbidden=None):
    """Refute a restriction on quad counts or omission of one region type."""
    N = len(rhombs)
    constraints = []
    for k, s in enumerate(stars):
        table = star_table(n, tuple(j % 2 for i, j in s), restriction)
        if not table:
            return True
        constraints.append(([i for i, j in s] + [N+k], table))
    if forbidden:
        for i in range(N):
            if all((i, j) in index for j in range(4)):
                ids = [i] + [N+index[i, j] for j in range(4)]
                constraints.append((ids, rhomb_table(forbidden)))
    attached = defaultdict(set)
    for c, (ids, table) in enumerate(constraints):
        for v in ids:
            attached[v].add(c)

    def conflict(dom, queue):
        while queue:
            c = queue.pop()
            ids, table = constraints[c]
            ok = -1
            for v, s in zip(ids, table):
                ok &= s[dom[v]]
            if not ok:
                return True
            for v, s in zip(ids, table):
                if dom[v] in (1, 2, 4):
                    continue
                choices = sum(b for b in (1, 2, 4) if ok & s[b])
                if choices != dom[v]:
                    dom[v] = choices
                    queue.update(attached[v] - {c})
        return False

    def refute(dom, queue):
        if conflict(dom, queue):
            return True
        # Probe each remaining value. Discard only those causing a conflict.
        while True:
            changed = False
            candidates = []
            for v in attached:
                if dom[v] in (1, 2, 4):
                    continue
                impact = []
                for b in (1, 2, 4):
                    if not dom[v] & b:
                        continue
                    new = dom.copy()
                    new[v] = b
                    if conflict(new, attached[v].copy()):
                        dom[v] ^= b
                        if not dom[v] or conflict(dom, attached[v].copy()):
                            return True
                        changed = True
                    elif forbidden == (3,2) and n == 8:
                        impact.append(sum(x != y for x, y in zip(dom, new)))
                if impact:
                    candidates.append((min(impact), sum(impact), v))
            if not changed:
                break
        # Only one case needs branching. False means "no refutation".
        if not candidates:
            return False
        v = max(candidates)[2]
        for b in (1, 2, 4):
            if dom[v] & b:
                new = dom.copy()
                new[v] = b
                if not refute(new, attached[v].copy()):
                    return False
        return True

    return refute([7]*N + [3]*len(stars), set(range(len(constraints))))


def pair_values(d, a, b, count):
    """d-gon with count copies of u, and a*u + b*v = target (supplied below)."""
    det = count*b - (d-count)*a
    assert det
    return lambda target: (Fraction((d-2)*b - (d-count)*target, det),
                           Fraction(count*target - (d-2)*a, det))


def triple_palettes(d):
    # A homogeneous triple using zero or one copy of the first value, up to swap.
    for count in range(1, d):
        for a in (0, 1):
            u, v = pair_values(d, a, 3-a, count)(2)
            if 0 < min(u, v) < max(u, v) < 1:
                yield (u,)*count + (v,)*(d-count)


def fits(n, p, q):
    return all(any(sum(seq) == 2 for seq in product(*([set(p)]*(v-c) + [set(q)]*c)))
               for v, c in tags[n])


def angles():
    for p in triple_palettes(5):
        if all(any(seq[i-1] + x == 1 for i, x in enumerate(seq)) for seq in set(permutations(p))):
            continue
        assert not any(fits(7, p, q) for q in triple_palettes(7))
        for count in range(1, 8):
            # A PPO vertex, naming the O value used there u.
            for x, y in product(set(p), repeat=2):
                u, v = pair_values(8, 1, 0, count)(2-x-y)
                if 0 < u < 1 and 0 < v < 1 and fits(8, p, (u, v)):
                    assert min(u, v, *p) >= Fraction(1,2)
                    assert p.count(Fraction(1,2)) < 3


def main():
    words = (Path(__file__).parents[1] / 'certificates' / 'flip-dual.txt').read_text()
    pairs = [row.split() for row in words.splitlines()]
    assert [int(n) for n, word in pairs] == [7, 8]
    for key, word in pairs:
        n = int(key)
        witness(n, word)
        assert contradiction(n, (5, tuple(range(n-5))))
        for q in range(13-n):
            assert contradiction(n, (n, (q,)))
        for tag in tags[n]:
            assert contradiction(n, forbidden=tag)
        print(n, 'quad counts and forced vertex types verified')
    for n in range(9, 14):
        assert contradiction(n)
    angles()
    print('higher degrees and angle exclusions verified')


if __name__ == '__main__':
    main()
