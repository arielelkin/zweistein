"""Rank and deleted-slot test for all 15-degree switching hexagon connectors."""
from collections import Counter
import itertools
from pathlib import Path
import json
import sys
from sage.all import AA, CyclotomicField, QQ, QQbar, matrix, vector

K = CyclotomicField(24)
u = K.gen()
r = AA(3).sqrt()
w = (11+AA(5).sqrt())/10
y, z = 3-r*w, 2*r-2*w
A_lengths = dict(x=AA(1), y=y, w=w, z=z)
assert min(A_lengths.values()) > QQ(7)/10
A = [(AA(0),AA(0)), (AA(1),AA(0)), (AA(3)/2,r/2), ((3-y)/2,r*(1+y)/2), (AA(0), z)]
A_rev = [((a-A[3][0])/2-r*(b-A[3][1])/2,-r*(a-A[3][0])/2-(b-A[3][1])/2) for a,b in A]
for poly, base in [(A,AA(1)), (A_rev,y)]:
    assert min(a for a,b in poly) == min(b for a,b in poly) == 0
    assert max(a for a,b in poly) == base + QQ(1)/2


def unit(t):
    return ((u**t+u**(-t))/2, (u**t-u**(-t))/(2*u**6))


def rank_test(directions, j):
    # A row a*cos+b*sin giving a rational length relation modulo Q(sqrt(3),sqrt(5))
    # is rational off j and in Q(sqrt(3)) at j. The first two directions are axial.
    transfer = 2*u**2-u**6
    assert transfer == 2*unit(2)[0]
    rows = []
    for i, t in enumerate(directions):
        c, s = unit(t)
        forms = [c,s] + ([transfer*unit(t)[j]] if j in (0,1) else [])
        columns = [vector(QQ,k) for k in forms]
        if i != j:
            rows.extend([v[k] for v in columns] for k in range(1,8))
        else:
            rows.extend([v[k] for v in columns] for k in [1,3,4,5,7])
            rows.append([v[2]+2*v[6] for v in columns])
    return int(matrix(QQ,rows).right_nullity())


def template(directions):
    c, s = zip(*(unit(t) for t in directions))
    last = -sum(s[i] for i in [2,3,4])/2 - 1
    last /= s[5]
    base = -sum(c[i] for i in [2,3,4])/2 - last*c[5]
    lengths = [base, K.one(), K(1)/2, K(1)/2, K(1)/2, last]
    assert all(sum(a*b for a,b in zip(lengths,row)) == 0 for row in [c,s])
    to_real = lambda a: AA(QQbar(a).real())
    b = [to_real(a) for a in lengths]
    assert min(b) > max(b)/20 and b[0] > max(b)*QQ(3)/4
    return b


def classify(directions, j):
    if rank_test(directions,j) > 0:
        return "forced lower rank"
    rem = directions[:j]+directions[j+1:]
    if max(b-a for a,b in zip(rem,rem[1:]+(rem[0]+24,))) >= 12:
        return "deletion fails"
    if len(set(t%12 for t in rem)) < 5:
        return "parallel after deletion"
    return "excluded by deletion"


def illustration(directions, j, name):
    """Specify the actual rank-nine lengths and draw one pair of finite banks."""
    assert rank_test(directions, j) == 0
    b = template(directions)
    dx,dy = zip(*(unit(t) for t in directions))
    mask = [int(i==j) for i in range(6)]
    basis = matrix(K,[dx,dy,mask]).right_kernel().basis()
    assert len(basis) == 3
    scale = A_lengths[name]/b[j]
    lengths = [a*scale for a in b]
    for v,p in zip(basis,[7,11,13],strict=True):
        real = [AA(QQbar(a).real()) for a in v]
        step = AA(p).sqrt()/(100000*max(map(abs,real)))
        lengths = [a+step*q for a,q in zip(lengths,real)]
    assert lengths[j] == A_lengths[name]
    assert min(lengths) > 0 and lengths[0] > QQ(1)/2
    B = [(AA(0),AA(0))]
    for m,c,s in zip(lengths,dx,dy):
        a,b = B[-1]
        B.append((a+m*AA(QQbar(c).real()), b+m*AA(QQbar(s).real())))
    # Closure follows symbolically from the kernel. Avoid a field compositum on the
    # last point by keeping only the six vertices in the display.
    B.pop()
    upper, lower = "000111", "111000"
    out = []
    L = lengths[0]
    for bank,sign in [(upper,1),(lower,-1)]:
        offset = AA(0)
        for letter in bank:
            for poly,span,kind in [(A if letter=="0" else A_rev, AA(1) if letter=="0" else y, "A"+letter),
                                   (B,L,"B")]:
                out.append({"type":kind, "vertices":[[round(float(a+offset),8),round(sign*float(b),8)] for a,b in poly]})
                offset += span
    return dict(directions=[15*t for t in directions],slot=j,shared=name,
                words=[upper,lower],polygons=out,certificate="cairo-shared-connectors.md",
                status="Finite packing only. Display coordinates rounded to eight decimals.")


def main():
    summary = Counter()
    witnesses = []
    catalog = []
    for triple in itertools.combinations(range(7,16), 3):
        directions = (0,6,*triple,16)
        template(directions)
        for j in range(6):
            state = classify(directions,j)
            summary[state] += 4
            catalog.append([*triple,j,state])
            if state == "forced lower rank":
                witnesses.append([*triple,j])
    assert len(catalog) == 504
    print(dict(summary), "lower rank", witnesses)
    data = dict(counts=dict(summary), catalog=catalog,
                drawing=illustration((0,6,8,11,14,16),0,"w"))
    path = Path(__file__).resolve().parents[1]/"certificates"/"cairo-shared-connectors.json"
    if sys.argv[1:] == ["--write"]:
        path.write_text(json.dumps(data,indent=2)+"\n")
    else:
        assert not sys.argv[1:]
    assert json.loads(path.read_text()) == data


if __name__ == "__main__":
    main()
