"""Independent finite check of the mirror P5-Q7 reduction and six symbolic tori."""
from itertools import product
from pathlib import Path
import json

from sage.all import QQ, SetPartitions, matrix

cert = Path(__file__).resolve().parents[1] / 'certificates' / 'odd-area-coronas.json'
entries = json.loads(cert.read_text())['entries']
labels = ('01221', '3456789')


def canonical(a, b):
    def rename(s):
        key = {}
        return ''.join(str(key.setdefault(x, len(key))) for x in s)
    return min(rename(a + p[j:] + p[:j]) for p in (b, b[::-1]) for j in range(7))


def partitions():
    """Ten free length positions. Identify mirror partners by expansion."""
    for k in range(6, 10):
        for partition in SetPartitions(10, k):
            s = [''] * 10
            for i, block in enumerate(partition):
                for j in block:
                    s[j-1] = str(i)
            if set(s[:3]) & set(s[3:]):
                yield canonical(''.join(s[int(i)] for i in '01210'), ''.join(s[3:]))


def links(a, b):
    # For each possible side, record the two pairs (adjacent color, corner).
    adj = {x: set() for x in a+b}
    for w, names in zip((a, b), labels, strict=True):
        for j, x in enumerate(w):
            k = (j+1) % len(w)
            l, r = (w[j-1], names[j]), (w[k], names[k])
            adj[x].update(((l, r), (r, l)))

    def possibilities(word, names):
        chains = {(l, r, frozenset()) for l, r in adj[word[0]]}
        for x, v in zip(word[1:], names[1:], strict=True):
            chains = {(first, r, q | {''.join(sorted(v+p[1]+l[1]))})
                      for first, p, q in chains for l, r in adj[x] if p[0] == l[0]}
        return {q | {''.join(sorted(names[0]+last[1]+first[1]))}
                for first, last, q in chains if first[0] == last[0]}
    return product(possibilities(a, labels[0]), possibilities(b, labels[1]))


def equations(stars):
    names = list('0123456789')
    return matrix(QQ, [[s.count(j) for j in names] + [rhs]
                       for s, rhs in [(labels[0], 540), (labels[1], 900)] +
                       [(s, 360) for s in stars]])


def check_completeness():
    words = set(partitions())
    assert len(words) == 2140
    survivors = set()
    for w in words:
        for l, r in links(w[:5], w[5:]):
            m = equations(l | r)
            # Obvious contradiction or a forced angle outside (90,180).
            if any(not any(row[:10]) and row[-1] for row in m.echelon_form()):
                continue
            if any(sum(x != 0 for x in row[:10]) == 1 and not 90 < row[-1] < 180
                   for row in m.echelon_form()):
                continue
            assert any(e['a'] + e['b'] == w and
                       m.stack(equations(e['stars'])).rank() == m.rank() for e in entries)
            survivors.add(w)
    assert survivors == {e['a'] + e['b'] for e in entries}


def check_surface(e):
    words = [e['a'], e['a'], e['b'], e['b']]
    darts = {(t, j) for t, w in enumerate(words) for j in range(len(w))}
    pair = {(t, j): tuple(map(int, target)) for t, row in enumerate(e['partners'])
            for j, target in enumerate(row.split())}
    assert set(pair) == darts
    connected = {0}
    for _ in range(3):
        connected |= {b for (t, _), (b, _) in pair.items() if t in connected}
    assert connected == set(range(4))
    rotate = {}
    for d, g in pair.items():
        assert d != g and pair[g] == d
        t, j = d
        h, k = g
        assert words[t][j] == words[h][k]
        rotate[d] = h, (k+1) % len(words[h])
    seen = set()
    for d in darts:
        orbit = (d, rotate[d], rotate[rotate[d]])
        assert len(set(orbit)) == 3 and rotate[orbit[-1]] == d
        seen.add(''.join(sorted(labels[t//2][j] for t, j in orbit)))
    assert seen == set(e['stars'])


if __name__ == '__main__':
    check_completeness()
    for entry in entries:
        if 'partners' in entry:
            check_surface(entry)
        else:
            assert entry['b'] == '0203445'
            assert sorted(entry['stars']) == ['033', '066', '124', '125', '778', '899']
    print('All reduced words covered. Six connected flat tori and one symmetry conflict.')
