"""A three-length obtuse (5,7) pair with a mandatory 16-face translation cell."""
from itertools import product
import json
from pathlib import Path
import sys
from sage.all import AA, NumberField, PolynomialRing, QQ, matrix

from unrestricted_obtuse import rings, prune, corner_sets, equation, verify_torus
from obtuse_four_lift import lift, offer, requirements

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'obtuse-three-sextic.json'
WORDS = ('00102','0112122')
R = PolynomialRing(QQ,'x')
x = R.gen()
P = (1043137388987874383139013*x**6 + 34759349308652022054598376*x**5
     + 26873324092953100656574569*x**4 - 51686785212448603014671588*x**3
     - 60756090075068467079798301*x**2 + 44971726435088815435445036*x
     - 6883658070597282836949857)
assert P.is_irreducible()
(root,) = [a for a,m in P.roots(AA) if QQ(11)/10<a<QQ(12)/10]
K = NumberField(P.monic(),'t',embedding=root)
emb = K.hom([root],AA)
zero = (K.zero(),K.zero())
one = (K.one(),K.zero())


def unit(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def mul(u,v):
    a,b = u
    c,d = v
    return (a*c-b*d,a*d+b*c)


def add(u,v):
    return (u[0]+v[0],u[1]+v[1])


def sub(u,v):
    return (u[0]-v[0],u[1]-v[1])


def scale(u,t):
    return (u[0]*t,u[1]*t)


def bar(u):
    return (u[0],-u[1])


def neg(u):
    return (-u[0],-u[1])


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def xy(z):
    return [float(emb(c)) for c in z]


def rotations(d,b=unit(K.gen())):
    a,c = unit(K(8)/7),unit(K(7)/2)
    e = neg(bar(mul(mul(a,a),mul(c,d))))
    return (a, mul(mul(a,e),bar(b)), mul(mul(b,c),bar(e)), mul(mul(d,e),bar(b)),
            b, bar(mul(a,e)), bar(mul(a,c)), bar(mul(c,d)), bar(mul(d,e)), c, d, e)


def angles():
    T=PolynomialRing(K,'v')
    v=T.fraction_field().gen()
    m=closure(rotations(unit(v)))[1]
    a,b=[T(m.matrix_from_rows([0,1,k]).det().numerator()) for k in (2,3)]
    p=a.gcd(b)
    assert p.degree()==1
    D=-p[0]/p[1]
    result=rotations(unit(D))
    # Derivative in the tangent parameters of interior angles 4 and a.
    jac=[]
    for angles,value in ((rotations(unit(D),unit(v)),K.gen()),(rotations(unit(v)),D)):
        m=closure(angles)[1]
        jac.append([m.matrix_from_rows([0,1,k]).det().derivative(v)(value) for k in (2,3)])
    assert matrix(K,jac).det()!=0
    assert closure(result)[1].matrix_from_rows([0,1]).rank()==2
    for u in result:
        assert mul(u,bar(u))==one and emb(u[0])<0<emb(u[1])
    return result


def closure(ang):
    words = [tuple(map(int,w)) for w in WORDS]
    headings = []
    rows = []
    for base,w in zip((0,5),words):
        u = one
        columns = [zero]*3
        directions = []
        for j,label in enumerate(w):
            if j:
                u = mul(u,neg(bar(ang[base+j])))
            directions.append(u)
            columns[label] = add(columns[label],u)
        assert mul(u,neg(bar(ang[base])))==one
        rows.extend(zip(*columns))
        headings.append(directions)
    return headings,matrix(rows)


def prototypes(ang):
    words = [tuple(map(int,w)) for w in WORDS]
    headings,m=closure(ang)
    L, = m.right_kernel_matrix().rows()
    assert L[0]==1 and len(set(L))==3 and all(emb(t)>0 for t in L)
    result = []
    for w,dirs in zip(words,headings):
        poly = []
        p = zero
        for label,u in zip(w,dirs):
            poly.append(p)
            p = add(p,scale(u,L[label]))
        assert p==zero and len(set(poly))==len(poly)
        for j,p in enumerate(poly):
            q = poly[(j+1)%len(poly)]
            assert all(emb(det(sub(q,p),sub(v,p)))>0 for v in poly if v not in (p,q))
        result.append(poly)
    return result,L


def crowns(ang):
    def fits(triple):
        i,j,k = triple
        return mul(mul(ang[i],ang[j]),ang[k])==one
    valid = [[r for r in rings(WORDS,h) if all(fits(z) for z in corner_sets(WORDS,h,r))] for h in range(2)]
    history,keep = prune(WORDS,valid)
    assert history==[[2,2]]
    assert list(map(len,keep))==[2,2]
    stars = frozenset(z for h,cr in enumerate(keep) for r in cr for z in corner_sets(WORDS,h,r))
    states = {(h,i,d) for h,i,d in product((0,1),(0,1),(1,-1))}
    graph = {}
    for h,i,d in states:
        r = keep[h][i]
        neighbors = []
        for l,(t,j,s) in enumerate(r):
            k, = [k for k,u in enumerate(keep[t]) if requirements(WORDS,h,r,l)==(t,offer(u,j))]
            neighbors.append((t,k,-s*d))
        graph[h,i,d] = neighbors
    reached = {(0,0,1)}
    for _ in states:
        reached.update(z for v in tuple(reached) for z in graph[v])
    assert reached==states
    assert keep[0][0][1]==(0,1,-1)
    assert graph[0,0,1][1]==(0,0,1)
    for (h,i,d),neighbors in graph.items():
        for (_,j,_),state in zip(keep[h][i],neighbors,strict=True):
            assert graph[state][j]==(h,i,d)
    hands,partners = lift(WORDS,stars,keep)
    verify_torus(WORDS,equation(stars),hands,partners)
    assert len(hands)==16
    return stars,hands,partners,keep


def develop(proto,hands,partners):
    raw = []
    for i,d in enumerate(hands):
        poly = proto[i//8]
        raw.append(poly if d==1 else [bar(v) for v in poly[:1]+poly[:0:-1]])
    faces = {0:raw[0]}
    for _ in raw:
        for i,poly in list(faces.items()):
            for j,(t,k) in enumerate(partners[i]):
                if t in faces:
                    continue
                other = raw[t]
                a = other[(k+1)%len(other)]
                u = sub(other[k],a)
                v = sub(poly[(j+1)%len(poly)],poly[j])
                rot = scale(mul(v,bar(u)),1/mul(u,bar(u))[0])
                assert mul(rot,bar(rot))==one
                faces[t] = [add(poly[j],mul(rot,sub(p,a))) for p in other]
    offsets = {zero}
    for i,poly in faces.items():
        for j,(t,k) in enumerate(partners[i]):
            other = faces[t]
            z = sub(poly[j],other[(k+1)%len(other)])
            assert z==sub(poly[(j+1)%len(poly)],other[k])
            offsets.add(z)
    area = sum(det(poly[j-1],p) for poly in faces.values() for j,p in enumerate(poly))/2
    assert emb(area)>0
    candidates = sorted(offsets,key=lambda z:(emb(z[0]),emb(z[1])))
    u,v = next((u,v) for u,v in product(candidates,repeat=2) if det(u,v)==area)
    assert all(det(w,v)/area in QQ and det(u,w)/area in QQ and
               (det(w,v)/area).denominator()==1 and (det(u,w)/area).denominator()==1 for w in offsets)
    return [faces[i] for i in range(len(hands))],(u,v)


def run():
    ang = angles()
    proto,L = prototypes(ang)
    stars,hands,partners,keep = crowns(ang)
    assert len(set(ang))==12
    faces,basis = develop(proto,hands,partners)
    return dict(words=list(WORDS),angle_vectors=[xy(u) for u in ang],
                stars=[''.join(format(i,'x') for i in s) for s in sorted(stars)],
                crowns=[[['%s%x'%('+' if d==1 else '-',5*t+j) for t,j,d in r] for r in cr] for cr in keep],
                hands=hands,partners=partners,kinds=[0]*8+[1]*8,
                basis=list(map(xy,basis)),faces=[list(map(xy,f)) for f in faces],
                length_sextic_coefficients=[[str(c) for c in t.list()] for t in L])


if __name__ == '__main__':
    data = {'drawings':[run()]}
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
    print('16 faces, sextic lengths, connected signed crowns')
