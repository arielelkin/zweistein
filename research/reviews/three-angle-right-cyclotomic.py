"""Rebuild the motif without input poses or linear solves from decimal data."""
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from sage.all import AA, QQ, QQbar, CyclotomicField, matrix, identity_matrix

K = CyclotomicField(28)
z = K.gen()
I = z**7
def re(p):
    return (p+p.conjugate())/2
def im(p):
    return re(-I*p)
def cross(u,v):
    return im(u.conjugate()*v)
def real(x):
    return AA(QQbar(x))

t = im(z**6)/(1+re(z**6))
assert 797 < 1000*real(t) < 798 and 7*t**6-35*t**4+21*t**2-1 == 0
e = identity_matrix(K,10).rows()
dirs = [[z**i for i in seq] for seq in ((0,2,9,15,21),(0,2,8,15,21))]
closure = [sum(e[5*k+i]*f(x) for i,x in enumerate(dirs[k]))
           for k,f in product((0,1),(re,im))]
aliases = [e[1]-e[7],e[4]-e[9]]
banks = [e[3]-e[6],e[0]+e[5]-e[3],2*e[1]-e[3],2*e[0]-e[2]-e[8]]
assert matrix(closure).rank()==4 and matrix(closure+aliases).rank()==6
M = matrix(closure+aliases+banks)
assert M.rank()==9
L = M.right_kernel_matrix()[0]
L = L/L[0]
assert min(map(real,L))>0
print("rational length rank",matrix(QQ,[x.vector() for x in L]).rank())
assert [(i,j) for i in range(10) for j in range(i+1,10) if L[i]==L[j]]==[(1,7),(3,6),(4,9)]
species = [1,0,0,0,0,0,0,1]
rays = [0,14,15,1,10,25,24,11]
hands = [1,-1,-1,1,-1,1,1,-1]
T = []
for k,r,h in zip(species,rays,hands):
    f = [K(0)]
    for i,d in enumerate(dirs[k]):
        f.append(f[-1]+L[5*k+i]*z**r*d**h)
    assert f.pop()==0
    T.append(f)
def place(i,j,p):
    T[i] = [p+x-T[i][j] for x in T[i]]
place(2,1,T[0][4])
u = T[2][4]-T[0][1]
place(3,0,T[2][0])
place(4,1,T[0][2])
place(6,0,T[4][0])
place(5,4,T[6][1])
place(7,0,T[5][0])
v = T[5][1]-T[1][3]-u
vol = cross(u,v)
assert real(vol)<0
drawing = json.loads((Path(__file__).resolve().parents[1]/
    'certificates/three-angle-right-isolated-motif.json').read_text(),parse_float=lambda x: QQ(Fraction(x)))
assert drawing['kinds']==species and len(drawing['faces'])==8
for F,G in zip([*T,[u,v]],[*drawing['faces'],drawing['basis']],strict=True):
    for p,(x,y) in zip(F,G,strict=True):
        assert abs(real(re(p))-x)+abs(real(im(p))-y)<QQ(1)/10**13
def edges(F):
    return zip(F,F[1:]+F[:1])
for F,h in zip(T,hands):
    assert all(real(h*cross(q-p,r-p))>0 for p,q in edges(F) for r in F if r not in (p,q))
assert sum(h*cross(p,q) for F,h in zip(T,hands) for p,q in edges(F))==-2*vol
# A single common bounding range for all faces in lattice coordinates.
for F in T:
    for x in F:
        assert -1<real(cross(x,v)/vol)<2 and -1<real(cross(u,x)/vol)<2
P = [[(real(re(x)),real(im(x))) for x in F] for F in T]
def separated(i,j,d):
    dx,dy = real(re(d)),real(im(d))
    for (a,b),(x,y) in edges(P[i]):
        if all(hands[i]*((x-a)*(s+dy-b)-(y-b)*(r+dx-a))<=0 for r,s in P[j]):
            return True
    return False
n = 0
for i,j,m,k in product(range(8),range(8),range(-2,3),range(-2,3)):
    if i==j and m==k==0:
        continue
    delta = m*u+k*v
    assert separated(i,j,delta) or separated(j,i,-delta)
    n += 1
print(n,"checks pass")
