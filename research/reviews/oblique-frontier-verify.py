"""Independent rational clipping checks for the oblique-frontier evidence."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]/'certificates'


def poly(vertices):
    return tuple(tuple(p) for p in vertices)


def diff(a,b):
    return a[0]-b[0], a[1]-b[1]


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def edges(p):
    return zip(p,p[1:]+p[:1])


def measure(p):
    return sum(det(a,b) for a,b in edges(p))


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def congruent(p,q):
    if len(p)!=len(q):
        return False
    pairs=tuple(combinations(range(len(p)),2))
    distances=tuple(dot(diff(p[i],p[j]),diff(p[i],p[j])) for i,j in pairs)
    for t,a in product((-1,1),range(len(q))):
        r=q[a:]+q[:a]
        if t<0:
            r=r[::-1]
        if distances==tuple(dot(diff(r[i],r[j]),diff(r[i],r[j])) for i,j in pairs):
            return True
    return False


def strict_convex(p):
    return all(det(diff(b,a),diff(c,a))>0
               for a,b in edges(p) for c in p if c not in (a,b))


def overlap(p,q):
    for a,b in edges(q):
        s=diff(b,a)
        nxt=[]
        for x,y in edges(p):
            d,e=det(s,diff(x,a)),det(s,diff(y,a))
            if d>=0:
                nxt.append(x)
            if d*e<0:
                k=Fraction(d,d-e)
                nxt.append(tuple(u+k*(v-u) for u,v in zip(x,y)))
        p=tuple(nxt)
    return measure(p)


def degree_profile(tiles):
    pts=set(p for P in tiles for p in P)
    fringe=Counter()
    for P in tiles:
        for a,b in edges(P):
            d=diff(b,a)
            line=sorted(((dot(diff(x,a),d),x) for x in pts
                         if det(diff(x,a),d)==0 and 0<=dot(diff(x,a),d)<=dot(d,d)))
            for (_,x),(_,y) in zip(line,line[1:]):
                f=(y,x)
                if f in fringe:
                    del fringe[f]
                else:
                    assert (x,y) not in fringe
                    fringe[x,y]=1
    incoming=defaultdict(list)
    outgoing=defaultdict(list)
    for a,b in fringe:
        outgoing[a].append(b)
        incoming[b].append(a)
    return len(fringe),sum(det(diff(p,incoming[p][0]),diff(outgoing[p][0],p))<0
                           for p in incoming if len(incoming[p])==len(outgoing[p])==1)


def radius(tiles):
    r=1
    while True:
        square=((-r,-r),(r,-r),(r,r),(-r,r))
        if sum(overlap(p,square) for p in tiles)!=measure(square):
            return r-1
        r+=1


def check_patch(sample):
    A,B = tuple(map(poly,sample['unit']))
    assert all(map(strict_convex,(A,B))) and not congruent(A,B)
    tiles=[]
    species=Counter()
    levels=[]
    for s,l,p in sample['pieces']:
        P=poly(p)
        assert strict_convex(P) and congruent(P,(A,B)[s])
        assert all(overlap(P,Q)==0 for Q in tiles)
        tiles.append(P)
        species[s]+=1
        levels.append(l)
    assert levels==sorted(levels)
    sizes=sorted({n for n in (2,8,16,24,40,len(tiles)) if n<=len(tiles)})
    return species,[(n,levels[n-1],radius(tiles[:n]),*degree_profile(tiles[:n])) for n in sizes]


def check_period(witness,unit):
    A,B = tuple(map(poly,unit))
    u,v = witness['vectors']
    D=det(u,v)
    assert D==witness['area']>0
    tiles=[]
    for s,p in witness['tiles']:
        P=poly(p)
        assert strict_convex(P) and congruent(P,(A,B)[s])
        tiles.append(P)
    assert sum(map(measure,tiles))==2*D
    for i,P in enumerate(tiles):
        for j,Q in enumerate(tiles):
            differences=[diff(p,q) for p in P for q in Q]
            hx=[det(r,v) for r in differences]
            hy=[det(u,r) for r in differences]
            for m,n in product(range(-(-min(hx)//D),max(hx)//D+1),
                               range(-(-min(hy)//D),max(hy)//D+1)):
                if m==n==0 and i==j:
                    continue
                a,b=(m*u[0]+n*v[0],m*u[1]+n*v[1])
                R=tuple((x+a,y+b) for x,y in Q)
                assert overlap(P,R)==0
    return len(tiles),D


def main():
    base=json.loads((ROOT/'oblique-joint-frontier.json').read_text())
    for sample in base['samples']:
        print(sample['pair'],check_patch(sample))
    print('period',check_period(base['period'],base['best']['unit']))
    early_path=ROOT/'oblique-frontier-early-period.json'
    if early_path.exists():
        early=json.loads(early_path.read_text())
        print('early deepest',early['deepest']['pair'],check_patch(early['deepest']))
        for row in early['periods']:
            check_patch(row)
            print('early period',row['pair'],check_period(row['witness'],row['unit']))


if __name__=='__main__':
    main()
