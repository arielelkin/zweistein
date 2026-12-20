"""Check seam components and equilateral disk exclusions independently of their search."""
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path

import hexall as review


def failed_disk(root, r, raw):
    assert len(raw) == 12 and all(type(x) in (str, int) for x in raw)
    x = list(map(Fraction, raw))
    scale = lcm(*(e.denominator for e in x))
    x = [int(e*scale) for e in x]
    assert root in (0, 6) and r in (1, 2)
    cells = [(i, j) for i in range(-r, r+1) for j in range(-r, r+1) if abs(i+j) <= r]
    # A variable ranges over complete ordered six-tuples at the cell.
    # Multiple choices of species or hand with exactly these values are immaterial.
    labels = {tuple(x[b + (i+k*d) % 6] for k in range(6))
              for b, i, d in product((0, 6), range(6), (-1, 1))}
    domain = {p: labels for p in cells}
    domain[0, 0] = {tuple(x[root:root+6])}
    triangles = []
    for i, j in cells:
        for d, slots in ((1, (0, 4, 2)), (-1, (3, 1, 5))):
            points = ((i, j), (i, j+d), (i+d, j))
            if all(p in domain for p in points):
                triangles.append(tuple(zip(points, slots)))
    assert len(triangles) == 6*r*r

    def feasible(dom):
        # Remove values without a completion on an incident triangle.
        changed = True
        while changed:
            changed = False
            for tri in triangles:
                a, b, c = [{t[s] for t in dom[p]} for p, s in tri]
                for (p, s), y, z in zip(tri, (b, c, a), (c, a, b)):
                    permitted = {-u-v for u in y for v in z}
                    reduced = {t for t in dom[p] if t[s] in permitted}
                    if not reduced:
                        return False
                    if reduced != dom[p]:
                        dom[p] = reduced
                        changed = True
        free = [p for p in dom if len(dom[p]) > 1]
        if not free:
            return True
        p = min(free, key=lambda q: len(dom[q]))
        return any(feasible(dom | {p: {t}}) for t in dom[p])

    assert not feasible(domain)


def main():
    directory = Path(__file__).parents[1] / 'certificates'
    def read(name):
        return json.loads((directory / f'hexall-{name}.json').read_text())
    w = (0,)*12
    mate = [6,14,18,16,10,21,0,20,12,22,4,15,8,19,1,11,3,23,2,13,7,5,9,17]
    assert review.gluing(w, [1,1,-1,-1], mate) == [(0,1,3),(2,4,5)]
    # For the alternating construction each vertex meets two A and one B
    # at slots of the same parity.
    mate = [None]*18
    for i, j in product(range(3), range(3)):
        u, v = 6*i+j, 6*((i+(-1)**j) % 3)+j+3
        mate[u], mate[v] = v, u
    for t in review.gluing(w, [1,1,2], mate):
        assert t[1] < 6 <= t[2] and len({i%2 for i in t}) == 1
    rows = [('alt'+str(i), *row) for i, row in enumerate(read('alternating'))]
    rows.extend((k, cells, []) for k, cells in read('mirror').items())
    rows.extend((k, *row) for k, row in read('joint').items())
    for name, cells, cuts in rows:
        for faces, mate in cells:
            assert review.gluing(w, faces, mate) == review.test['gluing'](w, faces, mate)
        for (root, r), raw in cuts:
            failed_disk(root, r, raw)
        print(name, 'faces', Counter(len(f) for f, m in cells),
              'roots and radii', Counter(tuple(k) for k, _ in cuts), flush=True)


if __name__ == '__main__':
    main()
