"""Unrestricted ray-aligned completion at proper gaps of the saved oblique patch."""
from collections import Counter
from fractions import Fraction
from functools import cmp_to_key
from pathlib import Path
import argparse
import json
from math import isqrt
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "certificates"
M = runpy.run_path(str(HERE / "oblique-joint-frontier.py"))


class Q5:
    """The real embedding a + b sqrt(5), with exact comparisons."""

    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a, self.b = a, b

    def __add__(self, other):
        return Q5(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Q5(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return Q5(self.a * other.a + 5 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    def sign(self):
        a, b = self.a, self.b
        if not a or not b or (a > 0) == (b > 0):
            v = a or b
        else:
            v = a if a*a > 5*b*b else b
        return (v > 0) - (v < 0)

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def __hash__(self):
        return hash((self.a, self.b))


def poly(vertices):
    return tuple(tuple(p) for p in vertices)


def exact(vertices):
    return tuple(tuple(Q5(x) for x in p) for p in vertices)


def encode(pt):
    return [[str(x.a), str(x.b)] for x in pt]


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def sides(p):
    return zip(p, p[1:]+p[:1])


def bounds(p):
    x, y = zip(*p)
    return min(x), max(x), min(y), max(y)


def disjoint(p, q):
    P, ps, pb = p
    Q, qs, qb = q
    if pb[1] <= qb[0] or qb[1] <= pb[0] or pb[3] <= qb[2] or qb[3] <= pb[2]:
        return True
    return any(max(cross(d, sub(w, a)).sign() for w in R) <= 0
               for S, R in ((ps, Q), (qs, P)) for a, d in S)


def pack(p):
    return p, tuple((a, sub(b, a)) for a, b in sides(p)), bounds(p)


def sector_at(pt, packed):
    p, e, (x0, x1, y0, y1) = packed
    x, y = pt
    if x < x0 or x1 < x or y < y0 or y1 < y:
        return None
    if pt in p:
        i = p.index(pt)
        return e[i][1], sub(p[i-1], pt)
    for a, d in e:
        if cross(d, sub(pt, a)).sign() == 0 and 0 < dot(d, sub(pt, a)).sign():
            if dot(d, sub(add(a, d), pt)).sign() > 0:
                return d, sub(a, add(a, d))
    return None


def proper_gaps(sectors):
    """A positive cross product selects endpoints at relative angle in (0, pi)."""
    for _, end in sectors:
        if any(cross(end, start).sign() == 0 and dot(end, start).sign() > 0
               for start, _ in sectors):
            continue
        starts = [start for start, _ in sectors if cross(end, start).sign() > 0]
        if starts:
            yield end, min(starts, key=cmp_to_key(lambda a, b: -cross(a, b).sign()))


def corner_templates(unit):
    for species, P in enumerate(unit):
        for p in (P, tuple((x,-y) for x,y in reversed(P))):
            for i, a in enumerate(p):
                q = tuple(M['sub'](b, a) for b in p[i:]+p[:i])
                u = q[1]
                squared = M['norm'](u)
                root = isqrt(squared)
                if root*root == squared:
                    reciprocal = Q5(Fraction(1,root))
                else:
                    root = isqrt(squared//5)
                    assert 5*root*root == squared
                    reciprocal = Q5(0,Fraction(1,5*root))
                yield species, tuple((Q5(u[0]*x + u[1]*y)*reciprocal,
                                      Q5(u[0]*y - u[1]*x)*reciprocal) for x,y in q)


def unit_ray(ray):
    # The incoming ratio of squared side lengths is rational. Keep the
    # originating full edge on every sector ray, including at a side interior.
    squared = dot(ray, ray)
    assert squared.b == 0
    numerator, denominator = Fraction(squared.a).as_integer_ratio()
    root = isqrt(numerator*denominator)
    if root*root == numerator*denominator:
        reciprocal = Q5(Fraction(denominator, root))
    else:
        root = isqrt(numerator*denominator//5)
        assert 5*root*root == numerator*denominator
        reciprocal = Q5(0,Fraction(denominator, 5*root))
    return tuple(x*reciprocal for x in ray)


def solve(unit, initial, node_cap):
    templates = tuple(corner_templates(unit))
    counts = Counter()
    first_empty = None
    witnesses = []
    tiles = [pack(exact(p)) for p in initial]

    def metric_options(at, start, stop):
        u, v = unit_ray(start)
        results = []
        blockers = []
        for species, q in templates:
            last = (u*q[-1][0]-v*q[-1][1], v*q[-1][0]+u*q[-1][1])
            if cross(last, stop).sign() < 0:
                continue
            P = tuple(add(at, (u*x-v*y, v*x+u*y)) for x,y in q)
            item = pack(P)
            blocking = [j for j,old in enumerate(tiles) if not disjoint(item,old)]
            if blocking:
                blockers.append(dict(species=species, vertices=[encode(p) for p in P], tiles=blocking))
            else:
                results.append((species,item))
        return results,blockers

    def visit(path):
        nonlocal first_empty
        counts['nodes'] += 1
        if counts['nodes'] > node_cap:
            return 'node-limit'
        points = {p for P,_,_ in tiles for p in P}
        smallest = None
        for pt in sorted(points, key=lambda a: (dot(a,a),a)):
            sectors = [pair for item in tiles if (pair := sector_at(pt,item))]
            for start, stop in proper_gaps(sectors):
                options,blockers = metric_options(pt, start, stop)
                if not options:
                    counts['closed_leaves'] += 1
                    if first_empty is None:
                        first_empty = dict(at=encode(pt), start=encode(start), stop=encode(stop),
                                           depth=len(path), blockers=blockers)
                    return 'refuted'
                if smallest is None or len(options)<len(smallest):
                    smallest = options
        if smallest is None:
            witnesses.extend([species, [encode(p) for p in P]] for species, (P,*_) in path)
            return 'no-proper-gap'
        counts['max_branch'] = max(counts['max_branch'],len(smallest))
        for species, item in smallest:
            tiles.append(item)
            child = visit(path+[(species,item)])
            tiles.pop()
            if child != 'refuted':
                return child
        return 'refuted'

    status=visit([])
    return dict(status=status, counts=dict(counts), first_empty=first_empty, additions=witnesses)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args=parser.parse_args()
    saved=json.loads((ROOT / 'oblique-frontier-early-period.json').read_text())['deepest']
    unit=tuple(map(poly,saved['unit']))
    initial=tuple(poly(p) for _,_,p in saved['pieces'])
    result=dict(pair=saved['pair'], singleton=[M['singleton'](P) for P in unit],
                extension=solve(unit,initial,100))
    blob=json.dumps(result,sort_keys=True,indent=2)+'\n'
    outcome=result['extension']
    print(saved['pair'],outcome['status'],outcome['counts'],flush=True)
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-exact-extension.json').read_text()


if __name__=='__main__':
    main()
