"""Nine-face minimum for a five-length pentagon and octagon.

Geometric checks adapted from verify_mirror_torus_geometry for 5° units.
"""
from base64 import b64decode
import sys
from obtuse_octagon import corner_sets, equation, face_data, rings, verify_torus
from obtuse_octagon_five import TARGET as CATALOG, stars_of
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from sage.all import AA, QQ, QQbar, CyclotomicField, matrix

CERT = Path(__file__).resolve().parents[1] / 'certificates'
FIELD = CyclotomicField(72)
ROOT = FIELD.gen()
UNIT_I = ROOT**18
EMBEDDING = FIELD.hom([QQbar.zeta(72)])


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
        assert 90 < angle < 180 and angle % 5 == 0
        yield ROOT**(int(total_turn//5))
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



TARGET = CERT/'obtuse-octagon-nine.json'


def xy(z):
    return [float(real(f(z))) for f in (realpart,imagpart)]


def draw():
    words=['00012','01133044']
    angles=[[130,120,100,95,95],[100,145,170,100,120,165,160,120]]
    values=sum(angles,[])
    for w in angles:
        assert sum(w)==180*(len(w)-2)
    q,=[r for r in rings(words,1)
        if all(sum(values[j] for j in star)==360 for star in corner_sets(words,1,r))]
    assert q[3:5]==((1,4,-1),(1,3,-1))
    records=json.loads(CATALOG.read_text())['solutions']
    code,=[s for a,b,ls in records for s in ls if words==[a,b] and s.index('.')==9]
    signs,data=code.split('.')
    hands=[1 if x=='+' else -1 for x in signs]
    slots,corners=face_data(words,hands)
    indices=[[i,j] for i,w in enumerate(slots) for j in range(len(w))]
    neighbors=dict(zip(map(tuple,indices),[indices[k] for k in b64decode(data)],strict=True))
    partners=[[neighbors[i,j] for j in range(len(w))] for i,w in enumerate(slots)]
    stars=stars_of(hands,partners)
    verify_torus(words,equation(stars),hands,partners)
    assert all(sum(values[i] for i in star)==360 for star in stars)
    closure=[]
    for ang,w in zip(angles,words,strict=True):
        sums=[sum((u for u,k in zip(sides(ang),w,strict=True) if k==str(i)),FIELD.zero())
              for i in range(5)]
        closure.extend([[f(z) for z in sums] for f in (realpart,imagpart)])
    kernel=matrix(FIELD,closure).right_kernel_matrix()
    assert kernel.nrows()==1
    lengths=kernel.row(0)/kernel[0,0]
    polys=from_lengths([[values[k] for k in c] for c in corners],slots,lengths)
    faces,offsets=develop(polys,list(range(9)),partners)
    volume=area(faces)
    candidates=sorted(offsets,key=lambda z:(real(realpart(z)),real(imagpart(z))))
    axes=next((x,y) for x,y in product(candidates,repeat=2) if det(x,y)==volume)
    return dict(words=words, angles=angles, hands=hands, partners=partners,
                stars=[''.join(format(i,'x') for i in s) for s in sorted(stars)],
                kinds=[0]*6+[1]*3, basis=list(map(xy,axes)), faces=[list(map(xy,f)) for f in faces],
                length_zeta72_coefficients=[[str(c) for c in z.list()] for z in lengths],
                exact_translated_pair_checks=check_lattice(faces,axes))


if __name__ == '__main__':
    data={'drawings':[draw()]}
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
    print('Nine faces',data['drawings'][0]['exact_translated_pair_checks'],'translated pairs')
