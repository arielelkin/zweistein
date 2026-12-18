"""Exact four-length P5/Q7 example requiring at least twelve faces per lattice cell."""
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ
from unrestricted_obtuse import corner_sets, equation, face_data, find_torus, prune, rings, verify_torus
from mirror_heptagon_motifs import closure_matrix, positive_lengths, xy
from verify_mirror_torus_geometry import area, check_lattice, det, develop, from_lengths, imagpart, real, realpart

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'obtuse-four-motif.json'
WORDS = ('00112', '0222203')
UNITS = ((13,14,16,16,13), (17,19,16,16,16,19,17))


def run():
    words = tuple(tuple(map(int,w)) for w in WORDS)
    angles = [tuple(QQ(k)*15/2 for k in row) for row in UNITS]
    all_angles = angles[0]+angles[1]
    # The only legal complete pentagon crowns have a triple corner 3.
    def admissible(h,r):
        return all(sum(all_angles[j] for j in star)==360 for star in corner_sets(words,h,r))
    rr = [[r for r in rings(words,h) if admissible(h,r)] for h in range(2)]
    assert list(map(len,rr)) == [8,648]
    assert all(r[2:4] == ((0,3,-1),(0,2,-1)) for r in rr[0])
    assert (WORDS[0]+WORDS[1]).count('3')==1 and WORDS[1][-1]=='3'
    _,keep = prune(words, rr)
    stars = frozenset(star for h,cr in enumerate(keep) for r in cr for star in corner_sets(words,h,r))
    mat = equation(stars)
    hands = (1,1,1,-1,-1,-1)*2
    partners = find_torus(words,mat,hands,keep)
    verify_torus(words,mat,hands,partners)
    lengths = positive_lengths(closure_matrix(angles,WORDS))
    slots,corners = face_data(words,hands)
    polys = from_lengths([[all_angles[j] for j in c] for c in corners],slots,lengths)
    faces,offsets = develop(polys,list(range(len(hands))),partners)
    volume = area(faces)
    candidates = sorted(offsets,key=lambda z:(real(realpart(z)),real(imagpart(z))))
    axes = next((x,y) for x,y in product(candidates,repeat=2) if det(x,y)==volume)
    return dict(words=list(WORDS),angles=[list(map(float,x)) for x in angles],
                stars=[''.join(format(i,'x') for i in s) for s in sorted(stars)],
                hands=list(hands),partners=partners,kinds=[0]*6+[1]*6,
                basis=list(map(xy,axes)),faces=[list(map(xy,f)) for f in faces],
                length_zeta48_coefficients=[[str(c) for c in z.list()] for z in lengths],
                exact_translated_pair_checks=check_lattice(faces,axes))


if __name__ == '__main__':
    data = {'drawings':[run()]}
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
    print('12 faces,',data['drawings'][0]['exact_translated_pair_checks'],'translated pairs checked')
