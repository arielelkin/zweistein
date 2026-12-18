"""Reconstruct six four-face lattice motifs using exact directions in Q(zeta_24)."""
from itertools import combinations
from pathlib import Path
import json
import sys

from sage.all import AA, ZZ, QQbar, CyclotomicField, matrix, vector

DIR = Path(__file__).resolve().parents[1] / 'certificates'
B_ANGLES = {
    '0113453': (135, 135, 150, 120, 120, 120, 120),
    '0132415': (135, 135, 135, 120, 135, 120, 120),
    '0134532': (150, 135, 135, 120, 120, 120, 120),
    '0203453': (120, 150, 150, 120, 105, 120, 135),
    '0231405': (120, 150, 135, 120, 135, 120, 120),
    '0304115': (120, 135, 105, 120, 135, 150, 135),
}
F = CyclotomicField(24)
u = F.gen()
i = u**6
emb = F.hom([QQbar.zeta(24)])


def re(z):
    return (z + z.conjugate()) / 2


def im(z):
    return (z - z.conjugate()) / (2*i)


def real(z):
    return AA(emb(z))


def headings(ang):
    assert all(90 < x < 180 and x % 15 == 0 for x in ang)
    assert sum(180-x for x in ang) == 360
    return [u**(sum(180-x for x in ang[1:j+1])//15) for j in range(len(ang))]


def basis(a,b,w):
    rows = []
    for angles,slots in ((a,(0,1,2,1,0)),(b,w)):
        row = [F.zero()]*6
        for z,l in zip(headings(angles),slots,strict=True):
            row[l] += z
        rows.extend(([re(z) for z in row], [im(z) for z in row]))
    return matrix(F,rows).right_kernel_matrix()


def native(angles, slots, lens):
    z = F.zero()
    points = []
    for h, label in zip(headings(angles), slots, strict=True):
        points.append(z)
        z += h*lens[label]
    assert z == 0
    return points


def shifts(faces, partners):
    for t, poly in enumerate(faces):
        for j, p in enumerate(poly):
            q = poly[(j+1) % len(poly)]
            h, k = partners[t][j]
            other = faces[h]
            assert partners[h][k] == (t,j)
            offset = p - other[(k+1) % len(other)]
            assert q == other[k] + offset
            if offset:
                yield offset


def cross(z,w):
    return im(z.conjugate()*w)


def area(poly):
    return sum(cross(poly[j-1],z) for j,z in enumerate(poly))/2


def place(polys, partners):
    faces = [polys[0], None, None, None]
    queue = [0]
    while queue:
        t = queue.pop(0)
        poly = faces[t]
        for j,p in enumerate(poly):
            h, k = partners[t][j]
            if faces[h] is None:
                other = polys[h//2]
                z = other[k]
                q = poly[(j+1) % len(poly)]
                rotation = (p-q)/(other[(k+1) % len(other)] - z)
                assert rotation*rotation.conjugate() == 1
                faces[h] = [q + rotation*(w-z) for w in other]
                queue.append(h)
    assert all(faces)
    offsets = list(dict.fromkeys(shifts(faces, partners)))
    volume = sum(area(face) for face in faces)
    assert real(volume) > 0
    for a,b in combinations(offsets,2):
        if cross(a,b) == volume:
            coords = [(cross(c,b)/volume, cross(a,c)/volume) for c in offsets]
            assert all(x in ZZ and y in ZZ for x,y in coords)
            return faces, [a,b]
    raise ValueError('No area-matched period basis')


def determinant_screen(angles, words, w):
    # Four times the signed-area matrices, in the coordinates (0,1,3).
    matrices = []
    for ang, slots in zip(angles, words, strict=True):
        h, c = matrix(F,3), matrix(F,3)
        headings_t = headings(ang)
        for j,k in combinations(range(len(slots)),2):
            z = headings_t[j].conjugate()*headings_t[k]
            m = w.column(slots[j]).outer_product(w.column(slots[k]))
            h += im(z)*(m+m.transpose())
            c -= re(z)*(m-m.transpose())
        matrices.append((h,c))
    (ha,ca),(hb,cb) = matrices
    assert not ca
    h = ha+hb
    assert (h+i*cb).det() == 0
    return bool(h.det())


def xy(z):
    return [float(real(f(z))) for f in (re,im)]


def motif(entry):
    b = entry['b']
    angles = [(120,105,105,105,105), B_ANGLES[b]]
    words = [tuple(map(int,entry[t])) for t in ('a','b')]
    w = basis(*angles,words[1])
    assert w.pivots() == (0,1,3)
    numerators = [10, 9 if b == '0304115' else 11, 13]
    lens = vector(F,numerators)*w/10
    assert len(set(lens)) == 6 and all(real(x)>0 for x in lens)
    variables = angles[0][:3]+angles[1]
    assert all(sum(variables[int(j)] for j in star)==360 for star in entry['stars'])
    polys = [native(a,slots,lens) for a,slots in zip(angles,words,strict=True)]
    partners = [[tuple(map(int,e)) for e in row.split()] for row in entry['partners']]
    faces, periods = place(polys,partners)
    return {'b': b, 'angles': list(map(list,angles)), 'tenths_013': numerators,
            'nonsingular_area': determinant_screen(angles, words, w),
            'kinds': [0,0,1,1], 'basis': list(map(xy,periods)),
            'faces': [list(map(xy,f)) for f in faces]}


if __name__ == '__main__':
    docs = json.loads((DIR/'odd-area-coronas.json').read_text())
    data = [motif(e) for e in docs['entries'] if 'partners' in e]
    target = DIR/'odd-area-motifs.json'
    if sys.argv[1:] == ['--write']:
        target.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(target.read_text())
    for item in data:
        print(item['b'], 'nonsingular H', item['nonsingular_area'], item['basis'])
