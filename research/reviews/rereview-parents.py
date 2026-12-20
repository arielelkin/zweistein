"""Auxiliary exact checks for rereview-parents.md. Run with Conda Python."""
from collections import defaultdict
from pathlib import Path
import runpy
import sympy as sp

root = Path(__file__).resolve().parents[1]
src = runpy.run_path(str(root / 'searches/ammann-two-class-reconstruct.py'))
s, t = src['QQ']('1/2'), src['QQ']('4/5')
tri = src['sun']()
for step in range(3):
    tri = src['subdivide'](tri)
segments = {frozenset(pair) for rh in src['rhombs'](tri)
            for pair in src['place'](rh, 'B', 'B', s, t)[3]}
refs = src['reference_tiles'](s, t)
refs['P2'] = refs['P2'][2:] + refs['P2'][:2]
rows = [line.split() for line in (root / 'lemmas/ammann-common-tip.md').read_text().splitlines()
        if line.startswith(('    H6 ', '    P1 ', '    P2 '))]
assert len(rows) == 17
# Match rotations of exact scaled prototypes to decoration segments directly.
choices = {}
neighbors = defaultdict(list)
for role, face, *vs in rows:
    p = refs[role]
    n = len(p)
    assert n == len(vs)
    choices[face] = []
    for i, v in enumerate(vs):
        neighbors[v].append((vs[i-1], vs[(i+1) % n]))
    for edge in segments:
        for a, b in (tuple(edge), tuple(reversed(tuple(edge)))):
            q = (b-a)/(p[1]-p[0])
            if q*q.conjugate() != src['iphi']**6:
                continue
            pts = [a + q*(x-p[0]) for x in p]
            if all(frozenset((x, pts[k-1])) in segments for k,x in enumerate(pts)):
                choices[face].append(dict(zip(vs, pts)))
assert {int(v) for v, pairs in neighbors.items()
        if sorted(x for x,y in pairs) == sorted(y for x,y in pairs)} == {
            25,36,38,40,41,44,47,48,49,51,85}

def embed(m, todo):
    if not todo:
        return m
    face = max(todo, key=lambda x: len(m.keys() & choices[x][0].keys()))
    for choice in choices[face]:
        if all(m.get(v,pt) == pt for v,pt in choice.items()):
            enlarged = m | choice
            if len(set(enlarged.values())) == len(enlarged):
                result = embed(enlarged, todo - {face})
                if result:
                    return result

mapping = embed({}, set(choices))
assert mapping
# At each directed corner exclude any decoration ray strictly inside it.
rays = defaultdict(set)
for segment in segments:
    a, b = segment
    rays[a].add(b-a)
    rays[b].add(a-b)
turn = src['turn']
for v, pairs in neighbors.items():
    p = mapping[v]
    for prev, nxt in pairs:
        a, b = mapping[nxt]-p, mapping[prev]-p
        assert turn(a, b) > 0
        assert all(turn(a, c) <= 0 or turn(c, b) <= 0 for c in rays[p])
print('All 17 Ammann faces embed at their stated registrations.')

r = sp.sqrt(3)
u, v, b, t = sp.symbols('u v b t')
def e(angle, length=1, sign=0):
    a = sp.pi*angle/180
    x, y = sp.cos(a), sp.sin(a)
    if sign:
        x, y = u*x-sign*v*y, sign*v*x+u*y
    return sp.Matrix([length*x, length*y])

def area(steps, closed=True):
    p, twice = sp.zeros(2,1), 0
    for step in steps:
        twice += sp.det(p.row_join(step))
        p += step
    if closed:
        for x in p:
            check(x)
    return sp.expand(twice/2)

def check(expr):
    assert sp.rem(sp.cancel(expr).as_numer_denom()[0], u*u+v*v-1, u) == 0

def parent(sign):
    angles = [-150,-60,0,60,-30,30,120,180,90,150,-120,180,-90]
    return [e(a,b,sign) if j in (0,4,5,8,9,12) else e(a,2 if j == 2 else 1) for j,a in enumerate(angles)]

hm, hp = area(parent(-1)), area(parent(1))
for sign, h in ((-1,hm),(1,hp)):
    check(h - (r*b**2 + 3*b*u + sign*3*r*b*v + 2*r))
bi, z = r*u-3*v, r*u+3*v
pi = area([e(-60),e(0,2),e(60),e(150,z,1),e(210,bi,1)])
check(pi-r*(3*u*u-1))
check(area(parent(-1)[4:8],False).subs(b,bi)-r*(sp.Rational(19,4)-3*u*u)+9*u*v)
check(hm.subs(b,bi)-r*(20-12*u*u)+36*u*v)
bii = 3/(r*u-v)
pii = area([e(-60),e(0,2),e(60,1+2*bii*v),e(150,bii,1),e(210,bii,1)])
for param,p,unit,row in [
        (bi,pi,r/(1+3*t*t),(2-3*t*t,2-9*t+6*t*t,8-36*t+60*t*t)),
        (bii,pii,r/(1-t)**2,(2+2*t-t*t,2-t+2*t*t,8-16*t+20*t*t))]:
    for val,target in zip((p,hp/2-p,hm),row):
        check(val.subs(b,param)-(unit*target).subs(t,v/(r*u)))
R = [e(-30,b,1),e(60),e(0),e(90,b,1)]
q = area(R+[-s for s in R])/2
check(q-(r*b*b/4+3*b*u/2-r/4))
check(hp/2-2*q-3*r/2*(1-b*(u/r-v)))
check(hm-hp/2-2*q-3*r/2*(1-b*(u/r+3*v)))
print('All Hat area identities agree.')
