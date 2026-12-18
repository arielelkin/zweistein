"""Periodic witnesses for regular pentagon and strictly obtuse rooted heptagons.

Replay from the repository root in the pinned arisearch environment.
Use --write only for regeneration of the retained evidence.
"""
from itertools import product
import json
from pathlib import Path
import sys

from functools import lru_cache

from sage.all import AA, QQbar, CyclotomicField

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'mixed-regular-heptagons.json'


def quotient(case):
    # The Q slots start with a 144-degree corner. Odd sides meet other Q.
    # A and B have slot pairings 1-3 and 1-5, respectively. S is all self-matched.
    n = 2 if case == 'S' else 4
    sizes = [5]*n + [7]*n
    signs = [1 if i < 2 else -1 for i in range(n)]
    hands = [-s for s in signs]+signs
    table = [[None]*k for k in sizes]

    def native(t, j):
        return (t, j if hands[t] == 1 else sizes[t]-1-j)

    def join(t, j, u, k):
        a,b = native(t,j),native(u,k)
        for (f,l),other in ((a,b),(b,a)):
            assert table[f][l] is None
            table[f][l] = other

    for i in range(n):
        d = i ^ 1
        if i < d:
            join(i,0,d,0)
        join(i,1,n+i,0)
        join(i,4,n+d,6)
        if case == 'S':
            join(i,2,n+d,2)
            join(i,3,n+i,4)
            if i < d:
                for j in (1,3,5):
                    join(n+i,j,n+d,j)
        elif case == 'A':
            f = i ^ 2
            join(i,2,n+f,2)
            join(i,3,n+i,4)
            join(n+i,1,n+f,3)
            if i < d:
                join(n+i,5,n+d,5)
        elif case == 'B':
            f = i ^ 2
            join(i,2,n+f,4)
            join(i,3,n+(f^1),2)
            join(n+i,1,n+f,5)
            if i < d:
                join(n+i,3,n+d,3)
        else:
            raise ValueError(case)
    order = {'S':(1,2,3,4,5,6),'A':(1,3,2,4,5,6),'B':(1,5,2,6,3,4)}[case]
    complements = {tuple(sorted(order[j:j+2])) for j in (0,2,4)}
    cycles = []
    remaining = {(t,j) for t,row in enumerate(table) for j in range(len(row))}
    while remaining:
        first = min(remaining)
        cur = first
        vs = []
        while True:
            remaining.remove(cur)
            t,j = cur
            vs.append(-1 if t < n else (j*hands[t]) % 7)
            u,k = table[t][j]
            assert table[u][k] == cur
            cur = (u,(k+1) % sizes[u])
            if cur == first:
                break
        vs.sort()
        assert len(vs) == 3 and vs[0] == -1,vs
        assert vs == [-1,-1,0] or tuple(vs[1:]) in complements,vs
        cycles.append(vs)
    return dict(case=case,hands=hands,partners=table,cycles=cycles,kinds=[0]*n+[1]*n)


def development(row, turn, lengths, star, embedding):
    """Check length and turn equations and give an exactly developed lattice basis."""
    unit = turn[0]**0
    e36 = turn[0]
    assert embedding(e36) == QQbar.zeta(10)
    assert lengths[::2] == [unit]*4
    h = e36**3
    for cycle in row['cycles']:
        u = unit
        for slot in cycle:
            u *= e36**2 if slot < 0 else turn[slot]
        assert u == -unit
    assert h**3*e36 == unit
    assert all(t*star(t) == unit for t in turn)
    assert turn[1]*turn[3] == turn[2]*turn[4] == turn[5]*turn[6] == h

    @lru_cache(maxsize=4096)
    def xy(z):
        return [float(AA(embedding(z).real())), float(AA(embedding(z).imag()))]

    def cross(a,b):
        # 2i times the signed determinant
        return star(a)*b-a*star(b)

    def form(ts,ls):
        z = unit*0
        path = []
        u = unit
        for t,l in zip(ts,ls,strict=True):
            path.append(z)
            z += u*l
            u *= t
        assert z == 0 and u == unit
        return path

    p = form([e36**2]*5,[unit]*5)
    q = form(turn[1:]+turn[:1],lengths)
    oriented = [(p,q)[t] for t in row['kinds']]
    for i,s in enumerate(row['hands']):
        if s < 0:
            poly = oriented[i]
            oriented[i] = [star(poly[-k]) for k in range(len(poly))]
    faces = {0:p}
    for _ in oriented:
        for i,poly in list(faces.items()):
            for j,(k,l) in enumerate(row['partners'][i]):
                if k in faces:
                    continue
                target = oriented[k]
                orig = target[(l+1)%len(target)]
                rot = (poly[(j+1)%len(poly)]-poly[j]) / (target[l]-orig)
                assert rot*star(rot) == unit
                faces[k] = [poly[j]+rot*(z-orig) for z in target]
    assert len(faces) == len(oriented)
    offsets = []
    for i in range(len(oriented)):
        poly = faces[i]
        for j,(k,l) in enumerate(row['partners'][i]):
            off = faces[k][l]-poly[(j+1)%len(poly)]
            assert off == faces[k][(l+1)%len(faces[k])]-poly[j]
            if off not in offsets:
                offsets.append(off)
    area = sum(cross(poly[j-1],z) for poly in faces.values() for j,z in enumerate(poly))/2
    a,b = next((a,b) for a,b in product(offsets,repeat=2) if cross(a,b)==area)
    assert all(cross(x,b)/area in [unit*k for k in range(-4,5)] and
               cross(a,x)/area in [unit*k for k in range(-4,5)] for x in offsets)
    row.update(basis=[xy(a),xy(b)],
               faces=[[xy(z) for z in faces[i]] for i in range(len(oriented))],
               lengths=[xy(z)[0] for z in lengths],
               turns=[xy(z) for z in turn])
    return row


def mixed_word(word):
    F = CyclotomicField(180)
    embed = F.hom([QQbar.zeta(180)])
    z = F.gen()
    star = lambda v:v.conjugate()
    det = lambda x,y:star(x)*y-x*star(y)
    angles = [144] + [124 if s=='B' else 128 for s in word[1:]]
    if angles[1]!=angles[2]:
        angles = [144]+angles[:0:-1]
    turns = [z**((180-a)//2) for a in angles]
    directions = [F.one()]
    for t in turns[1:]:
        directions.append(directions[-1]*t)
    a = directions[1]+directions[3]
    b = directions[5]
    c = -sum(directions[::2])
    x,y = det(c,b)/det(a,b),det(a,c)/det(a,b)
    assert AA(embed(x))>0 and AA(embed(y))>0
    row = quotient('A')
    row.update(word=word,angles=angles)
    return development(row,turns,[F.one(),x,F.one(),x,F.one(),y,F.one()],star,embed)


def equilateral():
    F = CyclotomicField(20)
    z = F.gen()
    m = 1+z**3
    n = -1-z**9-z**12-z**18
    D = m*m.conjugate()
    E = n*n.conjugate()
    B = (D+E-1)/(2*E)
    r = D/E-B**2
    embed0 = F.hom([QQbar.zeta(20)])
    assert AA(embed0(r))>0
    t = F['t'].gen()
    K = F.extension(t**2-r,'s')
    s = K.gen()
    def embed(x):
        return embed0(x[0])+embed0(x[1])*AA(embed0(r)).sqrt()
    def star(x):
        return K(x[0].conjugate())+s*x[1].conjugate()
    a = n*(B-z**5*s)/m
    c = (n-m*a)/z**12
    turns = [K(z**2),a,K(z**3),z**6/a,K(z**3),c,z**6/c]
    for v in turns:
        val = embed(v)
        assert val.real()>0 and val.imag()>0
    assert len(set(turns)) == 6
    row = quotient('A')
    row.update(word='equilateral')
    return development(row,turns,[K.one()]*7,star,embed)


if __name__ == '__main__':
    data = dict(templates=[quotient(case) for case in 'SAB'],
                drawings=[mixed_word(w) for w in ('ABBCCBC','ABBCCCB','ABCBBCC','ACBBBCC')]
                +[equilateral()])
    data = json.loads(json.dumps(data))
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
    for row in data['drawings']:
        print(row['word'],row['lengths'],row['basis'])
