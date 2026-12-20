"""Reconstruct the collapsed-direction fixture without importing its checker."""

from collections import Counter
from itertools import combinations_with_replacement

from sage.all import AA, QQbar, CyclotomicField, matrix, vector


FIELD = CyclotomicField(36)
ROOT = FIELD.gen()
IMAGINARY = ROOT**9
EMBED = FIELD.hom([QQbar.zeta(36)])

A = ((0, 80, 120, 200, 280), (0, 1, 1, 0, 2))
B = ((0, 40, 100, 160, 180, 240, 300), (3, 0, 4, 1, 2, 5, 6))


def imaginary_part(value):
    return (value - value.conjugate()) / (2 * IMAGINARY)


def closure_rows(unit_words):
    rows = []
    for units, (_, labels) in zip(unit_words, (A, B)):
        coefficient = [sum((u for u, label in zip(units, labels) if label == j), FIELD.zero())
                       for j in range(7)]
        rows.append([(c + c.conjugate()) / 2 for c in coefficient])
        rows.append([imaginary_part(c) for c in coefficient])
    return matrix(FIELD, rows)


def vertices(units, labels, parameters):
    point = FIELD.zero()
    result = []
    for unit, label in zip(units, labels):
        result.append(point)
        point += unit * parameters[label]
    assert point == 0
    return result


def shoelace(units, labels, parameters):
    points = vertices(units, labels, parameters)
    return sum(imaginary_part(p.conjugate() * q)
               for p, q in zip(points, points[1:] + points[:1])) / 2


def corner_words():
    corners = []
    for species, (headings, labels) in enumerate((A, B)):
        for j, current in enumerate(headings):
            angle = 180 - (current - headings[j - 1]) % 360
            corners.append((species, j, angle, labels[j - 1], labels[j]))
    return corners


def main():
    physical_units = [[ROOT**(heading // 10) for heading in headings]
                      for headings, _ in (A, B)]
    physical = closure_rows(physical_units)
    assert physical.rank() == 3
    fixed = {0: FIELD(1), 1: FIELD(11)/10, 4: FIELD(23)/20, 5: FIELD(6)/5}
    conditions = matrix(FIELD, [[int(j == k) for j in range(7)] for k in fixed])
    equations = physical.stack(conditions)
    lengths = equations.solve_right(vector(FIELD, [0]*4 + list(fixed.values())))
    assert equations.rank() == 7
    assert len(set(lengths)) == 7 and all(AA(EMBED(x)) > 0 for x in lengths)
    for units, (_, labels) in zip(physical_units, (A, B)):
        points = vertices(units, labels, lengths)
        for j, p in enumerate(points):
            edge = points[(j + 1) % len(points)] - p
            assert all(AA(EMBED(imaginary_part(edge.conjugate() * (q - p)))) > 0
                       for k, q in enumerate(points) if k not in (j, (j+1) % len(points)))
    assert A[1] == tuple(A[1][(3-j) % 5] for j in range(5))
    corners = corner_words()
    assert all(corners[j][2] == corners[(4-j) % 5][2] for j in range(5))
    assert all(90 < angle < 180 for _, _, angle, _, _ in corners)

    def total_area(x):
        return sum(shoelace(units, labels, x)
                   for units, (_, labels) in zip(physical_units, (A, B)))

    basis = physical.right_kernel().basis()
    rank = matrix(FIELD, [[total_area(x+y) - total_area(x-y) for y in basis]
                          for x in basis]).rank()
    assert rank == 4

    assert all(u**18 == 1 for units in physical_units for u in units)
    assert physical_units[1][2].multiplicative_order() == 18
    sign_units = [[u**9 for u in units] for units in physical_units]
    assert all(u in (-1, 1) for units in sign_units for u in units)
    basis = closure_rows(sign_units).right_kernel().basis()
    assert len(basis) == 5
    for units, (_, labels), expected in zip(sign_units, (A, B), (0, 4)):
        area = matrix(FIELD, [[shoelace(units, labels, x + IMAGINARY*y) for y in basis]
                              for x in basis])
        assert area.rank() == expected

    # A corner is an undirected edge between its two side labels. A cyclic
    # placement gives a closed walk of length three. Classify independently
    # by corner multisets, with the hand chosen by the direction of traversal.
    angles = set()
    allowed = []
    for triple in combinations_with_replacement(corners, 3):
        if sum(c[2] for c in triple) != 360:
            continue
        angles.add(tuple(sorted(c[2] for c in triple)))
        degrees = Counter(label for c in triple for label in c[-2:])
        if any(degree % 2 for degree in degrees.values()):
            continue
        # The only disconnected even-degree case on three edges needs a loop.
        if any(not any(c[-2] != c[-1] and label in c[-2:] for c in triple)
               for label in degrees) and len(degrees) > 1:
            continue
        allowed.append({c[:2] for c in triple})
    assert angles == {(100, 100, 160), (100, 120, 140), (120, 120, 120)}
    assert len(allowed) == 4
    assert set.union(*allowed) == {(0, 0), (0, 1), (0, 3), (0, 4), (1, 4)}
    print("PASS: strict convexity, mirror word, heading order 18, physical rank four")
    print("PASS: collapsed ranks (0, 4), four unordered colored stars")


if __name__ == "__main__":
    main()
