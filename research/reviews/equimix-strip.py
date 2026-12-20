"""Independent aligned-seam check using edge positions and a prefix tree."""
from collections import defaultdict
from itertools import product


def banks():
    for n in range(1, 12):
        for w in product('012', repeat=n):
            if w.count('2') <= 1 and all(4*n - 3*w.count(a) <= 29 for a in '01'):
                yield ''.join(w)


def encode(w):
    # Each edge remembers the index of its owner.
    edges = [i for i, a in enumerate(w) for _ in range(1 if a == '0' else 2)]
    out = ''
    joins = {}
    for k, (i, j) in enumerate(zip(edges, edges[1:])):
        if i == j:
            out += w[i]
        else:
            out += 'M' if {w[i], w[j]} == {'0', '1'} else 'J'
            if '2' not in (w[i], w[j]):
                joins[k] = i
    return out, joins


def compatible(s, trie, i=0, run=0):
    if i == len(s):
        yield trie['word']
        return
    for b, nxt in trie.items():
        a = s[i]
        if (a in '12' and b in '12') or {a, b} == {'M', '1'}:
            continue
        r = run+1 if '1' in (a, b) else 0
        if r < 5:
            yield from compatible(s, nxt, i+1, r)


def main():
    lookup = {w: encode(w) for w in banks()}
    tries = defaultdict(dict)
    for w, (s, _) in lookup.items():
        node = tries[len(s)]
        for a in s:
            node = node.setdefault(a, {})
        assert not node
        node['word'] = w
    pairs = {}
    for u, (s, joins) in lookup.items():
        for v in compatible(s, tries[len(s)]):
            pairs[u, v] = {j for k, j in joins.items() if lookup[v][0][k] == '1'}
    print(len(lookup), len(pairs))
    opposite = {w: ''.join({'0':'1','1':'0','2':'2'}[a] for a in w) for w in lookup}
    while True:
        adjacency = defaultdict(list)
        for u, v in pairs:
            adjacency[u].append(v)
        def supported(u, v):
            other = opposite[u]
            return any(pairs[u, v].isdisjoint(pairs[other, t]) for t in adjacency[other])
        kept = {(u, v): e for (u, v), e in pairs.items()
                if supported(u, v) and supported(v, u)}
        print(len(kept))
        if kept == pairs:
            break
        pairs = kept
    assert len(pairs) == 16
    for u, v in sorted(pairs):
        assert (v, u) in pairs
        assert {u[0], v[0]} == {u[-1], v[-1]} == {'0', '1'}
        if u < v:
            print(u, v)


if __name__ == '__main__':
    main()
