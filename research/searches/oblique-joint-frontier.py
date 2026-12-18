"""Expand a filled joint through irregular fronts in a rational oblique grid."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
from math import gcd
import argparse
import json
import runpy

D = ((1,0),(2,1),(1,2),(0,1),(-1,2),(-2,1),
     (-1,0),(-2,-1),(-1,-2),(0,-1),(1,-2),(2,-1))
ANGLE = tuple((q + j//2, (0,1,-1)[j]) for q in range(4) for j in range(3))
ALL = (1 << 12) - 1
RAO = runpy.run_path(str(Path(__file__).with_name('convex-substitution-shapes.py')))['RAO']


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def sub(a,b):
    return a[0]-b[0], a[1]-b[1]


def mul(k,a):
    return k*a[0], k*a[1]


def cross(a,b):
    return a[0]*b[1] - a[1]*b[0]


def norm(a):
    return a[0]**2+a[1]**2


def sides(p):
    return zip(p,p[1:]+p[:1])


def area2(p):
    return sum(cross(a,b) for a,b in sides(p))


def heading(a):
    for i,d in enumerate(D):
        if not cross(a,d) and a[0]*d[0] + a[1]*d[1] > 0:
            return i
    return None


def signature(p):
    n = len(p)
    return min(tuple(norm(sub(p[(i+t*j)%n],p[(i+t*k)%n]))
                     for j in range(n) for k in range(j))
               for i in range(n) for t in (1,-1))


@cache
def corner(a,b):
    """Angle CCW from heading a to heading b, in pi/2 and arctan(1/2)."""
    q,t = sub(ANGLE[b],ANGLE[a])
    return q + 4*(a>b), t


def data(p):
    h = tuple(heading(sub(b,a)) for a,b in sides(p))
    assert None not in h
    angles = tuple(corner(h[i],(h[i-1]+6)%12) for i in range(len(h)))
    lengths = []
    for i,(a,b) in enumerate(sides(p)):
        d = D[h[i]]
        k = abs(sub(a,b)[0]//d[0]) if d[0] else abs(sub(a,b)[1])
        assert sub(b,a)==mul(k,d)
        lengths.append((0,k) if h[i]%3 else (k,0))
    return angles,tuple(lengths)


def singleton(p):
    angles,lengths = data(p)
    for typ,(aeqs,leqs) in RAO.items():
        for t in (1,-1):
            for i in range(5):
                av = tuple(angles[(i+t*j)%5] for j in range(5))
                lv = tuple(lengths[(i+t*j-(t<0))%5] for j in range(5))
                def linear(row,values):
                    return tuple(sum(c*v[k] for c,v in zip(row,values)) for k in range(2))
                if (all(linear(r,av)==(s*2//5,0) for r,s in aeqs)
                    and all(linear(r,lv)==(0,0) for r in leqs)):
                    return typ
    return None


def shape_catalogue(bound):
    """Convex pentagons and heptagons with primitive steps at most bound."""
    shapes = {}
    count = Counter()
    for n in (5,7):
        for h in combinations(range(12),n):
            if any((b-a)%12>=6 for a,b in sides(h)):
                continue
            if n==5 and len({d%6 for d in h})<5:
                count['parallel_heading_words']+=1
                continue
            u,v=map(D.__getitem__,h[:2])
            det=cross(u,v)
            if not det:
                continue
            for ls in product(range(1,bound+1),repeat=n-2):
                rem=(0,0)
                for d,k in zip(h[2:],ls):
                    rem=sub(rem,mul(k,D[d]))
                a,b=cross(rem,v),cross(u,rem)
                if a%det or b%det or not 1<=a//det<=bound or not 1<=b//det<=bound:
                    continue
                p=[(0,0)]
                for d,k in zip(h,(a//det,b//det)+ls):
                    p.append(add(p[-1],mul(k,D[d])))
                assert p.pop()==(0,0)
                X=tuple(p)
                sig=signature(X)
                shapes.setdefault(sig,X)
    retained=[]
    for sig,p in sorted(shapes.items(),key=lambda z:(len(z[1]),z[0])):
        typ=singleton(p) if len(p)==5 else None
        if typ:
            count[str(typ)]+=1
        else:
            retained.append((sig,p))
    return retained,count


def transform(p,q,hand):
    x,y = p
    if hand<0:
        y = -y
    return ((x,y),(-y,x),(-x,-y),(y,-x))[q]


def normalize(p):
    c = min(p)
    i = p.index(c)
    return tuple(sub(a,c) for a in p[i:]+p[:i])


@cache
def orientations(p):
    images = set()
    for q,h in product(range(4),(-1,1)):
        image = tuple(transform(x,q,h) for x in (p if h==1 else p[::-1]))
        images.add(normalize(image))
    return tuple(sorted(images))


def hull(p):
    p = sorted(set(p))
    def chain(pts):
        c=[]
        for v in pts:
            while len(c)>1 and cross(sub(c[-1],c[-2]),sub(v,c[-1]))<=0:
                c.pop()
            c.append(v)
        return c[:-1]
    return tuple(chain(p)+chain(reversed(p)))


def shift(p,d):
    return tuple(add(a,d) for a in p)


def native_joints(A,B):
    seen=set()
    for Q in orientations(B):
        for a,b in sides(A):
            for c,d in sides(Q):
                ab,dc=sub(b,a),sub(c,d)
                if cross(ab,dc) or heading(ab)!=heading(dc):
                    continue
                for origin,anchor in ((a,d),(b,c)):
                    image=shift(Q,sub(origin,anchor))
                    key=origin,image
                    if key not in seen:
                        seen.add(key)
                        yield origin,image,ab==dc


def periodic_dimer(A,B,joints):
    for _,Q,_ in joints:
        H = hull(A+Q)
        n = len(H)
        if n not in (4,6) or area2(H)!=area2(A)+area2(B):
            continue
        total = add(H[0],H[n//2])
        if all(add(H[i],H[i+n//2])==total for i in range(n//2)):
            return H
    return None


@cache
def attainable(angles):
    """Superset of sums of up to eight native angles from 0 to a full turn."""
    reachable = {(0,0)}
    for _ in range(8):
        reachable |= {add(a,b) for a in angles for b in reachable
                      if add(a,b)[0]<=6 and abs(add(a,b)[1])<=16}
    return frozenset(reachable)


def sector(start,stop):
    n = (stop-start)%12
    return sum(1<<((start+i)%12) for i in range(n))


@cache
def gaps(mask):
    return tuple((start,stop,start_length) for start in range(12)
                 if not mask>>start&1 and mask>>((start-1)%12)&1
                 for start_length in range(1,12)
                 if mask>>(stop:=(start+start_length)%12)&1
                 and not mask&sector(start,stop))


def projections(p):
    return tuple((min(vals),max(vals)) for d in D[:6]
                 for vals in [tuple(cross(d,a) for a in p)])


@cache
def tile(p):
    h = tuple(heading(sub(b,a)) for a,b in sides(p))
    masks=tuple(sector(h[i],(h[i-1]+6)%12) for i in range(len(p)))
    return p,h,masks,projections(p)


def miss(A,B):
    return any(a>=d or c>=b for (a,b),(c,d) in zip(A,B))


def side_sector(p,where):
    verts,h,_,bounds = where
    ps = tuple(cross(d,p) for d in D[:6])
    if any(not a<=x<=b for x,(a,b) in zip(ps,bounds)):
        return 0
    for a,d in zip(verts,h):
        if cross(D[d],sub(p,a))==0:
            return sector(d,(d+6)%12)
    return 0


@cache
def images(A,B):
    result=defaultdict(set)
    for s,P in enumerate((A,B)):
        for p in orientations(P):
            _,hs,masks,_=tile(p)
            for i,h in enumerate(hs):
                if h is None:
                    continue
                q=shift(p[i:]+p[:i],mul(-1,p[i]))
                result[h].add((s,masks[i],q))
    return {h:tuple(sorted(results)) for h,results in result.items()}


def expand(A,B,seed,quota,cap,probe=None):
    """Fill the closest proper gap, retaining one nested prefix up to quota."""
    anchor,Q,_=seed
    A=shift(A,mul(-1,anchor))
    Q=shift(Q,mul(-1,anchor))
    support = attainable(tuple(sorted(set(data(A)[0]+data(B)[0]))))
    choices=images(A,B)
    placed=[]
    counts=Counter()
    best=[]
    def insert(s,image,points,level):
        verts,_,masks,bounds=image
        assert all(miss(bounds,other[3]) for _,_,other in placed)
        update=points.copy()
        for p,m in zip(verts,masks):
            mask=update.get(p)
            if mask is None:
                mask=0
                for _,_,other in placed:
                    mask|=side_sector(p,other)
            assert not (mask&m)
            update[p]=mask|m
        for p,mask in points.items():
            if p not in verts and mask!=ALL:
                covered=side_sector(p,image)
                assert not (mask&covered)
                update[p]|=covered
        placed.append((s,level,image))
        return update
    points=insert(0,tile(A),{},0)
    points=insert(1,tile(Q),points,0)

    def census(points):
        return sorted((norm(p),length,p,start,stop)
                      for p,mask in points.items() for start,stop,length in gaps(mask))

    def visit(points,inherited):
        nonlocal best
        counts['nodes']+=1
        if len(placed)>len(best):
            best=list(placed)
            if probe is not None and probe(best):
                return True
        if len(placed)>=quota or counts['nodes']>=cap:
            return True
        available=census(points)
        proper=[row for row in available if row[1]<6]
        if any(corner(start,stop) not in support for _,_,_,start,stop in proper):
            counts['forced_angular_failure']+=1
            return False
        if not proper:
            counts['new_front']+=1
        radius,_,p,start,stop=(proper or available)[0]
        level=max(inherited,radius)
        mask=sector(start,stop)
        for s,m,q in choices.get(start,()):
            if m&mask!=m:
                continue
            option=tile(shift(q,p))
            if any(not miss(option[3],other[3]) for _,_,other in placed):
                counts['overlap']+=1
                continue
            new=insert(s,option,points,level)
            if visit(new,level):
                return True
            placed.pop()
        return False
    visit(points,0)
    return best,counts


def parameters(A,B):
    angles = tuple(sorted(set(data(A)[0]+data(B)[0])))
    # Full/half stars can contain at most thirteen corners of size >= arctan(1/2).
    stars={(0,0)}
    for _ in range(13):
        stars |= {add(a,b) for a in angles for b in stars
                  if add(a,b)[0]<=7}
    return all(sub((4,0),x) in stars or sub((2,0),x) in stars for x in angles)


def period_attack(patch):
    groups=defaultdict(list)
    cells=[]
    for species,_,(P,*_) in patch:
        a=min(P)
        n=len(P)
        center=(sum(x for x,_ in P),sum(y for _,y in P))
        groups[species,normalize(P)].append(a)
        cells.append((species,P,center,n))
    supports=Counter(sub(b,a) for group in groups.values()
                     for a,b in combinations(sorted(group),2))
    vectors=tuple(v for v,_ in sorted(supports.items(),key=lambda z:(-z[1],norm(z[0]),z[0]))[:12])
    for u,v in combinations(vectors,2):
        det=cross(u,v)
        if not det:
            continue
        if det<0:
            u,v=v,u
            det=-det
        if 2*det % gcd(*(area2(P) for _,P,_,_ in cells)):
            continue
        for x,y in product(range(-4,5),repeat=2):
            c=(x,y)
            reps=[]
            for k,P,center,n in cells:
                delta=sub(center,mul(n,c))
                if 0<=cross(delta,v)<n*det and 0<=cross(u,delta)<n*det:
                    reps.append((k,P))
            if sum(area2(P) for _,P in reps)!=2*det:
                continue
            bounds=[projections(P) for _,P in reps]
            pts=[a for _,P in reps for a in P]
            w=max(cross(a,v) for a in pts)-min(cross(a,v) for a in pts)
            h=max(cross(u,a) for a in pts)-min(cross(u,a) for a in pts)
            if all(miss(bounds[i],projections(shift(Q,add(mul(m,u),mul(n,v)))))
                   for m,n in product(range(-(w//det),w//det+1),range(-(h//det),h//det+1))
                   for i in range(len(reps)) for j,(_,Q) in enumerate(reps)
                   if (m,n)!=(0,0) or i!=j):
                return dict(origin=c,vectors=[u,v],area=det,tiles=reps,
                            repeated_displacements=supports.most_common(12))
    return None


def sweep(bound,budget,quota,cap):
    shapes,skip=shape_catalogue(bound)
    results=[]
    counts=Counter()
    ns=sum(len(p)==5 for _,p in shapes)
    best={}
    for i,(_,A) in enumerate(shapes[:ns]):
        for j in range(i+1,len(shapes)):
            _,B=shapes[j]
            if not parameters(A,B):
                counts['star_reject']+=1
                continue
            joints=list(native_joints(A,B))
            if not joints:
                counts['joint_reject']+=1
                continue
            if periodic_dimer(A,B,joints):
                counts['periodic_dimer']+=1
                continue
            counts['pairs_after_filters']+=1
            if counts['pairs_attempted']>=budget:
                continue
            counts['pairs_attempted']+=1
            for seed in joints:
                counts['joints_attempted']+=1
                patch,branches=expand(A,B,seed,quota,cap)
                counts.update(branches)
                n=len(patch)
                counts[f'depth_{n}']+=1
                if n>=8 and (n>best.get('depth',0) or (n==quota and len(results)<4)):
                    item=dict(pair=[i,j], unit=[A,B], joint=seed, depth=n,
                              pieces=[[s,level,p] for s,level,(p,*_) in patch])
                    best=item
                    if len(results)<4:
                        results.append(item)
                    else:
                        results[-1]=item
                if n==quota:
                    break
    period=period_attack([(s,l,tile(p)) for s,l,p in best['pieces']]) if best else None
    return dict(bound=bound,budget=budget,quota=quota,cap=cap,
                catalogue=[ns,len(shapes)-ns],singleton=skip,counts=counts,
                best=best,samples=results,period=period)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound',type=int,default=2)
    parser.add_argument('--budget',type=int,default=1000)
    parser.add_argument('--quota',type=int,default=80)
    parser.add_argument('--cap',type=int,default=150)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    data=sweep(args.bound,args.budget,args.quota,args.cap)
    print({k:v for k,v in data.items() if k not in ('best','samples','period')},flush=True)
    print('best:',data['best'].get('pair'),data['best'].get('depth'),flush=True)
    print('period:',None if not data['period'] else (data['period']['vectors'],len(data['period']['tiles'])),flush=True)
    blob=json.dumps(data,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        certificate=Path(__file__).resolve().parents[1]/'certificates'/'oblique-joint-frontier.json'
        assert certificate.read_text()==blob
