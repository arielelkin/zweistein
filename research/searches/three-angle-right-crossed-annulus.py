"""Exact mixed repeated cell for the crossed outgoing 01022 annulus."""

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
from math import ceil, floor
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("strips", HERE / "three-angle-right-glide-strips.py")
strips = module_from_spec(spec)
spec.loader.exec_module(strips)

add, sub, neg, scale, cross = (strips.add, strips.sub, strips.neg, strips.scale, strips.cross)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def certificate():
    p = strips.native((152, 92, 156, 35, 111))
    q = strips.native((156, 64, 152, 35, 83))
    p_shift, q_shift = (neg(strips.reflect(poly[2])) for poly in (p, q))
    gq = [add(strips.reflect(v), q_shift) for v in q]
    stride = add(strips.reflect(p_shift), q_shift)

    def reflection(v):
        return sub(v, scale(stride, 2 * dot(v, stride) / dot(stride, stride)))

    shift = sub(gq[4], reflection(p[3]))

    def join(v):
        return add(reflection(v), shift)

    assert join(p[4]) == gq[3]
    basis = [stride, join(shift)]
    faces = [p, gq, list(map(join, p)), list(map(join, gq))]
    determinant = cross(*basis)
    assert determinant
    assert sum(map(strips.area, faces)) == abs(determinant)
    coords = [[(cross(v, basis[1])/determinant, cross(basis[0], v)/determinant)
               for v in face] for face in faces]
    boxes = [[(min(axis), max(axis)) for axis in zip(*poly)] for poly in coords]
    for i, j in product(range(len(faces)), repeat=2):
        ranges = [range(ceil(lo-hi_j), floor(hi-lo_j)+1)
                  for (lo, hi), (lo_j, hi_j) in zip(boxes[i], boxes[j])]
        for m, n in product(*ranges):
            if (i, j, m, n) == (i, i, 0, 0):
                continue
            delta = add(scale(basis[0], m), scale(basis[1], n))
            assert strips.separated(faces[i], [add(v, delta) for v in faces[j]])
    return basis, faces


if __name__ == "__main__":
    basis, faces = certificate()
    print("basis", basis, "area", sum(map(strips.area, faces)))
    if len(sys.argv) > 1:
        assert len(sys.argv) == 2
        record = {"id": "right-pentagon-mixed-crossed-annulus",
                  "name": "Right pentagons in a crossed annulus",
                  "group": "Pentagons",
                  "doc": "research/lemmas/three-angle-right-crossed-annulus.md",
                  "basis": [list(map(float, v)) for v in basis],
                  "faces": [[list(map(float, v)) for v in face] for face in faces],
                  "kinds": [0, 1, 0, 1],
                  "details": "Two word-01022 species alternate within each glide strip. The crossed flank matches and the equal plain sides give a four-tile repeat."}
        Path(sys.argv[1]).write_text(json.dumps([record], indent=2) + "\n")
