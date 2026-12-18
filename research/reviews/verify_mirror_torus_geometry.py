"""Independent exact translated-intersection audit of the mirror torus drawings."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from sage.all import AA, QQ, QQbar, CyclotomicField, matrix

CERT = Path(__file__).resolve().parents[1] / 'certificates'
FIELD = CyclotomicField(48)
ROOT = FIELD.gen()
UNIT_I = ROOT**12
EMBEDDING = FIELD.hom([QQbar.zeta(48)])


def realpart(z):
    return (z + z.conjugate()) / 2


def imagpart(z):
    return (z - z.conjugate()) / (2*UNIT_I)


@lru_cache(maxsize=16384)
def real(z):
    return AA(EMBEDDING(z))


def det(a, b):
    return imagpart(a.conjugate()*b)


def sides(angles):
    total_turn = 0
    for angle in angles[1:] + angles[:1]:
        assert 90 < angle < 180 and (2*angle) % 15 == 0
        yield ROOT**(int(2*total_turn//15))
        total_turn += 180 - angle
    assert total_turn == 360


def from_lengths(angles, words, lengths):
    polys = []
    assert all(real(length) > 0 for length in lengths)
    assert len(set(lengths)) == len(lengths)
    for native_angles, word in zip(angles, words, strict=True):
        poly, z = [], FIELD.zero()
        for direction, label in zip(sides(native_angles), word, strict=True):
            poly.append(z)
            z += direction*lengths[int(label)]
        assert z == 0 and len(set(poly)) == len(poly)
        for j, p in enumerate(poly):
            end = poly[(j+1) % len(poly)]
            # Every other point lies strictly to the left of each directed side.
            assert all(real(det(end-p, v-p)) > 0 for v in poly if v not in (p, end))
        polys.append(poly)
    return polys


def develop(polys, kinds, partners):
    faces = {0: polys[kinds[0]]}
    for _ in kinds:
        for t, poly in list(faces.items()):
            for j, (u, k) in enumerate(partners[t]):
                if u in faces:
                    continue
                proto = polys[kinds[u]]
                origin = proto[(k+1) % len(proto)]
                heading = proto[k] - origin
                p, q = poly[j], poly[(j+1) % len(poly)]
                rot = (q-p) / heading
                assert rot*rot.conjugate() == 1
                faces[u] = [p + (v-origin)*rot for v in proto]
    assert len(faces) == len(kinds)
    offsets = {FIELD.zero()}
    for t, poly in faces.items():
        for j, (u, k) in enumerate(partners[t]):
            assert tuple(partners[u][k]) == (t, j)
            a, b = poly[j], poly[(j+1) % len(poly)]
            mate = faces[u]
            offset = a - mate[(k+1) % len(mate)]
            assert b - mate[k] == offset
            offsets.add(offset)
    return [faces[t] for t in range(len(kinds))], offsets


def area(polys):
    return sum(det(poly[j-1], p) for poly in polys for j, p in enumerate(poly))/2


def separated(a, b):
    for poly, other in ((a, b), (b, a)):
        for j, p in enumerate(poly):
            side = poly[(j+1) % len(poly)] - p
            if max(real(det(side, t-p)) for t in other) <= 0:
                return True
    return False


def check_lattice(faces, axes):
    a, b = axes
    cell_area = det(a, b)
    assert cell_area == area(faces) and real(cell_area) > 0
    charts = [[(real(det(p, b)/cell_area), real(det(a, p)/cell_area)) for p in poly]
              for poly in faces]
    boxes = [[(min(p[j] for p in chart), max(p[j] for p in chart)) for j in (0, 1)]
             for chart in charts]
    tests = 0
    for t, u in product(range(len(faces)), repeat=2):
        ranges = [range(int((lo_a-hi_b).ceil()), int((hi_a-lo_b).floor())+1)
                  for (lo_a, hi_a), (lo_b, hi_b) in zip(boxes[t], boxes[u], strict=True)]
        for m, n in product(*ranges):
            if t == u and m == n == 0:
                continue
            displacement = m*a + n*b
            shifted = [p + displacement for p in faces[u]]
            assert separated(faces[t], shifted), (t, u, m, n)
            tests += 1
    return tests


def matches(z, coordinates):
    error = QQ(1)/10**12
    return all(abs(real(part(z)) - QQ(Fraction(str(value)))) < error
               for part, value in zip((realpart, imagpart), coordinates, strict=True))


def assert_drawing(faces, offsets, saved):
    axes = []
    for record in saved['basis']:
        matches_offset = [z for z in offsets if matches(z, record)]
        assert len(matches_offset) == 1
        axes.append(matches_offset[0])
    for poly, coordinates in zip(faces, saved['faces'], strict=True):
        assert all(matches(p, q) for p, q in zip(poly, coordinates, strict=True))
    return check_lattice(faces, axes)


def check_mirror_pentagon():
    source = json.loads((CERT/'odd-area-coronas.json').read_text())
    seam_data = {e['b']: e for e in source['entries'] if 'partners' in e}
    drawings = json.loads((CERT/'odd-area-motifs.json').read_text())
    assert set(seam_data) == {e['b'] for e in drawings}
    for drawing in drawings:
        seams = seam_data[drawing['b']]
        words = [seams['a'], seams['b']]
        angles = drawing['angles']
        rows = []
        for face_angles, word in zip(angles, words, strict=True):
            directions = list(sides(face_angles))
            sums = [sum(directions[j] for j, symbol in enumerate(word) if int(symbol) == label)
                    for label in range(6)]
            rows.extend([[part(z) for z in sums] for part in (realpart, imagpart)])
        for j in (0, 1, 3):
            rows.append([int(k == j) for k in range(6)])
        lengths = matrix(FIELD, rows).solve_right(
            matrix(FIELD, 7, 1, [0]*4 + [QQ(n)/10 for n in drawing['tenths_013']]))
        polys = from_lengths(angles, words, lengths.column(0))
        partners = [[tuple(map(int, seam)) for seam in row.split()] for row in seams['partners']]
        faces, offsets = develop(polys, drawing['kinds'], partners)
        tests = assert_drawing(faces, offsets, drawing)
        print(drawing['b'], 'translated pairs', tests)


if __name__ == '__main__':
    check_mirror_pentagon()
