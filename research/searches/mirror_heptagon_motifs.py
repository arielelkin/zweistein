"""Exact lengths, drawable lattice cells, and the handed-count test on grids of angular values."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sys

from sage.all import QQ, ZZ, matrix, vector

from mirror_heptagon_sweep import ANGLES, CERT, equation, face_data

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'reviews'))
from verify_mirror_torus_geometry import (FIELD, UNIT_I, area, check_lattice, det, develop,
                                          from_lengths, imagpart, real, realpart, sides)


def angle_assignments(space, step):
    augmented = space.basis_matrix()
    dependent = augmented.pivots()
    free = sorted(set(range(9))-set(dependent))
    grid = [QQ(k)/2 for k in range(180+step, 360, step)]
    for params in product(grid, repeat=len(free)):
        assignments = dict(zip(free, params, strict=True))
        for pivot, row in zip(dependent, augmented, strict=True):
            value = row[-1] - sum(row[j]*assignments[j] for j in free)
            if value not in grid:
                break
            assignments[pivot] = value
        else:
            yield [tuple(assignments[j] for j in names) for names in ANGLES]


def closure_matrix(angles, words):
    labels = len(set(words[0]+words[1]))
    rows = []
    for ang, word in zip(angles, words, strict=True):
        directions = list(sides(ang))
        sums = [sum(direction for direction, symbol in zip(directions, word, strict=True)
                    if symbol == str(j)) for j in range(labels)]
        rows.extend([[part(z) for z in sums] for part in (realpart, imagpart)])
    return matrix(FIELD, rows)


def positive_lengths(closure):
    labels = closure.ncols()
    normalized = closure.stack(matrix(FIELD, [[1]*labels]))
    rhs = vector(FIELD, [0]*closure.nrows()+[1])
    rank = normalized.rank()
    vertices = []
    for support in combinations(range(labels), rank):
        basis = normalized.matrix_from_columns(support)
        if basis.rank() != rank:
            continue
        try:
            weights = list(basis.solve_right(rhs))
        except ValueError:
            continue
        if min(map(real, weights)) < 0:
            continue
        vertex = [FIELD.zero()]*labels
        for j, value in zip(support, weights, strict=True):
            vertex[j] = value
        vertices.append(vector(FIELD, vertex))
    if not vertices:
        return None
    mean = sum(vertices)/len(vertices)
    if min(map(real, mean)) <= 0:
        return None
    kernel = closure.right_kernel_matrix()
    if len(set(tuple(kernel.column(j)) for j in range(labels))) != labels:
        return None
    # For each label inequality the perturbation along (1,t,t²,...) is a
    # nonzero polynomial. Find a direction outside the finitely many roots.
    if len(set(mean)) != labels:
        parameter = 0
        while True:
            direction = vector(FIELD, [parameter**j for j in range(kernel.nrows())])*kernel
            if len(set(direction)) == labels:
                break
            parameter += 1
        multiplier = QQ(1)/2
        while True:
            selected = mean + multiplier*direction
            if min(map(real, selected)) > 0 and len(set(selected)) == labels:
                mean = selected
                break
            multiplier /= 2
    return mean


def handed_test(angles, words, closure):
    kernel = closure.right_kernel_matrix()
    if kernel.nrows() < 3:
        return 'dimension-below-three'
    values = set()
    for restriction in combinations(range(kernel.nrows()), 3):
        w = kernel.matrix_from_rows(restriction)
        h = matrix(FIELD, 3)
        odds = [matrix(FIELD, 3), matrix(FIELD, 3)]
        for family, (ang, word) in enumerate(zip(angles, words, strict=True)):
            directions = list(sides(ang))
            for j, k in combinations(range(len(word)), 2):
                dot = directions[j].conjugate()*directions[k]
                m = w.column(int(word[j])).outer_product(w.column(int(word[k])))
                h += imagpart(dot)*(m+m.transpose())
                odds[family] -= realpart(dot)*(m-m.transpose())
        assert odds[1] == 0
        denominator = h.det()-(h+UNIT_I*odds[0]).det()
        if h.det() != 0:
            if denominator == 0:
                return 'no-real-lift'
            values.add(h.det()/denominator)
    if not values:
        return 'singular-on-tested-restrictions'
    if len(values) != 1:
        return 'no-common-lift'
    value = next(iter(values))
    if not 0 < real(value) <= 1:
        return 'no-real-lift'
    if value not in QQ:
        return 'irrational'
    return 'square' if QQ(value).is_square() else 'rational-nonsquare'


def xy(z):
    return [float(real(f(z))) for f in (realpart, imagpart)]


def realize(entry, angles, lengths):
    n = len(entry['hands'])
    kinds = [0]*n+[1]*n
    words = [tuple(map(int, w)) for w in entry['words']]
    slots, _ = face_data(words, entry['hands'])
    applied_angles = [angles[kind] if hand == 1 else angles[kind][:1]+angles[kind][:0:-1]
                      for kind, hand in zip(kinds, entry['hands'] + [1]*n, strict=True)]
    polys = from_lengths(applied_angles, slots, lengths)
    faces, offsets = develop(polys, list(range(len(polys))), entry['partners'])
    volume = area(faces)
    candidates = sorted(offsets, key=lambda x: (real(realpart(x)), real(imagpart(x))))
    a, b = next((a, b) for a, b in product(candidates, repeat=2) if det(a, b) == volume)
    return faces, (a, b), kinds


def drawing(entry, angles, lengths):
    faces, axes, kinds = realize(entry, angles, lengths)
    tests = check_lattice(faces, axes)
    n = len(entry['hands'])
    return {'words': entry['words'], 'stars': entry['stars'], 'angles': [list(map(float, ang)) for ang in angles],
            'kinds': kinds, 'hands': entry['hands'] + [1]*n,
            'length_zeta48_coefficients': [[str(c) for c in z.list()] for z in lengths],
            'basis': list(map(xy, axes)), 'faces': [list(map(xy, f)) for f in faces],
            'exact_translated_pair_checks': tests}


def check_duplicate(certificate, first, second):
    """Prove equality of the two infinite arrangements with a common anchor face."""
    assert first['angles'] == second['angles']
    assert first['length_zeta48_coefficients'] == second['length_zeta48_coefficients']
    realized = []
    for saved in (first, second):
        entry = next(r for r in certificate['entries'] if r['words'] == saved['words']
                     and r['stars'] == saved['stars'])
        angles = [tuple(QQ(x) for x in ang) for ang in saved['angles']]
        lengths = [FIELD([QQ(c) for c in coefficients])
                   for coefficients in saved['length_zeta48_coefficients']]
        realized.append(realize(entry, angles, lengths))
    (faces_a, axes_a, kinds_a), (faces_b, axes_b, kinds_b) = realized
    assert faces_a[0] == faces_b[0]
    assert area(faces_a) == area(faces_b)

    def in_lattice(z):
        a, b = axes_b
        volume = det(a, b)
        return det(z, b)/volume in ZZ and det(a, z)/volume in ZZ

    assert all(map(in_lattice, axes_a))
    for poly, kind in zip(faces_a, kinds_a, strict=True):
        assert any(in_lattice(poly[0]-other[j]) and
                   all(p-q == poly[0]-other[j] for p, q in zip(poly, other[j:]+other[:j], strict=True))
                   for other, flavor in zip(faces_b, kinds_b, strict=True) if flavor == kind
                   for j in range(len(other)))


def run(certificate, step):
    counts = Counter()
    rows = []
    for entry in certificate['entries']:
        space = equation(frozenset(tuple(map(int, s)) for s in entry['stars']))
        first = None
        for angles in angle_assignments(space, step):
            counts['angle_assignments'] += 1
            closure = closure_matrix(angles, entry['words'])
            lengths = positive_lengths(closure)
            if lengths is None:
                continue
            counts['metrizable_assignments'] += 1
            status = handed_test(angles, entry['words'], closure)
            counts[status] += 1
            if first is None and 'partners' in entry:
                first = drawing(entry, angles, lengths)
        if first is not None:
            rows.append(first)
    if certificate['minimum_lengths'] == 5:
        check_duplicate(certificate, *(r for r in rows if r['words'] == ['00121', '3402043']))
    return {'minimum_lengths': certificate['minimum_lengths'], 'counts': dict(sorted(counts.items())),
            'drawings': rows}


if __name__ == '__main__':
    sweep_file = CERT.with_name('mirror-heptagon-five-length-sweep.json') if '--five' in sys.argv else CERT
    step = 30 if '--five' in sys.argv else 15
    data = run(json.loads(sweep_file.read_text()), step)
    target = sweep_file.with_name(sweep_file.name.replace('sweep', 'motifs'))
    if '--write' in sys.argv:
        target.write_text(json.dumps(data, indent=2)+'\n')
    assert data == json.loads(target.read_text())
    print(data['counts'])
    for row in data['drawings']:
        print(row['words'], row['stars'], row['angles'], row['exact_translated_pair_checks'])
