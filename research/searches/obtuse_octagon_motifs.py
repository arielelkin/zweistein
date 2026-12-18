"""Three exact examples from the pentagon–octagon reduction."""
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ
from obtuse_octagon import TARGET as CATALOG, rings, prune, face_data, verify_torus, equation
from mirror_heptagon_motifs import closure_matrix, positive_lengths, xy
from verify_mirror_torus_geometry import area, check_lattice, det, develop, from_lengths, imagpart, real, realpart

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'obtuse-octagon-motifs.json'
# Units are 7.5 degrees.

EXAMPLES = [
    ('01234', '02450245', (13,14,16,13,16), (19,18,19,16,19,18,19,16), 3),
    ('00123', '01456422', (16,16,14,13,13), (21,18,16,16,16,16,19,22), 6),
    ('00123', '00411335', (14,13,16,16,13), (18,22,16,16,16,18,22,16), 12)
]


def draw(a, b, angles_a, angles_b, size):
    words = tuple(tuple(map(int,w)) for w in (a,b))
    row, = [r for r in json.loads(CATALOG.read_text())['records']
            if r['words']==[a,b] and len(r['hands'])==size]
    stars = frozenset(tuple(int(k,16) for k in s) for s in row['stars'])
    hands = row['hands']
    verify_torus(words,equation(stars),hands,row['partners'])
    if size in (6,12):
        p,q=prune(words,[list(rings(words,h)) for h in range(2)])[1]
        assert len(q)==1
        if size==6:
            assert q[0][3]==(1,3,-1)
        else:
            assert q[0][2]==(1,2,-1)
            assert len(p)==2 and p[0][1]==(1,1,1) and p[0][4]==(1,5,-1)
            assert q[0][1]==(0,1,1) and q[0][5]==(0,4,-1)
            assert p[1][1]!=(1,1,1) and p[1][4]!=(1,5,-1)
    angles = [tuple(QQ(k)*15/2 for k in row) for row in (angles_a,angles_b)]
    all_angles = angles[0]+angles[1]
    assert all(sum(all_angles[j] for j in star)==360 for star in stars)
    lengths = positive_lengths(closure_matrix(angles,[a,b]))
    slots,corners = face_data(words,hands)
    polys = from_lengths([[all_angles[j] for j in c] for c in corners],slots,lengths)
    faces,offsets = develop(polys,list(range(size)),row['partners'])
    volume = area(faces)
    candidates = sorted(offsets,key=lambda z:(real(realpart(z)),real(imagpart(z))))
    axes = next((x,y) for x,y in product(candidates,repeat=2) if det(x,y)==volume)
    row.update(kinds=[0]*(2*size//3)+[1]*(size//3), angles=[list(map(float,x)) for x in angles],
               basis=list(map(xy,axes)), faces=[list(map(xy,f)) for f in faces],
               length_zeta48_coefficients=[[str(c) for c in z.list()] for z in lengths],
               exact_translated_pair_checks=check_lattice(faces,axes))
    print(row['words'],size,row['exact_translated_pair_checks'])
    return row


if __name__ == '__main__':
    data = {'drawings':[draw(*example) for example in EXAMPLES]}
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
