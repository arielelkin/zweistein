"""Audit the Sphinx motif and star table using oriented boundaries only."""

from collections import Counter, defaultdict
from itertools import product
import json
from math import gcd
from pathlib import Path


P = ((0, 0), (3, 0), (2, 1), (1, 1), (0, 2))
REPS = tuple(product(range(3), range(2)))
STAR_TABLE = {
    (0, 0): ((5, 8), (2424, 2421, 2423, 1344)),
    (0, 1): ((3, 1), (1411, 1413)),
    (1, 0): ((3, 8), (2424, 1343, 1341, 1344)),
    (1, 1): ((1, 1), (1414, 1413)),
    (2, 0): ((4, 8), (2424, 1344)),
    (2, 1): ((2, 1), (1414, 1413)),
}


def translate(poly, x, y):
    return tuple((a+x, b+y) for a, b in poly)


def child(i, x, y, s):
    # Apply the embedding from an order-j child into its order-(j+1)
    # parent, s = 2^j. Use explicit maps in the native coordinate basis.
    return (None, (3*s-x-y, y), (y, 4*s-x-y),
            (s+x+y, 2*s-y), (6*s-x-y, y))[i]


def placed(address):
    poly = P
    for j, i in enumerate(reversed(address)):
        poly = tuple(child(i, x, y, 2**j) for x, y in poly)
    return poly


def boundary(poly):
    area2 = sum(x*v-y*u for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1]))
    assert area2
    if area2 < 0:
        poly = poly[::-1]
    for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1]):
        k = gcd(u-x, v-y)
        a, b = (u-x)//k, (v-y)//k
        assert a*a + a*b + b*b == 1
        for j in range(k):
            yield x+a*j, y+b*j, a, b


def net(patch, shear=None):
    """Signed multiplicities of oriented elementary segments."""
    counts = Counter()
    for poly in patch:
        for x, y, a, b in boundary(poly):
            sign = 1
            if (a, b) < (0, 0):
                x, y, a, b, sign = x+a, y+b, -a, -b, -1
            if shear is not None:
                x, y = (x - (y//2)*shear) % 3, y % 2
            counts[x, y, a, b] += sign
    return counts


def stars(patch, shear=None):
    groups = defaultdict(list)
    for poly in patch:
        for x, y, _, _ in boundary(poly):
            v = (x, y) if shear is None else ((x-(y//2)*shear) % 3, y % 2)
            groups[v].append(translate(poly, -x, -y))
    return {v: tuple(sorted(group)) for v, group in groups.items()}


def main():
    data = json.loads(Path("research/certificates/sphinx-periodic-approximants.json").read_text())
    for n in (1, 4):
        patch = {int("".join(map(str, addr))): placed(addr)
                 for addr in product(range(1, 5), repeat=n)}
        assert net(patch.values()) == net([tuple((x*2**n, y*2**n) for x, y in P)])
    drawing = data["drawing"]
    assert json.loads(json.dumps(list(patch.values()))) == drawing["order4_sphinxes"]
    occurrences = stars(patch.values())
    legal = set(occurrences.values())
    cover_count = 0
    hits = []
    for shear, flip, turns, (x, y) in product(range(3), range(2), range(6), REPS):
        q = tuple((b, a) for a, b in P) if flip else P
        for _ in range(turns):
            q = tuple((-b, a+b) for a, b in q)
        motif = [P, translate(q, x, y)]
        if net(motif, shear) != Counter():
            continue
        cover_count += 1
        links = stars(motif, shear)
        assert sorted(links) == list(REPS)
        if all(link in legal for link in links.values()):
            hits.append((shear, flip, turns, (x, y)))
            assert drawing["periods"] == [[3, 0], [2, 2]]
            assert json.loads(json.dumps(motif)) == drawing["faces"]
            assert len(data["stars"]) == 6
            for v, row in zip(REPS, data["stars"]):
                (a, b), words = STAR_TABLE[v]
                assert links[v] == occurrences[a, b]
                assert links[v] == tuple(translate(patch[w], -a, -b) for w in words)
                assert list(v) == row["vertex"] and [a, b] == row["order4_vertex"]
                assert json.loads(json.dumps(links[v])) == row["centered_polygons"]
    assert cover_count == 3 and hits == [(2, 0, 3, (1, 0))]
    print("216 trials, 3 covers, 1 hit. All 6 complete boundary stars and 16 addresses agree.")


if __name__ == "__main__":
    main()
