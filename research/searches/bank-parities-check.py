"""Independent checker for the metric-free face identifications.

Uses only native corner data, copy indices, and the two words.
Does not rely on the solver or the reconstruction code.
"""

import json
from collections import Counter
from pathlib import Path


def check(words, row):
    """Check all closed links and interval pairings, returning the required angle sums."""
    seen, equations, rays, splice, faces = set(), set(), {}, {}, set()

    def pair(table, x, y):
        assert x != y and x not in table and y not in table
        table[x] = y
        table[y] = x

    # An end of a side is (species, face number, length label, other incident label).
    for star, copies in row:
        assert star[0] in "FT"
        full = int(star[0] == "F")
        occurrence = star[1:].split()
        assert 2 + full <= len(occurrence) == len(copies)
        indices = []
        for j, ((letter, x, y), copy) in enumerate(zip(occurrence, copies)):
            species = "AB".index(letter)
            word = words[species]
            i = word.index(x)
            h = word.index(y)
            assert (i - h) % 5 in (1, 4)
            corner = i if (i - h) % 5 == 1 else h
            indices.append(species * 5 + corner)
            faces.add((species, copy))
            assert (species, copy, corner) not in seen
            seen.add((species, copy, corner))
            start = (species, copy, x, y)
            if j:
                pair(rays, end, start)
            else:
                first = start
            end = (species, copy, y, x)
        pair(rays if full else splice, end, first)
        equations.add((1 + full, tuple(sorted(indices))))
    assert 5 * len(faces) == len(seen) > 0
    assert rays and set(rays).isdisjoint(splice)
    assert len(rays) + len(splice) == 10 * len(faces)

    # Walk through the side to its opposite end and continue after each splice.
    consumed = set()
    ends = set(rays)
    sizes = Counter()

    def bank(e):
        labels = []
        while True:
            a, b, x, y = e
            assert e[:3] not in consumed, e
            consumed.add(e[:3])
            labels.append(x)
            i = words[a].index(x)
            z = words[a][(2*i - words[a].index(y)) % 5]
            far = (a, b, x, z)
            if far in rays:
                return far, labels
            e = splice[far]

    while ends:
        x = min(ends)
        y = rays[x]
        p, u = bank(x)
        q, v = bank(y)
        assert rays[p] == q
        for e in (x, y, p, q):
            ends.remove(e)
        assert sorted(u) == sorted(v)
        assert all(sorted(u[:k]) != sorted(v[:k]) for k in range(1, len(u)))
        sizes[len(u)] += 1
    assert len(consumed) == 5 * len(faces)
    return equations, len(faces), sizes


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "certificates/bank-parities.json"
    data = json.loads(path.read_text())
    counts = Counter()
    banks = Counter()
    for words, row in data:
        _, n, sizes = check(words.split(), row)
        counts[words, n] += 1
        banks.update(sizes)
    print("Gluings by words and face count", counts)
    print("Blocks by bank size", banks)
