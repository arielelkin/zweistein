"""Finite check for the three hexagons in the five-piece Hat."""
from collections import Counter
from fractions import Fraction
from itertools import product

# Unknowns are six angles or six lengths indexed by the starting
# vertex of each side of Q1. Linear rows end in the RHS.
def row(*terms, total=0):
    return [terms.count(i) for i in range(6)] + [total]


def difference(i, j):
    return [x-y for x, y in zip(row(i), row(j))]


def basis(system):
    pivots = {}
    for equation in system:
        v = list(map(Fraction, equation))
        for i in sorted(pivots):
            v = [x-v[i]*y for x,y in zip(v,pivots[i])]
        if not any(v[:6]):
            assert v[6] == 0
            continue
        j = next(i for i,x in enumerate(v) if x)
        pivots[j] = [x/v[j] for x in v]

    def follows(equation):
        v = equation
        for i in sorted(pivots):
            v = [x-v[i]*y for x,y in zip(v,pivots[i])]
        return not any(v)
    return follows


def check(q, r):
    # q and r describe the registrations of Q2 and Q3 on Q1.
    # A vertex i maps to j+h*i. Reflections also shift the side.
    def registration(j, h):
        return ([(j+h*i)%6 for i in range(6)],
                [(j+h*i-(h<0))%6 for i in range(6)])
    b, m = registration(*q)
    c, n = registration(*r)
    angles = basis([
        row(1,total=120), row(5,total=120),
        row(b[5],total=120), row(c[5],total=120),
        difference(0,b[0]),
        row(0,4,c[0],total=360), row(0,2,b[4],total=360),
        row(3,b[3],c[1],total=360),
        row(*range(6),total=720)])
    lengths = basis([
        difference(0,1), difference(0,m[0]), difference(0,n[5]),
        difference(4,5), difference(4,m[4]), difference(4,m[5]),
        difference(2,m[3]), difference(3,n[0]), difference(m[2],n[1])])
    good_angle = [angles(row(i,total=120)) for i in range(6)]
    alternating = all(good_angle[i] for i in (1,3,5))
    if alternating and lengths(difference(2,3)):
        return 'paired'
    for i in (2,3):
        if not all(lengths(difference(0,j)) for j in range(6) if j!=i):
            continue
        if all(good_angle[j] for j in range(6) if j not in (i,i+1)):
            return f'five sides, missing {i}'
        if alternating and angles(difference(2,4)):
            return 'mirror angles'
    raise AssertionError((q,r))


if __name__ == '__main__':
    maps = list(product(range(6), (1,-1)))
    counts = Counter(check(q,r) for q,r in product(maps,repeat=2))
    print(dict(sorted(counts.items())))
