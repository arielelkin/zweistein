"""Find a periodic Sphinx array with all flags at each lattice vertex legal."""

from collections import Counter
import argparse
from itertools import product
import json
from pathlib import Path
from sphinx_fusion_sweep import ACTIONS, SPHINX, source_patch, dissection, move, polygon_atoms, vertices


OUTPUT = Path("research/certificates/sphinx-periodic-approximants.json")
REPS = tuple(product(range(3), range(2)))


def shift(p, u):
    x, y = u
    return tuple((a+x, b+y) for a, b in p)


def link(p):
    x, y = p
    return ((x, y, 0), (x-1, y, 0), (x-1, y, 1),
            (x-1, y-1, 1), (x, y-1, 1), (x, y-1, 0))


def star(v, owner):
    return tuple(sorted({shift(owner(t), (-v[0], -v[1])) for t in link(v)}))


def lookup(pp):
    atoms = {}
    verts = set()
    for p in pp:
        for t in polygon_atoms(p):
            assert t not in atoms
            atoms[t] = p
            verts.update(vertices(t))
    sols = {}
    for v in sorted(verts):
        if all(t in atoms for t in link(v)):
            sols.setdefault(star(v, atoms.__getitem__), v)
    return sols


def quotient(faces, b):
    def reduce(t):
        x, y, k = t
        return (x-b*(y//2)) % 3, y % 2, k

    atoms = {}
    for p in faces:
        for t in polygon_atoms(p):
            if reduce(t) in atoms:
                return None
            atoms[reduce(t)] = (p, t)
    assert len(atoms) == 12

    def owner(t):
        p, source = atoms[reduce(t)]
        return shift(p, (t[0]-source[0], t[1]-source[1]))

    return [star(v, owner) for v in REPS]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rule = dissection()
    source = source_patch(4, rule, "whole")
    seen = lookup(source)
    summary = Counter()
    hits = []
    for b, a, r in product(range(3), ACTIONS, REPS):
        faces = (SPHINX, move(SPHINX, a, r))
        stars = quotient(faces, b)
        if stars is None:
            summary["collision"] += 1
        elif any(s not in seen for s in stars):
            summary["outside_order_4"] += 1
        else:
            summary["witness"] += 1
            hits.append((b, a, r))
    assert sum(summary.values()) == 216
    assert (2, (0, 3), (1, 0)) in hits
    base = (SPHINX, move(SPHINX, (0, 3), (1, 0)))
    stars = quotient(base, 2)
    data = {
        "basis": ["(1,0)", "(1/2,sqrt(3)/2)"],
        "id": "sphinx-legal-star-periodic",
        "rule": rule, "counts": summary, "hits": hits,
        "stars": [
            {"vertex": v, "order4_vertex": seen[s], "centered_polygons": s}
            for v, s in zip(REPS, stars)
        ],
        "drawing": {
            "periods": [(3, 0), (2, 2)], "faces": base,
            "periodic_patch": [shift(p, (3*i+2*j, 2*j))
                               for i, j in product(range(-3, 4), repeat=2) for p in base],
            "order4_sphinxes": source,
        },
    }
    text = json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n"
    if args.check:
        assert OUTPUT.read_text() == text
    else:
        OUTPUT.write_text(text)
    print(summary, hits)
    print([(s["vertex"], s["order4_vertex"]) for s in data["stars"]])


if __name__ == "__main__":
    main()
