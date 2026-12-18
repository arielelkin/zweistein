"""Independent integer check of the three-tile obstruction at (-7,3)."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1] / 'certificates'


def minus(a,b):
    return a[0]-b[0],a[1]-b[1]


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def walk(p):
    return zip(p,p[1:]+p[:1])


def positive_radical(h,k,n):
    """Strict sign of h + k sqrt(n), using integers only."""
    if k==0:
        return h>0
    if k>0:
        return h>=0 or k*k*n>h*h
    return h>0 and h*h>k*k*n


def main():
    row=json.loads((ROOT / 'oblique-frontier-early-period.json').read_text())['deepest']
    p=(-7,3)
    a,b,c=(tuple(map(tuple,row['pieces'][i][2])) for i in (13,18,22))
    for q,r,s in [(a,(2,-4),(0,1)),(b,(-3,0),(1,-2))]:
        i=q.index(p)
        assert minus(q[(i+1)%5],p)==r and minus(q[i-1],p)==s and det(r,s)>0
    four_point=(-36,19)
    assert all(det(minus(y,x),minus(four_point,(4*x[0],4*x[1])))>0 for x,y in walk(c))
    fits=0
    for raw in row['unit']:
        P=tuple(map(tuple,raw))
        for q in (P,tuple((x,-y) for x,y in P[::-1])):
            for i,a in enumerate(q):
                e=minus(q[(i+1)%5],a)
                f=minus(q[i-1],a)
                assert det(e,f)>0
                if dot(e,f)<0:
                    continue
                fits+=1
                n=dot(e,e)
                # With the first ray vertical, (-9,19/4) is at offset
                # (-2,7/4) from the gap apex. Pulling that offset back
                # multiplies its coordinates by [7e+8e_perp]/(4|e|).
                offset=(7*e[0]-8*e[1],7*e[1]+8*e[0])
                for x,y in walk(q):
                    v=minus(y,x)
                    assert positive_radical(det(v,offset),4*det(v,minus(a,x)),n)
    assert fits==8
    print('All eight candidate corners and blocking tile 22 contain (-9,19/4) in their interiors.')


if __name__=='__main__':
    main()
