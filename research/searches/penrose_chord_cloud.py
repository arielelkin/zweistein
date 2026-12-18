"""Empty convex polygons with arbitrary chords in Penrose point sets."""
import sys
import json
from pathlib import Path
from functools import cache, cmp_to_key, lru_cache
from collections import Counter, defaultdict
from itertools import product

source = Path(__file__).with_name('penrose-branch-edge-fusion-2026-11-21.py')
exec(source.read_text().split('def sector_tail', 1)[0])
sign = cache(sign)

def sub(a,b):
    return tuple(i-j for i,j in zip(a,b))

@cache
def real(z):
    a,b,c,d = (int(t) for t in (8*z).vector())
    assert 8*z == a+b*w+c*w**2+d*w**3
    # Cartesian (X, sin(36)Y) with X,Y in Z[phi], scaled by 16.
    return (2*a-c+d,b+c-d,2*b,2*c+2*d)

@cache
def sgn(a,b):
    # Sign of 2a+b + b sqrt(5)
    u=2*a+b
    if u*b>=0:
        return (u+b>0)-(u+b<0)
    return (1 if u>0 else -1)*(1 if u*u>5*b*b else -1)

@lru_cache(maxsize=300000)
def det(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return sgn(a*g+b*h-c*e-d*f,a*h+b*g+b*h-c*f-d*e-d*f)

@cache
def sq(u):
    # 4 times norm squared, as 4 sin(36)^2=3-phi
    a,b,c,d=u
    x,y=c*c+d*d,2*c*d+d*d
    return (4*(a*a+b*b)+3*x-y,4*(2*a*b+b*b)-x+2*y)

O=(0,0,0,0)

def cmp(u,v):
    def half(u):
        s=sgn(*u[2:])
        return s<0 or (s==0 and sgn(*u[:2])<0)
    return int(half(u))-int(half(v)) if half(u)!=half(v) else -det(u,v)

def canonical(points):
    """Minimum ordered list under rotations and reflections from D10."""
    return min(tuple(sorted(real(y*r) for y in pts)) for pts in
               (points,[z.conjugate() for z in points]) for r in turns)

turns=[w**i for i in range(10)]

@lru_cache(maxsize=50000)
def key(poly):
    n=len(poly)
    def words(t):
        values=tuple((sq(sub(x,t[(k+1)%n])),sq(sub(x,t[(k+2)%n]))) for k,x in enumerate(t))
        return min(values[i:]+values[:i] for i in range(n))
    return min(words(poly),words(poly[::-1]))

def polygons(pts,weight,diam):
    """All allowed sector polygons anchored on a vertex or flat edge at O."""
    pts=sorted(pts,key=cmp_to_key(cmp))
    n=len(pts)
    v=range(n)
    diff=[[sub(p,q) for q in pts] for p in pts]
    close=[]
    for row in diff:
        def ok(u):
            x,y=sq(u)
            return sgn(x*weight-diam*1024,y*weight)<=0
        close.append([ok(u) for u in row])
    rays=[]
    ray=[]
    for i,p in enumerate(pts):
        if not i or cmp(pts[i-1],p):
            rays.append([])
        ray.append(len(rays)-1)
        rays[-1].append(i)
    inside=[[det(a,b)>0 for b in pts] for a in pts]
    visible=[not any(sgn(*(x-y for x,y in zip(sq(pts[j]),sq(pts[i]))))<0
                     for j in rays[ray[i]]) for i in v]
    arcs=[[] for i in v]
    for i,j in product(v,v):
        if not (inside[i][j] and close[i][j]):
            continue
        if not any(inside[i][k] and inside[k][j] and det(diff[j][i],diff[k][i])>0 for k in v):
            arcs[i].append(j)
    def grow(chain):
        i=chain[0]
        j=chain[-1]
        if len(chain)>=4:
            yield chain,False
        if len(chain)>1 and not visible[j]:
            return
        for k in arcs[j]:
            if len(chain)>1 and det(diff[j][chain[-2]],diff[k][j])<=0:
                continue
            if not all(close[x][k] for x in chain):
                continue
            if inside[i][k]:
                yield from grow(chain+(k,))
            elif len(chain)>=4 and det(pts[i],pts[k])==0:
                yield chain+(k,),True
    for i in v:
        for indices,flat in grow((i,)):
            poly=tuple(pts[j] for j in indices)
            if not flat:
                poly=(O,)+poly
            yield poly,ray[i],ray[indices[-1]],len(rays),flat

def board():
    stars=defaultdict(list)
    cloud={}
    for i,poly in enumerate(rhombs):
        for j,q in enumerate(poly):
            stars[q].append(turns.index((poly[j-1]-q)/(poly[(j+1)%4]-q)))
            cloud[(q+poly[j-1])/2]=9
        cloud[sum(poly)/4]=7+rh[i][0]
    types=sorted(set(tuple(sorted(t)) for t in stars.values() if sum(t)==10))
    assert len(types)==7
    for p,t in stars.items():
        if sign(norm(p)-81)<=0:
            assert sum(t)==10
            cloud[p]=types.index(tuple(sorted(t)))
    cloud={p:t for p,t in cloud.items() if sign(norm(p)-81)<=0}
    assert all(cloud.get(r*p)==t for p,t in cloud.items() for r in turns[::2])
    roots=[p for p in cloud if sign(norm(p)-25)<=0 and
           real(p)==min(real(r*p) for r in turns[::2])]
    roots.sort(key=lambda p:(cloud[p],real(p)))
    labels=Counter(cloud.values())
    fields={}
    for p in roots:
        near=[]
        for q in cloud:
            if p==q:
                continue
            d=real(q-p)
            a,b=sq(d)
            if sgn(a-16*1024,b)<=0:
                near.append((cloud[q],q-p,a,b))
        fields[p]=near
    return roots,fields,cloud,labels,types

def star(n,arcs):
    """Use at least one actual corner. A directed cycle must wind once."""
    out=defaultdict(list)
    for a,b,flat in arcs:
        out[a].append((b,(b-a)%n))
    for a,b,flat in arcs:
        if flat:
            continue
        reachable={0}
        for delta in range(1+(a-b)%n):
            if delta in reachable:
                if delta==(a-b)%n:
                    return True
                reachable.update(delta+length for _,length in out[(b+delta)%n])
    return False

def run(mask,rows):
    roots,fields,cloud,labels,types=rows
    selected=[p for p in roots if mask>>cloud[p]&1]
    weight=sum(n for t,n in labels.items() if mask>>t&1)
    diam=min(12*sum(labels[j] for j in range(7)),16*weight)
    assert selected
    selected.sort(key=real)
    masks=defaultdict(int)
    examples={}
    sectors=[]
    bits=0
    stats=[0,0]
    bysite={}
    for p in selected:
        near=[z for t,z,a,b in fields[p] if mask>>t&1 and sgn(a*weight-1024*diam,b*weight)<=0]
        coords=canonical(near)
        if coords in bysite:
            continue
        bysite[coords]=p
        wedge=defaultdict(set)
        size=1
        for poly,a,b,n,flat in polygons(coords,weight,diam):
            size=n
            stats[flat]+=1
            shape=key(poly)
            examples.setdefault(shape,poly)
            wedge[shape].add((a,b,flat))
            interval = (1<<b)-(1<<a) if b>a else (1<<n)-(1<<a)+(1<<b)-1
            masks[shape]|=interval<<bits
        sectors.append((size,wedge))
        bits+=size
        if mask!=127 and len(bysite)==3:
            compatible,survivors=solve(bits,masks,sectors,examples)
            if not survivors:
                break
    compatible,survivors=solve(bits,masks,sectors,examples)
    return dict(mask=mask,diam2=[diam,weight],roots=len(selected),sites=len(bysite),
                sectors=stats,shapes=len(masks),compatible=compatible,survivors=survivors)

def solve(bits,masks,sectors,examples):
    total=(1<<bits)-1
    order=sorted(masks,key=lambda s:-masks[s].bit_count())
    survivors=[]
    compatible=0
    for i,a in enumerate(order):
        lack=total^masks[a]
        count=lack.bit_count()
        for b in order[i:]:
            if masks[b].bit_count()<count:
                break
            if lack&masks[b]!=lack:
                continue
            compatible+=1
            if all(star(n,wedge[a]|wedge[b]) for n,wedge in sectors):
                survivors.append([examples[a],examples[b]])
    return compatible,survivors

if __name__=='__main__':
    rows=board()
    results=[]
    for mask in range(1,1024):
        result=run(mask,rows)
        assert not result['survivors'],result
        results.append(result)
    path=Path('research/certificates/penrose-chord-cloud.json')
    data=json.dumps(dict(stars=rows[-1],labels=rows[-2],tests=results),separators=(',',':'))+'\n'
    if '--write' in sys.argv:
        path.write_text(data)
    else:
        assert data==path.read_text()
    for k in ('sites','shapes','compatible'):
        print(k,sum(d[k] for d in results))
    print('sector polygons',sum(sum(d['sectors']) for d in results))
    print('domains reaching angular cover',sum(d['compatible']>0 for d in results))
