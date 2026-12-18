"""Conservative exact dimensions for the polygon area obstruction.

Use on two normalized integer polygons only after both singleton tilings
are excluded. Words and half-turn relations must be exact and complete.
The deformation variables here multiply the original lengths.
"""
from sage.all import QQ, matrix

PROOF = "research/lemmas/area-signature-obstruction.md"


def cyclic_radicals(words, at_split, radicals):
    """Mark radical classes occurring in some directed half-turn cycle."""
    vertices = [(r, left, right) for word, row in zip(words, radicals, strict=True)
                for (_, r), a, b in zip(row, word, word[1:] + word[:1], strict=True)
                for left, right in ((a, b), (b, a))]
    neighbors = [[j for j, (_, start, _) in enumerate(vertices) if (end, start) in at_split]
                 for _, _, end in vertices]
    result = set()
    for i, (r, _, _) in enumerate(vertices):
        stack = list(neighbors[i])
        seen = set()
        while stack:
            j = stack.pop()
            if j == i:
                result.add(r)
                break
            if j not in seen:
                seen.add(j)
                stack.extend(neighbors[j])
    return result


def signature_gate(polygons, words, at_split, radicals):
    """Return a sufficient obstruction, conditional on both species required."""
    assert len(polygons) == len(words) == len(radicals) == 2
    if not at_split:
        mode = "whole sides"
        labels = [[k*k*r for k,r in row] for row in radicals]
    else:
        mode = "additive changes with a common multiplier on cyclic radicals"
        tied = cyclic_radicals(words, at_split, radicals)
        labels = [[0 if r in tied else r for k,r in row] for row in radicals]
    slots = sorted({slot for row in labels for slot in row})
    constraints = matrix(QQ, 4, len(slots))
    for j,(poly,row) in enumerate(zip(polygons, labels, strict=True)):
        for a,b,key in zip(poly,poly[1:]+poly[:1],row,strict=True):
            for t in (0,1):
                constraints[2*j+t,slots.index(key)] += b[t]-a[t]
    dimension = len(slots)-int(constraints.rank())
    return {"source": PROOF, "mode": mode, "length_classes": len(slots),
            "dimension": dimension, "excluded": dimension > 4}
