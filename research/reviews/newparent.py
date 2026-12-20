"""Independent checks for newparent.md and newparent-four.md, with assertions."""
from collections import defaultdict
from pathlib import Path
import runpy

import sympy as sp

# Reuse only the undeformed placement input. Check directed matches
# and full stars via rays, then use a graph and modular elimination.
hat = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                         'searches/source-decoration-hat-patch.py'))
patch = hat['build'](1)
assert len(patch) == 25
phi = [-150,-60,0,0,60,-30,30,120,180,90,150,-120,180,-90]
flag = [1,0,0,0,0,1,1,0,0,1,1,0,0,1]
degrees = [(180 + phi[i-1] - phi[i]) % 360 for i in range(14)]
drift = [flag[i-1] - flag[i] for i in range(14)]
arcs = {}
starts = defaultdict(set)
ends = defaultdict(set)
for _, reflected, vs in patch:
    vs.insert(3, tuple((x+y)/2 for x, y in zip(vs[2], vs[3])))
    ds = [hat['psub'](vs[(i+1)%14], p) for i, p in enumerate(vs)]
    lens = [(hat['R3'] if f else hat['ONE']) / 2 for f in flag]
    for i, p in enumerate(vs):
        a,b = ds[i-1]
        c,d = ds[i]
        assert c*c+d*d == lens[i]*lens[i]
        turn = (180-degrees[i]) * (-1 if reflected else 1)
        r = hat['R3']
        co, si = {0:(2,0), 60:(1,r), 90:(0,2)}[abs(turn)]
        assert 2*(a*c+b*d) == co*lens[i-1]*lens[i]
        assert 2*(a*d-b*c) == si*lens[i-1]*lens[i]*(1 if turn >= 0 else -1)
        q = vs[(i+1)%14]
        if reflected:
            x,y = q,p
        else:
            x,y = p,q
        assert (x,y) not in arcs
        arcs[x,y] = i+14*reflected
        starts[x].add(y)
        ends[y].add(x)

pairs = {(i, arcs[y,x]) for (x,y),i in arcs.items() if (y,x) in arcs and i<=arcs[y,x]}
assert len(pairs) == 35
groups = list(range(28))
for i,j in pairs:
    assert flag[i%14] == flag[j%14]
    groups = [groups[i] if k == groups[j] else k for k in groups]
assert len(set(groups)) == 2

rows = set()
for x, successors in starts.items():
    star = [arcs[x,y] for y in successors]
    star = [i if i < 14 else 14 + (i+1) % 14 for i in star]  # reversed edges start at the next native vertex
    total = sum(degrees[i%14] for i in star)
    if successors != ends[x]:
        assert total < 360
        continue
    assert total == 360
    assert sum(drift[i%14] * (1 if i<14 else -1) for i in star) == 0
    rows.add(tuple(star.count(i) for i in range(28)))
pivots = {}
for row in sorted(rows):
    for i in range(28):
        if not row[i]:
            continue
        if i not in pivots:
            pivots[i] = [x*pow(row[i], -1, 101)%101 for x in row]
            break
        row = [(x-row[i]*y)%101 for x,y in zip(row,pivots[i])]
assert len(rows) == 34 and len(pivots) == 27
print('25 faces, 35 side matches, 34 complete stars, ranks 26 and 27')

# Coordinates of undeformed unit directions, rotated symbolically.
u,v,b = sp.symbols('u v b', real=True)
r = sp.sqrt(3)
def vec(angle, length=1, sign=0):
    a = angle*sp.pi/180
    x,y = sp.cos(a),sp.sin(a)
    if sign:
        x,y = u*x-sign*v*y, u*y+sign*v*x
    return length*sp.Matrix([x,y])

def test(*xs):
    for x in xs:
        num = sp.cancel(x).as_numer_denom()[0]
        assert sp.rem(num, u**2+v**2-1, u) == 0, x

def area(edges):
    z = sp.zeros(2,1)
    twice = 0
    for d in edges:
        twice += z[0]*d[1] - z[1]*d[0]
        z += d
    return twice.expand()/2  # automatic chord to origin

H = {}
for s in (-1,1):
    steps = [vec(a,b,s) if f else vec(a) for a,f in zip(phi,flag)]
    test(*sum(steps, sp.zeros(2,1)))
    H[s] = area(steps)
    test(H[s] - r*(b*b+2)-3*b*(u+s*r*v))
    if s == -1:
        lower = area(steps[5:9])
lo,hi = r*u-3*v,r*u+3*v
test(lower.subs(b,lo) - r*(sp.Rational(19,4)-3*u*u)+9*u*v,
     H[-1].subs(b,lo) - r*(20-12*u*u)+36*u*v)

def pentagon(x,y,length,s):
    edges = [vec(-60),vec(0,2),vec(60,x),vec(150,y,s),vec(210,length,s)]
    test(*sum(edges,sp.zeros(2,1)))
    return area(edges)
test(pentagon(1,lo,hi,-1) - r*(3*u*u-1))

t = v/(r*u)
second = 3/(r*u-v)
for length,x,y,unit,values in (
    (lo,1,hi,r/(1+3*t*t),(2-3*t*t,2-9*t+6*t*t,8-36*t+60*t*t)),
    (second,1+2*second*v,second,r/(1-t)**2,(2+2*t-t*t,2-t+2*t*t,8-16*t+20*t*t))):
    P = pentagon(x,y,length,1)
    Q = H[1].subs(b,length)/2-P
    test(*(a-unit*c for a,c in zip((P,Q,H[-1].subs(b,length)),values)))

half = [vec(-30,b,1), vec(60), vec(0), vec(90,b,1)]
R = half+[-d for d in half]
X,Y = sum(R[2:6],sp.zeros(2,1))
Q = area(R[2:6])
P = H[1]/2-Q
test(Y+r*X+2*r*b*v,Y-r*X-3*b*u-r*b*v+r,
     Q-r*(b*b-1)/4-3*b*u/2,
     P-Q-3*r*(1-b*(u/r-v))/2,
     H[-1]-P-3*Q-3*r*(1-b*(u/r+3*v))/2)
print('Both parents, B chord bound, pentagons, tables I and II and residual areas passed')
