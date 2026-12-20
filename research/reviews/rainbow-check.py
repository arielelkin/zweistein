"""Audit rainbow.md directly, including both printed tables."""
from itertools import permutations, product
from pathlib import Path


def cyclic(w):
    return min((w+w)[i:i+6] for i in range(6))


def name(w):
    for i in '012':
        if w.count(i) == 0:
            return 'A_' + i
    for i, j in permutations('012', 2):
        if w.count(i) == 3 and w.count(j) == 1:
            return 'B_{' + i + j + '}'
    return w


def audit_torus(m, n, k, triples, required):
    # Place translated copies directly in the plane, including a halo.
    assert 0 < m*n <= 8 and 0 <= k < m and len(triples) == m*n
    directions = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    labels = {}
    for a, b in product(range(-2, 3), range(-1, 2)):
        for t, triple in enumerate(triples):
            assert len(triple) == 3
            x, y = t % m + a*m + b*k, t // m + b*n
            for i, c in enumerate(triple):
                dx, dy = directions[i]
                labels[x, y, i] = labels[x+dx, y+dy, i+3] = c
    words = {cyclic(''.join(labels[x, y, d] for d in range(6)))
             for x, y in product(range(m), range(n))}
    assert words <= universe and {name(w) for w in words} == required
    return words


def table(allowed):
    # Read a neighbor star starting at the ray pointing to the center.
    # Recover its radial triple and two bits, with no outward-edge guess.
    result = {a+b+c: set() for a, b, c in product('012', repeat=3)
              if b not in (a, c)}
    for w in allowed:
        for i in range(6):
            b, side_l, left, _, right, side_r = w[i:] + w[:i]
            a, = set('012') - {b, side_l}
            c, = set('012') - {b, side_r}
            assert left in (a, b) and right in (b, c)
            result[a+b+c].add(str(int(left == b)) + str(int(right == b)))
    return result


def prune(allowed):
    pairs = table(allowed)
    result = set()
    for w in allowed:
        for t in product('01', repeat=6):
            if all(t[i-1]+t[i] in pairs[w[i-1]+w[i]+w[(i+1) % 6]]
                   for i in range(6)):
                result.add(w)
                break
    return result


def audit_tables():
    lines = Path(__file__).resolve().parents[1].joinpath('lemmas/rainbow.md').read_text()
    examples = []
    triples_seen = set()
    exceptional = [table(S), table(T)]
    for line in lines.splitlines():
        if not line.startswith(('| 0', '| 1', '| 2', '| 3', '| 4')):
            continue
        row = [s.strip() for s in line.strip('|').split('|')]
        if len(row) == 5:
            m, n, k, data, names = row
            examples.append(audit_torus(int(m), int(n), int(k), data.split(),
                                        set(names.strip('$').split(','))))
        else:
            abc, s, t = row
            for value, actual in zip([s, t], exceptional):
                expected = {'none': set(), 'all': {'00','01','10','11'}}.get(
                    value, set(value.split(', ')))
                assert actual[abc] == expected
                assert actual[abc[::-1]] == {p[::-1] for p in expected}
            triples_seen.update([abc, abc[::-1]])
    assert len(examples) == 6 and len(triples_seen) == 12
    return examples


if __name__ == '__main__':
    assert __debug__
    universe = {cyclic(''.join(w)) for w in product('012', repeat=6)
                if all(w[i] != w[i-1] for i in range(6))}
    assert len(universe) == 14
    assert {w for w in universe if cyclic(w[::-1]) != w} == {'012012', '021021'}
    S = {'020202', '010101', '010202', '010102', '010121'}
    T = {'020202', '010101', '010102', '012121', '020212'}
    assert not prune(S) and prune(T) == {'010101', '012121'}
    examples = audit_tables()
    supports = set()
    for row in examples:
        for p in permutations('012'):
            relabel = str.maketrans('012', ''.join(p))
            supports.add(frozenset(cyclic(w.translate(relabel)) for w in row))
    count = 0
    for mask in range(1 << len(universe)):
        allowed = {w for i, w in enumerate(sorted(universe)) if mask >> i & 1}
        if any(s <= allowed for s in supports):
            count += 1
        else:
            assert not prune(prune(allowed))
    assert count == 16225
    print(len(supports), 'periodic supports,', count, 'periodic lists,',
          (1 << len(universe)) - count, 'lists excluded')
