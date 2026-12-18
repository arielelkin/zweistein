"""Trivalent coronas of a mirror pentagon and heptagon with ≥6 lengths."""
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ, matrix

CERT = Path(__file__).resolve().parents[1] / 'certificates' / 'odd-area-coronas.json'
ANGLES = ((0, 1, 2, 2, 1), (3, 4, 5, 6, 7, 8, 9))


def palettes():
    """Pentagon vertex 0 fixed by the mirror. Renumber on first occurrence."""
    for a in ((0, 1, 2, 1, 0), (0, 1, 0, 1, 0), (0, 0, 1, 0, 0),
              (0, 1, 1, 1, 0), (0, 0, 0, 0, 0)):
        ka = len(set(a))

        def norm(word):
            labels = {j: j for j in range(ka)}
            return tuple(labels.setdefault(x, len(labels)) for x in word)

        def rec(w, k):
            if k + 7 - len(w) < 6:
                return
            if len(w) < 7:
                for x in range(k + 1):
                    yield from rec(w + (x,), max(k, x + 1))
            elif min(w) < ka and all(norm(p[i:] + p[:i]) >= w
                                      for p in (w, w[::-1]) for i in range(7)):
                yield a, w
        yield from rec((), ka)


def rings(words, host):
    """Match every side of host and both edges leaving each host vertex."""
    adj = defaultdict(list)
    for t, w in enumerate(words):
        for j, x in enumerate(w):
            left, right = w[j-1], w[(j+1) % len(w)]
            adj[x].append((left, right, t, j, 1))
            adj[x].append((right, left, t, j, -1))
    word = words[host]

    def rec(first, last, path):
        if len(path) == len(word):
            if first == last:
                yield path
        else:
            for a, b, t, j, d in adj[word[len(path)]]:
                if not path or last == a:
                    yield from rec(a if not path else first, b, path + ((t, j, d),))
    yield from rec(None, None, ())


def stars(words, host, ring):
    """Angle equalities around the root. Signs refer to native traversals."""
    eqs = set()
    for i, k in enumerate(ANGLES[host]):
        s, j, d = ring[i-1]
        t, l, e = ring[i]
        end = ANGLES[s][(j + (d == 1)) % len(words[s])]
        start = ANGLES[t][(l + (e == -1)) % len(words[t])]
        eqs.add(tuple(sorted((k, end, start))))
    return tuple(sorted(eqs))


def row_space(eqs):
    rows = [[1, 2, 2] + [0]*7 + [540], [0]*3 + [1]*7 + [900]]
    rows += [[q.count(i) for i in range(10)] + [360] for q in eqs]
    return matrix(QQ, rows).row_space()


def fails_angle_test(space):
    # A cheap necessary test only. Any system left will be handled universally.
    m = space.basis_matrix()
    x = m[:, :-1].solve_right(m[:, -1].column(0))
    v = m[:, :-1].right_kernel_matrix()
    return any(not any(v.column(i)) and not 90 < x[i] < 180 for i in range(10))


def torus(words, space):
    """Witness search only. Four direct copies with full opposite-traversal seams."""
    successor, prev, slot, angle = {}, {}, {}, {}
    for t, h in enumerate((0, 0, 1, 1)):
        for j, label in enumerate(words[h]):
            f = t, (j+1) % len(words[h])
            successor[t, j] = f
            prev[f] = t, j
            slot[t, j] = label
            angle[t, j] = ANGLES[h][j]

    def extend(pair, d, e):
        pending = [(d, e)]
        while pending:
            d, e = pending.pop()
            if d in pair:
                if pair[d] != e:
                    return False
                continue
            if d == e or e in pair or slot[d] != slot[e]:
                return False
            pair[d], pair[e] = e, d
            # Whenever two steps around a vertex are known, force the third.
            for a, b in ((d, e), (e, d)):
                c = successor[b]
                if c in pair:
                    f = successor[pair[c]]
                    if not row_space([(angle[a], angle[c], angle[f])]).is_subspace(space):
                        return False
                    pending.append((f, prev[a]))
                if prev[a] in pair:
                    f = pair[prev[a]]
                    if not row_space([(angle[f], angle[a], angle[c])]).is_subspace(space):
                        return False
                    pending.append((c, prev[f]))
        return True

    def rec(pair):
        if len(pair) == len(slot):
            return pair
        free = {d for d in slot if d not in pair}
        size = Counter(slot[d] for d in free)
        d = min(free, key=lambda e: (size[slot[e]], e))
        for e in sorted(free):
            candidate = dict(pair)
            if extend(candidate, d, e):
                out = rec(candidate)
                if out is not None:
                    return out

    pairs = rec({})
    assert pairs
    return [' '.join(''.join(map(str, pairs[t, j])) for j in range(len(words[t//2])))
            for t in range(4)]


def sweep():
    counts = Counter()
    entries = []
    for words in palettes():
        k = len(set(words[0] + words[1]))
        counts[f'palettes_{k}'] += 1
        rs = [list(rings(words, i)) for i in (0, 1)]
        if not all(rs):
            continue
        counts['both_rings'] += 1
        counts['indexed_ring_pairs'] += len(rs[0])*len(rs[1])
        eqs = [sorted({stars(words, h, ring) for ring in rs[h]}) for h in (0, 1)]
        groups = {}
        for ra, rb in product(*eqs):
            counts['star_set_pairs'] += 1
            q = tuple(sorted(set(ra) | set(rb)))
            space = row_space(q)
            if space.basis_matrix().pivots()[-1] != 10:
                groups.setdefault(space, q)
        counts['consistent_spaces'] += len(groups)
        keep = {s: q for s, q in groups.items() if not fails_angle_test(s)}
        counts['passing_fixed_angles'] += len(keep)
        for s, q in keep.items():
            if any(s != t and t.is_subspace(s) for t in keep):
                continue
            a, b = [''.join(map(str, w)) for w in words]
            record = {'a': a, 'b': b, 'stars': [''.join(map(str, triple)) for triple in q],
                      'dimension': int(10 - s.dimension())}
            if b == '0203445':
                record['obstruction'] = 'symmetry forces equal lengths of sides 3 and 6'
            else:
                record['partners'] = torus(words, s)
            entries.append(record)
            counts['maximal_spaces'] += 1
    return {'counts': dict(sorted(counts.items())), 'entries': entries}


if __name__ == '__main__':
    data = sweep()
    if sys.argv[1:] == ['--write']:
        CERT.write_text(json.dumps(data, indent=2) + '\n')
    assert data == json.loads(CERT.read_text())
    print(data['counts'])
