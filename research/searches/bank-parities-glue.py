"""Reconstruct the copy assignments from the expanded star lists in the JSON."""

from collections import defaultdict
from itertools import permutations
import json
from pathlib import Path
import runpy


def adj(i, d):
    return i // 5 * 5 + (i + d) % 5


def solve(row):
    """Use w = concatenated side words, and a list of (full, directed sectors)."""
    # Each sector occurrence j uses darts 2j and 2j+1 on side i and i-1.
    # r exchanges darts across a ray or the outside splice of a T.
    # o exchanges the ends of a side, to be determined by the search.
    r, kind, label, sector = {}, {}, {}, {}
    idx = defaultdict(list)
    n = 0

    def link(x, y, splice=False):
        r[x], r[y] = y, x
        kind[x] = kind[y] = 's' if splice else ('w' if label[x] == label[y] else 'm')

    for f, p in row:
        for i, (j, d) in enumerate(p):
            x = 2 * n + int(d < 0)
            for y in [2*n, 2*n + 1]:
                sector[y] = j
                label[y] = w[j if y % 2 == 0 else adj(j, -1)]
            idx[j].append(n)
            if i == 0:
                begin = x
            else:
                link(prev, x)
            prev = x ^ 1
            n += 1
        link(prev, begin, not f)
    if any(len(idx[i]) != len(idx[i // 5 * 5]) for i in range(10)):
        return None

    slots, o = {}, {}

    def possible(x):
        y, z = o[x], r[x]
        if kind[x] == 'w':
            return (y != z and kind[y] == 'w'
                    and sector[r[y]] == adj(sector[z], 1 if z % 2 == 0 else -1)
                    and r[y] % 2 != z % 2 and (z not in o or o[z] == r[y]))
        return kind[x] != 'm' or kind[y] == 's'

    def path(x):
        labels = []
        for _ in range(len(r)):
            labels.append(label[x])
            x = o[x]
            if kind[x] == 'm':
                return labels, x
            x = r[x]
        assert False

    def ok():
        total = 0
        for x in r:
            if kind[x] != 'm':
                continue
            p, j = path(x)
            q, k = path(r[x])
            total += len(p)
            if sorted(p) != sorted(q) or r[j] != k or x in (j, k):
                return False
        return total == sum(k != 'w' for k in kind.values())

    def dfs():
        if len(slots) == 10:
            if not ok():
                return None
            face = {v: u for t in slots.values() for u, v in enumerate(t)}
            return [[face[i] for i in range(n)]]

        def score(i):
            return (-len(idx[i]), sum(adj(i, d) in slots for d in (-1, 1)), -i)

        i = max((j for j in range(10) if j not in slots), key=score)
        # Fix the first index of each species by renumbering its copies.
        choices = permutations(idx[i]) if any(j // 5 == i // 5 for j in slots) else (idx[i],)
        for t in choices:
            slots[i] = t
            keys = []
            for d in (1, -1):
                if adj(i, d) in slots:
                    for m, k in zip(t, slots[adj(i, d)]):
                        x, y = 2*m + int(d < 0), 2*k + int(d > 0)
                        o[x], o[y] = y, x
                        keys.extend([x, y])
            if all(possible(x) for x in o):
                z = dfs()
                if z:
                    return z
            for x in keys:
                del o[x]
            del slots[i]
    return dfs()


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    data = json.loads((here.parent / 'certificates/bank-parities.json').read_text())
    e = runpy.run_path(str(here / 'bank-parities.py'))
    for kw in e['cases']:
        w = ''.join(kw)
        e['setup'](kw)
        stars = {e['fmt'](st): st for st in e['setup'].__globals__['legal']}
        for key, row in data:
            if key == ' '.join(kw):
                result, = solve([stars[t] for t, _ in row])
                assert result == [int(x) for _, copies in row for x in copies]
    print('Reconstructed copy assignments for', len(data), 'gluings')
