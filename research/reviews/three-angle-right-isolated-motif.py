"""Reconstruct and verify the isolated-angle period cell independently."""
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from sage.all import AA, QQ, PolynomialRing, matrix, vector

record = Path(__file__).resolve().parents[1] / "certificates/three-angle-right-isolated-motif.json"
drawing = json.loads(record.read_text(), parse_float=Fraction)
R = PolynomialRing(QQ, "t")
t = R.gen()
(t,) = [t for t in (7*t**6-35*t**4+21*t**2-1).roots(AA,multiplicities=False)
        if QQ(797)/1000 < t < QQ(798)/1000]
c,s = (1-t*t)/(1+t*t),2*t/(1+t*t)
a,d = 1-2*c*c,2*c*s
dirs = [[(1,0),(a,d),(-d,a),(-s,-c),(0,-1)],
        [(1,0),(a,d),(-c,s),(-s,-c),(0,-1)]]
equations = [{1:1,7:-1},{4:1,9:-1},{3:1,6:-1},{0:1,3:-1,5:1},{1:2,3:-1},{0:2,2:-1,8:-1}]
equations += [{5*k+i:u[j] for i,u in enumerate(dirs[k])} for k,j in product(range(2),repeat=2)]
kernel = matrix(AA,[[row.get(i,0) for i in range(10)] for row in equations]).right_kernel_matrix()
assert kernel.nrows()==1
lengths = kernel[0]/kernel[0][0]
assert min(lengths)>0

def det(p,q):
    return p[0]*q[1]-p[1]*q[0]

def rotate(p,ray):
    x,y = p
    u,v = ray
    return vector(AA,(x*u-y*v,x*v+y*u))

def norm2(p):
    return p.dot_product(p)

# Exact rotation through pi/14 has cosine s and sine c.
rays = [vector(AA,(1,0))]
for _ in range(27):
    rays.append(rotate(rays[-1],(s,c)))
assert rotate(rays[-1],(s,c))==rays[0]

native = []
for k in range(2):
    points = [vector(AA,(0,0))]
    for i,ray in enumerate(dirs[k]):
        points.append(points[-1]+lengths[5*k+i]*vector(AA,ray))
    assert points.pop()==points[0]
    assert all(det(q-p,r-p)>0 for i,(p,q) in enumerate(zip(points,points[1:]+points[:1]))
               for j,r in enumerate(points) if j not in {i,(i+1)%5})
    native.append(points)

display_faces = [[vector(QQ,p) for p in face] for face in drawing["faces"]]
display_basis = [vector(QQ,p) for p in drawing["basis"]]
offsets = []
poses = []
for species,face in zip(drawing["kinds"],display_faces):
    ray = min(range(28),key=lambda j:norm2(face[1]-face[0]-lengths[5*species]*rays[j]))
    hand = 1 if det(face[1]-face[0],face[2]-face[0])>0 else -1
    offsets.append([rotate((x,hand*y),rays[ray]) for x,y in native[species]])
    poses.append((ray,hand))

# Rounded geometry proposes endpoint matches, which determine translations
# through an exact linear system. The packing proof below checks the solution
# independently of how any candidate endpoint matches were selected.
n = len(offsets)
rows = [[1]+[0]*(n+1)]
rhs = [vector(AA,(0,0))]
for i,j,h,k,u,v in product(range(n),range(n),range(5),range(5),range(-2,3),range(-2,3)):
    delta = display_faces[i][h]-display_faces[j][k]-u*display_basis[0]-v*display_basis[1]
    if norm2(delta)>QQ(1)/10**22:
        continue
    row = [0]*(n+2)
    row[i] += 1
    row[j] -= 1
    row[-2:] = [-u,-v]
    rows.append(row)
    rhs.append(offsets[j][k]-offsets[i][h])
M = matrix(AA,rows)
assert M.rank()==n+2
solved = M.solve_right(matrix(AA,rhs)).rows()
u,v = solved[-2:]
determinant = det(u,v)
assert determinant
polygons = [[base+offset for offset in face] for base,face in zip(solved,offsets)]

def area(poly):
    return abs(sum(det(p,q) for p,q in zip(poly,poly[1:]+poly[:1])))/2

def disjoint(poly,other):
    for source in (poly,other):
        for p,q in zip(source,source[1:]+source[:1]):
            x = [det(q-p,w) for w in poly]
            y = [det(q-p,w) for w in other]
            if max(x)<=min(y) or max(y)<=min(x):
                return True
    return False

def bounds(poly):
    x,y = zip(*[(det(p,v)/determinant,det(u,p)/determinant) for p in poly])
    return min(x),max(x),min(y),max(y)

assert sum(map(area,polygons))==abs(determinant)
bounds_by_tile = list(map(bounds,polygons))
checks = 0
for i,j in product(range(n),repeat=2):
    a0,a1,b0,b1 = bounds_by_tile[i]
    c0,c1,d0,d1 = bounds_by_tile[j]
    for m in range(int((a0-c1).ceil()),int((a1-c0).floor())+1):
        for k in range(int((b0-d1).ceil()),int((b1-d0).floor())+1):
            if i==j and m==k==0:
                continue
            assert disjoint(polygons[i],[p+m*u+k*v for p in polygons[j]])
            checks += 1
assert all(norm2(p-q)<QQ(1)/10**22
           for exact,display in zip(polygons,display_faces) for p,q in zip(exact,display))
assert all(norm2(p-q)<QQ(1)/10**22 for p,q in zip((u,v),display_basis))
print("exact verified motif", n, "tiles;", checks, "overlap checks;", len(rows), "placement equations")
print("poses", poses)
