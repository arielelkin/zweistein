"""Reconstruct the sextic example from its lengths, checking the full Jacobian."""
import json
from itertools import combinations_with_replacement
from sage.all import AA, QQ, PolynomialRing, NumberField, matrix
from obtuse_four_oriented import CERT, INDEX, Vertices, opposite, quotient, union

row, = json.loads((CERT/'obtuse-three-sextic.json').read_text())['drawings']
w = ''.join(row['words'])
assert w == '001020112122'
x = PolynomialRing(QQ, 'x').gen()
p = (1043137388987874383139013*x**6 + 34759349308652022054598376*x**5
     + 26873324092953100656574569*x**4 - 51686785212448603014671588*x**3
     - 60756090075068467079798301*x**2 + 44971726435088815435445036*x
     - 6883658070597282836949857)
assert p.is_irreducible()
root, = [v for v in p.roots(AA,multiplicities=False) if 11 < 10*v < 12]
K = NumberField(p.monic(),'t')
positive = K.hom([root], AA)
t = K.gen()
y = PolynomialRing(K,'y').gen()
C = y.parent().quotient(y*y+1,'I')
I = C.gen()
def re(z):
    return C(z).lift()[0]
def im(z):
    return C(z).lift()[1]
def U(v):
    return (1+I*v)/(1-I*v)

L = [sum(QQ(d)*t**j for j,d in enumerate(v)) for v in row['length_sextic_coefficients']]
assert len(set(L)) == 3 and L[0]==1 and all(positive(v)>0 for v in L)
a,b,c = U(QQ(8)/7),U(t),U(QQ(7)/2)
# The five directed unit sides are 1, abcd, 1/(ac), ab, -a.
d = (L[2]*a-1-a*b-L[1]/(a*c))/(a*b*c)
e = -1/(a*a*c*d)
angles = [a,a*e/b,b*c/e,d*e/b,b,1/(a*e),1/(a*c),1/(c*d),1/(d*e),c,d,e]
assert len(set(angles)) == 12
for u in angles:
    assert re(u)**2+im(u)**2 == 1 and positive(re(u))<0<positive(im(u))
# Log derivatives in the phases of b,d. The third and fourth columns vary
# the ratios L1,L2. This tests all four closure equations simultaneously.
db = [0,-1,1,-1,1,0,0,0,0,0,0,0]
dd = [0,-1,1,0,0,1,0,-1,0,0,1,-1]
jac = []
for slots in (range(5),range(5,12)):
    u = C(1)
    edges = []
    J = [C(0)]*4
    h = k = 0
    for j in slots:
        if j != slots.start:
            u /= -angles[j]
            h -= db[j]
            k -= dd[j]
        index = int(w[j])
        v = L[index]*u
        J[0] += I*h*v
        J[1] += I*k*v
        if index:
            J[1+index] += u
        edges.append(v)
    assert u == -angles[slots.start] and sum(edges)==0
    for j,v in enumerate(edges):
        path = edges[j:]+edges[:j]
        assert all(positive(im(sum(path[:n])/v))>0 for n in range(2,len(slots)))
    jac.extend([[f(z) for z in J] for f in (re,im)])
assert matrix(K,jac).det() and matrix(K,jac)[:2,2:].det()

V = Vertices(w)
fits = {s for s in combinations_with_replacement(range(12),3)
        if angles[s[0]]*angles[s[1]]*angles[s[2]]==1}
rings = V.crowns(union(V.eq[s] for s in fits))
assert len(rings)==8
direct = {tuple(('+' if k>=12 else '-')+format(INDEX[k],'x') for _,_,k,_ in r)
          for r in rings if r[0][0]<12}
assert direct == {tuple(c) for cr in row['crowns'] for c in cr}
graph = []
loop = False
for i,r in enumerate(rings):
    adj = set()
    for x in r:
        j, = [j for j,s in enumerate(rings) if opposite(x) in s]
        assert opposite(opposite(x)) == x
        adj.add(j)
        loop |= i==j and x[0]==x[2]==1
    graph.append(adj)
seen = {0}
for _ in rings:
    seen |= set().union(*(graph[j] for j in seen))
assert loop and len(seen)==8
hands,pairs = row['hands'],row['partners']
assert len(hands)==16 and list(map(len,pairs))==[5]*8+[7]*8
idx = {(f,j):i for i,(f,j) in enumerate(
    (f,j) for f in range(16) for j in range(len(pairs[f])))}
stars = quotient(w,hands,[idx[f,j] for r in pairs for f,j in r])
assert stars <= fits and {''.join(format(i,'x') for i in s) for s in stars} == set(row['stars'])
print('Sextic field, strict supports, full Jacobian, 8 signed crowns, 16 faces',row['stars'])
