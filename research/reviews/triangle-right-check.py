"""Independent exhaustive right-triangle review. No imports from the search."""
import json
from itertools import permutations, product
from pathlib import Path


def readings(word):
    for order in word, word[::-1]:
        for start in range(len(order)):
            yield order[start:] + order[:start]


def inventory():
    # Generate proper cyclic words before testing angles. Units of pi/12.
    for n in range(4, 13):
        for bits in product((1, 2), repeat=n - 1):
            rays = [0]
            for step in bits:
                rays.append((rays[-1] + step) % 3)
            if rays[-1] == 0:
                continue
            # Ensure inclusion of words omitting 0.
            for base in (0, 1):
                w = tuple((r + base) % 3 for r in rays)
                if w != min(readings(w)):
                    continue
                corners = [3 - w[j-1] - w[j] for j in range(n)]
                x, y, h = (corners.count(i) for i in range(3))
                yield w, (x == y and x + h == 4, 2*x + 4*y + 6*h == 24,
                          3*x + 3*y + 6*h == 24)


def vertex_words(cell):
    labels, mates = cell
    n = len(labels)
    assert n and len(mates) == n and n % 3 == 0
    # Link nodes are ends of undirected edges. Every corner joins
    # the terminal end of one side to the initial end of the next.
    links = {}
    endpoints = {}
    for i, j in enumerate(mates):
        assert 0 <= j < n and j != i and mates[j] == i
        assert labels[i] == labels[j]
        if i < j:
            endpoints[i] = (i, j)
            endpoints[j] = (j, i)
            links[i], links[j] = [], []
    for first in range(0, n, 3):
        assert sorted(labels[first:first+3]) == [0, 1, 2]
        for j in range(3):
            u = endpoints[first + j][1]
            v = endpoints[first + (j+1) % 3][0]
            links[u].append(v)
            links[v].append(u)
    words = []
    while links:
        start = current = next(iter(links))
        prev = None
        word = []
        while True:
            word.append(labels[current])
            a, b = links.pop(current)
            assert a != b and current not in (a, b)
            assert prev is None or prev in (a, b)
            prev, current = current, (b if a == prev else a)
            if current == start:
                break
        words.append(min(readings(tuple(word))))
    assert len(words)*6 == n
    return frozenset(words)


def forbid(allowed):
    # All words here read counterclockwise, even across a shared side.
    # A corner starts at the outgoing edge of a CCW face boundary.
    corners = {pair: set() for pair in permutations(range(3), 2)}
    for w in allowed:
        for r in readings(w):
            corners[r[:2]].add(r)
    faces = set()
    for order in [(0, 1, 2), (0, 2, 1)]:
        choices = [corners[order[i], order[i-1]] for i in range(3)]
        for stars in product(*choices):
            sides = []
            for i, u in enumerate(stars):
                v = stars[(i+1) % 3]
                sides.append((u, v[1:] + v[:1]))
            faces.add(tuple(sides))
    while faces:
        opposite = {(v, u) for f in faces for u, v in f}
        new = {f for f in faces if all(side in opposite for side in f)}
        assert len(new) < len(faces), allowed
        faces = new


def check(domain, maps, expected):
    fits = [words for words in maps if words <= domain]
    bits = {w: 1 << i for i, w in enumerate(sorted(domain))}
    masks = [sum(bits[w] for w in words) for words in fits]
    residues = {L for L in range(1 << len(bits))
                if all(L & mask != mask for mask in masks)}
    maximal = [L for L in residues
               if all(L | b not in residues for b in bits.values() if not b & L)]
    assert (len(domain), len(maximal)) == expected
    for L in residues:
        forbid({w for w in bits if L & bits[w]})
    print(len(domain), 'words,', len(fits), 'maps,', len(residues),
          'lists excluded,', len(maximal), 'maximal')


if __name__ == '__main__':
    assert __debug__
    source = Path(__file__).resolve().parents[1] / 'certificates/triangle-right.json'
    cells = json.loads(source.read_text())
    maps = {vertex_words(cell) for cell in cells}
    assert len(maps) == len(cells) == 35
    domains = [{w for w, tests in inventory() if tests[i]} for i in range(3)]
    assert all(any(m <= d for d in domains) for m in maps)
    for domain, expected in zip(domains, [(10, 2), (15, 5), (18, 8)]):
        check(domain, maps, expected)
