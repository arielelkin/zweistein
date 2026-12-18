"""Read both four-length sharpness certificates without importing their producers."""
from fractions import Fraction
from itertools import combinations_with_replacement
import json

from sage.all import AA, QQ, QQbar, PolynomialRing, matrix

from obtuse_four_oriented import (CERT, INDEX, NEXT, Vertices, opposite, peel,
                                  quotient, union)


def cubic(row):
    x = PolynomialRing(QQ, 'x').gen()
    p = 800*x**3 + 660*x**2 - 3011*x - 1680
    (t,) = [t for t,m in p.roots(AA) if 184 < 100*t < 185]
    assert p.is_irreducible()
    t = QQbar(t)
    i = QQbar.zeta(4)

    def U(u):
        return (1 + i*u)/(1 - i*u)

    a,b,c = U(QQ(5)/4),U(QQ(5)/2),U(t)
    angles = [a,1/(a*b),-b/(a*c),a,c, a,1/a**2,a,1/c**2,-c/b,b,c]
    lengths = [sum(QQ(d)*t**j for j,d in enumerate(v))
               for v in row['length_cubic_coefficients']]
    return angles,lengths


def cyclotomic(row):
    z = QQbar.zeta(48)
    units = [13,14,16,16,13,17,19,16,16,16,19,17]
    assert [2*a for ang in row['angles'] for a in ang] == [15*u for u in units]
    lengths = [sum(QQ(d)*z**j for j,d in enumerate(v))
               for v in row['length_zeta48_coefficients']]
    return [z**u for u in units],lengths


def geometry(word, angles, lengths):
    assert len(set(lengths)) == len(lengths) == 4
    assert all(v.imag()==0 and v.real()>0 for v in lengths)
    assert len(angles) == 12
    assert all(u*u.conjugate()==1 and u.real()<0<u.imag() for u in angles)
    rows = []
    for w, turn in ((word[:5],angles[:5]), (word[5:],angles[5:])):
        u = QQbar(1)
        edges = []
        columns = [QQbar(0)]*4
        for c, a in zip(w,turn[1:]+turn[:1],strict=True):
            edges.append(u*lengths[int(c)])
            columns[int(c)] += u
            u /= -a
        assert u==1 and sum(edges)==0
        # Rotate each support onto the real axis and test every other vertex.
        for j, e in enumerate(edges):
            path = edges[j:]+edges[:j]
            for k in range(2,len(w)):
                assert (sum(path[:k])/e).imag() > 0
        rows.extend(([u.real() for u in columns],[u.imag() for u in columns]))
    if word == '010230022122':
        assert lengths[0]==1 and matrix(AA,rows).rank()==3


def check(word, size, kind, metric):
    row, = json.loads((CERT/f'obtuse-four-{kind}.json').read_text(),
                      parse_float=Fraction)['drawings']
    assert ''.join(row['words']) == word
    angles,lengths = metric(row)
    geometry(word,angles,lengths)
    stars = {(a,b,c) for a,b,c in combinations_with_replacement(range(12),3)
             if angles[a]*angles[b]*angles[c]==1}
    hands, pairs = row['hands'],row['partners']
    assert len(hands)==len(pairs)==size
    index = {(f,j):i for i,(f,j) in enumerate(
        (f,j) for f in range(size) for j in range(5+2*(f>=size//2)))}
    assert [len(r) for r in pairs] == [5]*(size//2)+[7]*(size//2)
    assert quotient(word,hands,[index[f,j] for r in pairs for f,j in r]) <= stars
    V = Vertices(word)
    rings = V.crowns(union(V.eq[s] for s in stars))
    history = list(peel(rings))
    counts = [[sum(len(r)==n for r in group) for n in (5,7)] for group in history]
    print(size,'faces, crowns with both hands',counts)
    if size == 12:
        assert counts[0] == [16,1296]
        for r in rings:
            if len(r)==5:
                # The previous mate starts at corner 3, the outgoing mate ends there.
                for p,prev,a,nxt in r:
                    if p%12 == 3:
                        assert prev%12 == NEXT[a]%12 == 3
        assert word.count('3')==1 and word[-1]=='3'
        return

    assert counts == [[12,42],[8,4],[4,4]]
    rings = history[-1]
    direct = set()
    for r in rings:
        if r[0][0] < 12:
            direct.add(tuple(('+' if k>=12 else '-')+format(INDEX[k],'x') for _,_,k,_ in r))
    assert direct == {tuple(c) for cr in row['crowns'] for c in cr}
    # Recover all transitions. A fixed side on a positive A state is its own mate.
    graph, loops = [], []
    for i,r in enumerate(rings):
        adj = set()
        for x in r:
            j, = [j for j,s in enumerate(rings) if opposite(x) in s]
            adj.add(j)
            if i==j and x[0]==x[2]:
                loops.append(x[0])
        graph.append(adj)
    assert 2 in loops
    for i in range(len(rings)):
        seen = {i}
        for _ in rings:
            seen |= set().union(*(graph[j] for j in seen))
        assert len(seen)==8


if __name__ == '__main__':
    check('001120222203',12,'motif',cyclotomic)
    check('010230022122',16,'cubic',cubic)
