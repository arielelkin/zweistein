"""Three exact examples from the unrestricted obtuse angle reduction."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ
from unrestricted_obtuse import mixed, rings, spaces, witness, face_data
from mirror_heptagon_motifs import closure_matrix, positive_lengths, xy
from verify_mirror_torus_geometry import area, check_lattice, det, develop, from_lengths, imagpart, real, realpart

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'unrestricted-obtuse-motifs.json'
# Units are 7.5 degrees.
EXAMPLES = [
    ('01234', '0253647', (14,16,14,14,14), (20,18,14,20,14,20,14), 4),
    ('00123', '1344255', (17,16,13,13,13), (22,18,13,16,22,13,16), 6),
    ('01234', '0254635', (14,16,14,14,14), (20,18,14,14,14,20,20), 8)
]


def draw(a, b, angles_a, angles_b, size):
    words = tuple(tuple(map(int,w)) for w in (a,b))
    rr = [list(rings(words,h)) for h in range(2)]
    assert list(map(len,rr)) == [1,1]
    if size in (4,8):
        assert rr[0][0][1] == (0,1,-1)
    if size == 6:
        assert rr[0][0][:2] == ((0,1,-1),(0,0,-1))
    if size == 8:
        assert rr[0][0][0] == (1,0,1) and rr[0][0][3] == (1,5,-1)
    ma, mb = ([r for r in cr if mixed(h,r)] for h,cr in enumerate(rr))
    (space, stars), = spaces(words,ma,mb,Counter())
    row = witness(words,space,stars,rr)
    hands = row['hands']
    assert len(hands) == size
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
    row.update(kinds=[0]*(size//2)+[1]*(size//2), angles=[list(map(float,x)) for x in angles],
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
