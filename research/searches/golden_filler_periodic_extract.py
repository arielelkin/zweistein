"""Extract and verify a periodic lattice from a golden filler side patch."""

from collections import defaultdict
from itertools import combinations, product
import json
from pathlib import Path

from golden_filler_corona import K, disjoint, edges, exact_values
from golden_filler_corona_extension import check


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def sub(u, v):
    return u[0]-v[0], u[1]-v[1]


def move(poly, shift):
    return tuple(sub(point, shift) for point in poly)


def extract(patch):
    translations = set()
    groups = defaultdict(list)
    for species, polygon in patch:
        groups[species, move(polygon, polygon[0])].append(polygon[0])
    for group in groups.values():
        translations.update(sub(b, a) for a, b in combinations(sorted(group), 2))
    tile_area2 = {species: sum(det(a, b) for a, b in edges(poly))
                  for species, poly in patch}
    areas = {p*tile_area2[0] + q*tile_area2[1]
             for p, q in product(range(13), range(13)) if p and q}
    lattices = sorted((abs(det(u,v)),u,v) for u,v in combinations(sorted(translations),2)
                      if 2*abs(det(u,v)) in areas)
    for area, u, v in lattices:
        if det(u,v) < 0:
            u, v = v, u
        representatives = set()
        for species, poly in patch:
            a = (det(poly[0],v)/area).floor()
            b = (det(u,poly[0])/area).floor()
            representatives.add((species, move(poly, (a*u[0]+b*v[0], a*u[1]+b*v[1]))))
        if sum(tile_area2[s] for s, _ in representatives) != 2*area:
            continue
        coords = [(det(x,v)/area, det(u,x)/area) for _, p in representatives for x in p]
        m,n = [(max(c)-min(c)).floor() for c in zip(*coords)]
        if all(disjoint(a, move(b,(i*u[0]+k*v[0], i*u[1]+k*v[1])))
               for (_,a),(_,b),i,k in product(representatives,representatives,
                                              range(-m,m+1),range(-n,n+1))
               if i or k or a != b):
            return u, v, sorted(representatives)
    return None


def replay():
    record = json.loads(Path("research/certificates/golden-filler-deformed.json").read_text())[1]
    p = tuple(exact_values(record)[7:])
    r = K.gen()
    q = (1+(r-1)/1000, K(1), 1+(r-2)/1000, (3*r-5)/2000,
         1+(r-2)/1000, 1+(r-2)/1000, 1+(r-1)/2000)

    def witness(patch):
        result = extract(patch)
        if result is None:
            return False
        u,v,faces = result
        print(json.dumps(dict(basis=[[str(x) for x in a] for a in (u,v)],
                              kinds=[s for s,_ in faces],
                              faces=[[[str(x) for x in a] for a in f] for _,f in faces])),
              flush=True)
        return True

    assert check(3, p, q, witness)[-1]


if __name__ == "__main__":
    replay()
