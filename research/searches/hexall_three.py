"""Verify the additional systems when both hexagons use exactly the same three lengths."""
import json
from itertools import product
from pathlib import Path
import z3

from hexall import key, orbit, prune, verify


def candidates():
    # Keep one representative under dihedral symmetry alone. Colors stay fixed.
    singles = [v for v in product(range(3), repeat=6)
               if len(set(v)) == 3 and v == min(orbit(v))]
    return {key(u + v) for i, u in enumerate(singles) for v in singles[:i+1]
            if prune(u + v)}


if __name__ == '__main__':
    z3.set_param("smt.arith.solver", 2)
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-three.json').read_text())
    assert len(data) == 232 and {key(tuple(map(int, w))) for w in data} == candidates()
    for word, (cells, patches) in data.items():
        w = tuple(map(int, word))
        verify(w, prune(w), cells, patches)
    print('Verified', len(data), 'word pairs,',
          sum(len(a) for a, _ in data.values()), 'gluings and',
          sum(len(b) for _, b in data.values()), 'patch exclusions')
