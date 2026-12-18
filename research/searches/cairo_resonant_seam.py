"""Finite contacts and diagnostic samples for the four-letter resonant Cairo seam."""
import json
from pathlib import Path
import sys
from sage.all import AA

root = lambda n: AA(n).sqrt()
r = root(3)
t = AA(2).nth_root(5)
x = AA(1)
w = (11+root(5))/10
y, z = 3-r*w, 2*r-2*w
L = 2*w
A = [(AA(0),AA(0)), (x,AA(0)), (3*x/2,r/2), ((3-y)/2,r*(1+y)/2), (AA(0),z)]
# Positive cosines and sines at 7.5 and 37.5 degrees.
C, S = ((4+root(6)+root(2))/8).sqrt(), ((4-root(6)-root(2))/8).sqrt()
c, s = ((4+root(6)-root(2))/8).sqrt(), ((4-root(6)+root(2))/8).sqrt()
assert 1<t<2
assert all(k<1000*v<k+1 for v,k in [(C,991),(S,130),(c,793),(s,608)])
m, n, p = t/1000, t**2/1000, t**3/1000
ell = 2*(w*(2-s-C)-m*S-n*c-p/root(2))
h = r*ell/2-m*C-w*(c-S)+n*s+p/root(2)
assert L>2 and h>0 and ell>0
B = [(AA(0),AA(0)),(L,AA(0)),(L,h)]
for u,v in [(-m*S,m*C),(-w*s,w*c),(-w*C,-w*S),(-n*c,-n*s)]:
    B.append((B[-1][0]+u,B[-1][1]+v))
B.append((ell/2,r*ell/2))
assert all(0<u<L and v>0 for u,v in B[3:])

def rotate(P, co, si):
    return [(u*co-v*si, u*si+v*co) for u,v in P]

def translate(P, u0, v0):
    return [(u+u0,v+v0) for u,v in P]

def arm(i,j,sign):
    u,v = A[i]
    du,dv = A[j][0]-u, A[j][1]-v
    length = (du**2+dv**2).sqrt()
    pose = rotate(translate(A,-u,-v),du/length,-dv/length)
    return [(a,sign*b) for a,b in pose],length

arms = {}
for key,i,j,sign,width,overhang in [
        ('x',0,1,1,x,x/2), ('y',3,2,-1,y,x/2),
        ('w',3,4,1,w,z/2), ('z',0,4,-1,z,w/2)]:
    P,length = arm(i,j,sign)
    assert length==width and 0<width<L
    assert P[i]==(0,0) and P[j]==(width,0)
    assert all(v>=0 and 0<=u<=width+overhang for u,v in P)
    assert max(u for u,v in P)==width+overhang and overhang<L
    arms[key]=(P,length)

def letter(i, upper):
    k = abs(i)
    b = 2 if upper else 3
    if not k:
        return 'x' if upper else 'y'
    j = 0
    while k%b==0:
        k //= b
        j += 1
    if k==1:
        return ('ywz' if upper else 'xwz')[j%3]
    return 'x' if upper else 'y'

def coords(P):
    return [[round(float(u),9),round(float(v),9)] for u,v in P]

def sample(upper):
    lo, hi = -10, 10
    sign = 1 if upper else -1
    offset = 0 if upper else t
    offset -= sum(arms[letter(j,upper)][1]+L for j in range(lo,0))
    cells = []
    for i in range(lo,hi+1):
        key = letter(i,upper)
        P,width = arms[key]
        def place(Q,delta):
            return coords([(u+delta,sign*v) for u,v in Q])
        cells.append(dict(index=i,arm=key,A=place(P,offset),B=place(B,offset+width)))
        offset += width+L
    return cells

H = rotate(translate(A,0,-z),r/2,-x/2)
assert H[4]==(0,0) and H[3]==(w,0)
assert all(u<=w and v<=0 for u,v in H)
host = [B,H,[(L-u,v) for u,v in H]]
# At the 120 corner of B place d against each w side.
U = rotate([(u,-v) for u,v in H],s,-c)
V = rotate(H,-C,-S)
star = [translate(B,-B[4][0],-B[4][1]),U,V]
assert U[0]==V[0] and U[4]==V[4]==(0,0)
assert U[3]==(w*s,-w*c) and V[3]==(-w*C,-w*S)
data = dict(note="Rounded coordinates for inspection only. Exact formulas in cairo-resonant-seam.md.",
            A=coords(A), B=coords(B), host=list(map(coords,host)), star=list(map(coords,star)),
            upper=sample(True), lower=sample(False))
path = Path(__file__).resolve().parents[1]/'certificates'/'cairo-resonant-seam.json'
if __name__=="__main__":
    if sys.argv[1:]==["--write"]:
        path.write_text(json.dumps(data,indent=2)+"\n")
    assert json.loads(path.read_text())==data
    print("Cairo mixed contacts and four projections passed. Sample has",
          2*(len(data["upper"])+len(data["lower"])),"tiles.")
