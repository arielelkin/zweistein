'''Search mixed opposite-cut rows with unequal marked angles.'''

from collections import Counter
from functools import lru_cache
from importlib import import_module
from itertools import product

angular = import_module("opposite-cut-unequal-angular-flats")
common = import_module("opposite-mark-mixed")
rows = common.r


def species(pose):
    return (pose >> 2) & 1


def angular_form(a, b, c):
    if a & 8:
        a, b = b, a
    flip_b = b ^ 1
    i = 2 * species(c) + (c & 1)
    j = 2 * species(flip_b) + (flip_b & 1)
    s = -1 if c & 2 else 1
    t = -1 if flip_b & 2 else 1
    return angular.canonical(
        tuple(s * (p == i) - t * (p == j) for p in range(4))
        + (2 * species(a) - species(b) - species(c),)
    )


def gate_masks():
    forms = angular.equations()
    signatures = sorted(angular.signature_masks(forms))
    assert (len(forms), len(signatures)) == (80, 40564)
    byte_count = (len(signatures) + 7) // 8
    columns = [bytearray(byte_count) for _ in forms]
    for i, mask in enumerate(signatures):
        for j in rows.bits(mask):
            columns[j][i // 8] |= 1 << (i % 8)
    full = (1 << len(signatures)) - 1
    by_form = dict(zip(forms, (int.from_bytes(column, 'little') for column in columns)))
    by_form[(0,) * 5] = full
    by_form[(0, 0, 0, 0, 1)] = 0
    return full, {t: by_form[angular_form(*t)] for t in product(range(16), repeat=3)}


def triangle_at(d, i, j, k):
    # j and k are encoded with the half-turn bit toggled.
    if d == 0:
        return i, j ^ 1, k ^ 1
    if d == 1:
        return j, k, i ^ 1
    return k ^ 1, i, j ^ 1


def prune(q, full, gates):
    edges = {(d, i, j): full for d in range(3)
             for i in range(16) for j in rows.bits(q[d][i])}

    def key(d, i, j):
        if d < 3:
            return d, i, j
        return d - 3, i ^ 1, j ^ 1

    def supports(d, i, j):
        out = []
        for k in rows.bits(q[d+1][i] & q[d+2][j ^ 1]):
            gate = gates[triangle_at(d, i, j, k)]
            if gate:
                out.append((key(d+1, i, k), key(d+2, j ^ 1, k), gate))
        return out

    tests = {e: (supports(*e), supports(e[0], e[2], e[1])) for e in edges}
    while True:
        changed = False
        for e, both in tests.items():
            current = edges[e]
            if not current:
                continue
            for side in both:
                possible = 0
                for a, b, gate in side:
                    possible |= edges[a] & edges[b] & gate
                current &= possible
                if not current:
                    break
            if current != edges[e]:
                changed = True
                edges[e] = current
        if not changed:
            return edges


@lru_cache(maxsize=None)
def window(m, n, shear):
    edges = [[] for _ in range(m*n)]
    triangles = [[] for _ in range(m*n)]

    def index(x, y):
        if shear is None and not (0 <= x < m and 0 <= y < n):
            return None
        return ((y % n) * m) + (x + (shear or 0) * (y // n)) % m

    for y, x in product(range(n), range(m)):
        a = index(x, y)
        for d, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 1))):
            b = index(x+dx, y+dy)
            if b is not None:
                edges[max(a, b)].append((a, b, d))
        for sign in (-1, 1):
            b, c = index(x+sign, y), index(x, y+sign)
            if b is not None and c is not None:
                triangles[max(a, b, c)].append((a, b, c, int(sign < 0)))
    return edges, triangles


def solve(q, gates, bit, m, n, shear):
    edges, triangles = window(m, n, shear)
    word = []

    def visit(i):
        if i == m*n:
            return tuple(word)
        for pose in range(16):
            word.append(pose)
            if all(q[d][word[a]] >> (word[b] ^ 1) & 1 for a, b, d in edges[i]) and all(
                    gates[word[a] ^ flip, word[b] ^ flip, word[c] ^ flip] & bit
                    for a, b, c, flip in triangles[i]):
                witness = visit(i+1)
                if witness:
                    return witness
            word.pop()

    return visit(0)


def witness_mask(edges, gates, full, m, n, shear, word):
    edge_checks, triangle_checks = window(m, n, shear)
    result = full
    for pairs, triples in zip(edge_checks, triangle_checks):
        for a, b, d in pairs:
            result &= edges[d, word[a], word[b] ^ 1]
        for a, b, c, flip in triples:
            result &= gates[word[a] ^ flip, word[b] ^ flip, word[c] ^ flip]
    return result


def torus_search(q, gates, bit):
    for area in range(1, 13):
        for m in range(1, area+1):
            if area % m:
                continue
            n = area // m
            for shear in range(m):
                word = solve(q, gates, bit, m, n, shear)
                if word:
                    return m, n, shear, word


def run(limit=None):
    counts = Counter()
    full, gates = gate_masks()
    print('angular gates ready', flush=True)
    for x, lengths, q in common.lengths():
        edges = prune(q, full, gates)
        todo = 0
        for (d, i, j), mask in edges.items():
            if (i ^ j) & 8:
                todo |= mask
        counts['tables'] += 1
        counts['cases'] += todo.bit_count()
        while todo:
            bit = todo & -todo
            restricted = tuple(tuple(rows.mask(j for j in rows.bits(q[d][i])
                                               if edges[d, i, j] & bit)
                                     for i in range(16)) for d in range(3))
            solution = torus_search(restricted, gates, bit)
            if solution:
                m, n, shear, word = solution
                ok = witness_mask(edges, gates, full, m, n, shear, word)
                counts[m*n] += (todo & ok).bit_count()
            else:
                # A failed open test covers only this pattern. Edge-table
                # containment alone does not imply triangle containment.
                ok = bit
                if solve(restricted, gates, bit, 5, 5, None):
                    counts['residues'] += 1
                    print('residue', x, lengths, bit.bit_length()-1, flush=True)
                else:
                    counts['empty patches'] += 1
            assert ok & bit
            todo &= ~ok
        if counts['tables'] % 10 == 0:
            print(dict(counts), flush=True)
        if limit is not None and counts['tables'] == limit:
            break
    print(dict(counts), flush=True)


if __name__ == '__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv) > 1 else None)
