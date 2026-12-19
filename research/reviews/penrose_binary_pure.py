"""Independent boundary fixtures for the packed ring and line closure tests."""
from itertools import permutations, product
from sympy import Matrix, Symbol, Poly, gcd
from penrose_vertex_binary_rank_exact import ring, rank
from penrose_vertex_binary_ring_exact import ring_filter
from penrose_vertex_binary_metric_line import metric_line


def packed():
    # Target a central triangle (4,4,4), quadrilateral (3,3,3,3).
    # Make alternative test rows from arbitrary thick angles with many thin matches.
    rows = [(0,)*11]
    for thick in set(permutations((3,3,3,4,4))):
        rows.extend(thick + thin + (6,) for thin in product((4,5,6),repeat=5))
    for w, choices in rank.pairs.items():
        for v in choices:
            reference = ring(w, v, rows)
            assert len(reference)>1
            for scale in [1, -2, 390, -391, 10**80]:
                batch = [tuple(x*scale for x in row) for row in rows]
                assert ring_filter(w, v, batch) == [
                    tuple(x*scale for x in row) for row in reference]


def lines():
    # A closed non-unit metric at parameter zero. Side 4 points right,
    # other directions in half-turns are ±1/3, ±4/5, giving length
    # 2 cos(pi/5)-1. The thin pentagon is regular.
    point = Matrix([10,8,9,8,10]+[9]*5+[15])
    change = Matrix([1,-1]+[0]*9)
    assert metric_line("00001", "00000", [point, change]) is None
    assert metric_line("00001", "00000", [point+change, 7*point-change]) is None

    x = Symbol("x")
    f = x - x**-5 + x**-7 - x**-3
    for b,c,d in permutations([6,2,-4]):
        g = x**5 - x**(5-b) + x**(5-b-c) - x
        u = Poly(((g-f)*x**15).expand(), x)
        v = Poly(((f-f.subs(x,1/x))*x**15).expand(), x)
        assert gcd(u,v).monic() == Poly(x**8*(x**2-1), x, domain="QQ")


if __name__ == "__main__":
    packed()
    lines()
    print("packed ring and angle fixtures passed")
