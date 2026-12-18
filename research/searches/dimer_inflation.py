"""Nonconvex two-piece parents in the 30 degree triangular grid."""
import runpy
from pathlib import Path
from itertools import product, combinations
from functools import cache
from collections import Counter, defaultdict
import json

source = runpy.run_path(str(Path(__file__).with_name('convex-substitution-shapes.py')))
source['core'].configure(6)

# Coordinates (u,v) mean u + exp(i pi/3) v.
D = ((1,0),(1,1),(0,1),(-1,2),(-1,1),(-2,1),
     (-1,0),(-1,-1),(0,-1),(1,-2),(1,-1),(2,-1))

def plus(p,q):
    return p[0]+q[0],p[1]+q[1]

def minus(p,q):
    return p[0]-q[0],p[1]-q[1]

def mul(p,k):
    return p[0]*k,p[1]*k

def cross(p,q):
    return p[0]*q[1]-p[1]*q[0]

def rotate(p):
    u,v=p
    return -v,u+v

def reflect(p):
    u,v=p
    return u+v,-v

def signature(w,L):
    n=len(w)
    return min(tuple((w[(j+i*t)%n],L[(j+i*t-(t<0))%n]) for i in range(n))
               for t in (1,-1) for j in range(n))

def generate(n,bound,stats):
    seen=set()
    for w in source['cyclic_words'](n,6*(n-2),5):
        if n==5 and source['adjacent_supplementary'](w,6):
            continue
        for parity in (0,1):
            ds=[parity]
            for a in w[1:]:
                ds.append((ds[-1]+6-a)%12)
            u,v=map(D.__getitem__,ds[:2])
            det=cross(u,v)
            for ls in product(range(1,bound+1),repeat=n-2):
                r=(0,0)
                for d,l in zip(ds[2:],ls):
                    r=minus(r,mul(D[d],l))
                a,b=cross(r,v),cross(u,r)
                if a%det or b%det or not 1<=a//det<=bound or not 1<=b//det<=bound:
                    continue
                steps=(a//det,b//det)+ls
                L=tuple((0,s) if d%2 else (s,0) for d,s in zip(ds,steps))
                key=signature(w,L)
                if key in seen: continue
                seen.add(key)
                stats['shapes']+=1
                tag=source['pentagon_tiles_alone' if n==5 else 'hexagon_tiles_alone'](w,L)
                if tag:
                    stats['deprioritized']+=1
                    continue
                p=[(0,0)]
                for d,s in zip(ds,steps):
                    p.append(plus(p[-1],mul(D[d],s)))
                assert p.pop()==(0,0)
                yield tuple(p),w,tuple(ds),steps

def corners(X):
    p,w,d,s=X
    n=len(p)
    for i in range(n):
        for t in (1,-1):
            j=i if t==1 else (i-1)%n
            yield w[i],s[j]**2*(1+2*(d[j]%2)),2*((i+t)%n)+(t==1)

def masks(bits):
    while bits:
        bit=bits&-bits
        yield bit.bit_length()-1
        bits-=bit

@cache
def reach(values):
    possible=1
    for _ in range(12):
        for k in values:
            possible|=possible<<k
        possible &= 8191
    return tuple(bool(possible & 1<<v) for v in range(13))

def prune(A,B):
    ns=len(A[0])*2
    table=list(corners(A))+[(a,l,j+ns) for a,l,j in corners(B)]
    angle,L,far=zip(*table)
    n=len(angle)
    v=range(n)
    # Node i traverses a corner from edge i^1 to i.  Edge between
    # i and j^1 runs from this vertex to far[i] and far[j^1].
    poss=reach(tuple(sorted(set(angle))))
    out=[sum(1<<j for j in v if poss[12-angle[i]-angle[j]]
             and (poss[12-angle[far[i]]-angle[far[j^1]]] if L[i]==L[j^1]
                  else poss[6-angle[far[i] if L[i]<L[j^1] else far[j^1]]]))
         for i in v]
    bits=[1<<i for i in v]
    while True:
        # Gaps from the current node, by weight strictly after that node
        links=[tuple(masks(row)) for row in out]
        paths=[[0]*13 for _ in v]
        for i in v:
            paths[i][0]=bits[i]
        for k in range(min(angle),13):
            for i in v:
                z=0
                for j in links[i]:
                    if angle[j]<=k:
                        z |= paths[j][k-angle[j]]
                paths[i][k]=z
        # half[i] is set of final nodes of chains starting at i of weight 6
        half=[paths[i][6-angle[i]] for i in v]
        for i in v:
            if not (paths[i][12]&bits[i] or any(
                    paths[i][k] and paths[i^1][6-angle[i]-k]
                    for k in range(7-angle[i]))):
                return 'no-star',None
        updated=[0]*n
        for i in v:
            for j in links[i]:
                a,b=far[i],far[j^1]
                if L[i]==L[j^1]:
                    if not out[b]&bits[a^1]: continue
                elif not half[(a if L[i]<L[j^1] else b)^1]: continue
                if paths[j][12-angle[j]]&bits[i] or any(
                        paths[i^1][k] and paths[j][6-angle[i]-angle[j]-k]
                        for k in range(7-angle[i]-angle[j])):
                    updated[i]|=bits[j]
        if updated==out: break
        out=updated
    # boundary chains, successor by continuing over the last side
    follow=[sum(bits[far[j]^1] for j in masks(half[i])) for i in v]
    live=(1<<n)-1
    while live:
        nxt=sum(bits[i] for i in v if follow[i]&live)
        if live==nxt: break
        live=nxt
    if not live:
        return 'no-line',None
    forced=[]
    for i in range(ns):
        if not half[i^1] and out[i] and out[i]&(out[i]-1)==0:
            j=out[i].bit_length()-1
            if j>=ns and not half[j] and out[j^1]==bits[i^1]:
                forced.append((i,(j^1)-ns))
    if not forced:
        return 'ambiguous',(live,out,half)
    return 'forced',(live,out,half,forced)

def catalogue(bound=4):
    stats=Counter()
    P=list(generate(5,bound,stats))
    H=list(generate(6,bound,stats))
    return P+H,len(P),stats

def screen(shapes,m):
    for i in range(m):
        for j in range(i+1,len(shapes)):
            tag,record=prune(shapes[i],shapes[j])
            yield i,j,tag,record

# Sign-preserving Pell projection, see report.
P,Q=1,0
for _ in range(10):
    P,Q=2*P+3*Q,P+2*Q
assert P**2-3*Q**2==1 and P>100000
core=source['core']
def ray(d,k):
    val=(0,k) if d%2 else (k,0)
    return tuple(P*a+3*Q*b for a,b in
                 (core.zmul(val,core.S[(d-j)%12]) for j in range(6)))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def neg(a):
    return tuple(-x for x in a)
def spin(p,h):
    return tuple((p+neg(p))[(j-h)%12] for j in range(6))
def sectors(d,a):
    return ((1<<a)-1)<<d&4095 | ((1<<a)-1)>>(12-d)
@cache
def gaps(mask):
    return tuple((m,s) for s,m in core.runs(mask) if m<6)
O=(0,)*6

@cache
def images(X,heading):
    pts,w,d,steps=X
    n=len(pts)
    result=[]
    for i in range(n):
        for t in (-1,1):
            # incoming arm i^1 (as a corner node), CCW from that arm
            nd=heading
            q=O
            verts=[]
            for h in range(n):
                j=(i+h*t)%n
                edge=j if t==1 else (j-1)%n
                verts.append((q,sectors(nd,w[j]),nd))
                shift=nd-d[edge]
                v=spin(ray(d[edge],steps[edge]),shift)
                q=add(q,v)
                nd=(nd+6-w[(j+t)%n])%12
            assert q==O
            pts0=[q for q,_,_ in verts]
            lo=tuple(map(min,zip(*pts0)))
            hi=tuple(map(max,zip(*pts0)))
            result.append((w[i],tuple(verts),lo,hi))
    return tuple(result)

def separate(lo,hi,low,high):
    for i in range(6):
        if lo[i]>=high[i] or low[i]>=hi[i]: return True
    return False

def side(p,lo,hi,verts):
    if any(p[i]<lo[i] or p[i]>hi[i] for i in range(6)): return 0
    for q,b,h in verts:
        if p[h%6]==q[h%6]:
            return sectors(h,6)
    return 0

def wedge(A,B,record,alpha=6,depth=14,cap=150,body=None,hard=False):
    live,out,half=record[:3]
    starts={}
    ns=2*len(A[0])
    def slot(i,k):
        off=ns if i>=ns else 0
        n=2*len(B[0]) if off else ns
        return off+(i-off+(-2 if i%2==0 else 2)*k)%n
    feasible=reach(tuple(sorted(set(A[1]+B[1]))))
    cat={}
    placed=[]
    nodes=0
    best=[]
    def options(m,p,h):
        if h not in cat:
            cat[h]=images(A,h)+images(B,h)
        for i,(w,vs,l0,h0) in enumerate(cat[h]):
            if w>m or not feasible[m-w] or (p,h) in starts and not (out[starts[p,h]]>>i&1):
                continue
            lo=add(l0,p)
            if not body and lo[0]<0: continue
            hi=add(h0,p)
            if alpha<6 and hi[alpha]>0: continue
            if any(not separate(lo,hi,L,H) for _,_,L,H in placed): continue
            verts=tuple((add(q,p),b,d) for q,b,d in vs)
            if body and not fits(verts,body,lo,hi): continue
            yield i,verts,lo,hi

    def visit(points):
        nonlocal nodes,best
        nodes+=1
        if len(placed)>len(best):
            best=placed.copy()
        if len(placed)>=depth or nodes>=cap: return True
        if not points:
            m,p,h=alpha,O,0
        else:
            m=7
            least=100
            for q,mask in points.items():
                for a,d in gaps(mask):
                    if not feasible[a]: return False
                    if hard:
                        hits=0
                        for _ in options(a,q,d):
                            hits+=1
                            if hits>=least: break
                        if not hits: return False
                        if hits<least:
                            least=hits
                            m,p,h=a,q,d
                    elif a<m:
                        m,p,h=a,q,d
            if m==7:
                assert body and all(mask==4095 for mask in points.values())
                return True
        for i,verts,lo,hi in options(m,p,h):
            if not points and alpha==6 and not live>>i&1: continue
            pts=points.copy()
            edge_keys=[]
            for k,(q,b,d) in enumerate(verts):
                if q not in pts:
                    mask=exterior(q,body) if body else (4032 if q[0]==0 else 0)
                    if alpha<6 and q[alpha]==0:
                        mask|=sectors(alpha,6)
                    for _,z,L,H in placed:
                        mask|=side(q,L,H,z)
                    pts[q]=mask
                assert not pts[q]&b
                pts[q]|=b
                v=slot(i,k)
                a=(A[1]+B[1])[v//2]
                key=q,(d+a)%12
                assert key not in starts
                starts[key]=v
                edge_keys.append(key)
            for q,mask in points.items():
                if mask==4095 or any(q==x for x,_,_ in verts): continue
                b=side(q,lo,hi,verts)
                assert not mask&b
                pts[q]|=b
            placed.append((i,verts,lo,hi))
            if visit(pts): return True
            placed.pop()
            for key in edge_keys: del starts[key]
        return False
    initial={p:exterior(p,body) for zone in body for p,_,_ in zone} if body else {}
    hit=visit(initial)
    if body and hit and nodes<cap and len(best)<depth: return 'cover',nodes,placed
    return ('depth' if len(best)==depth else 'cap' if hit else 'dead'),nodes,best

def joints(A,B,record):
    ns=len(A[0])*2
    table=list(corners(A))+[(a,l,j+ns) for a,l,j in corners(B)]
    angle,L,far=zip(*table)
    out=record[1]
    for i in range(ns):
        for j in masks(out[i]):
            if j<ns: continue
            b=j^1
            r,s=far[i],far[b]
            near=angle[i]+angle[b]
            far_angle=angle[r]+angle[s] if L[i]==L[b] else 7
            if max(near,far_angle)<=6: continue
            buried={i//2,b//2}
            if L[i]<=L[b]: buried.add(r//2)
            if L[i]>=L[b]: buried.add(s//2)
            exposed=set(a for k,a in enumerate(A[1]+B[1]) if k not in buried)
            exposed.update(a for a in (near,far_angle) if a<6)
            yield (i,b-ns),tuple(sorted(exposed)),L[i]==L[b]

def grow(A,B,record,depth=14,cap=150,hard=False):
    J=list(joints(A,B,record))
    counts=[len(J),sum(row[2] for row in J)]
    history=[]
    best=[]
    for a in [6,1,2,3,4,5]:
        if not J: break
        if a<6 and not any(a in r[1] for r in J): continue
        status,k,z=wedge(A,B,record,a,depth,cap,hard=hard)
        if len(z)>len(best): best=z
        if status=='dead': J=[row for row in J if a<6 and a not in row[1]]
        history.append((a,status,k,len(z),len(J)))
    return counts,history,J,best

def scale(p,N):
    if N==3: return add(spin(p,1),spin(p,-1))
    k={1:1,4:2,9:3,16:4}[N]
    return tuple(k*t for t in p)

def parent_body(A,B,joint,N):
    i,b=joint
    lower=images(A,12-A[1][i//2])[i][1]
    upper=images(B,0)[b^1][1]
    assert lower[-1][2]==6 and upper[0][2]==0
    return tuple(tuple((scale(q,N),m,h) for q,m,h in verts)
                 for verts in (lower,upper))

def inside(p,zone):
    for q,_,h in zone:
        if h<6:
            if p[h]<q[h]: return False
        elif p[h-6]>q[h-6]: return False
    return True

def exterior(p,body):
    cover=0
    for zone in body:
        if not inside(p,zone): continue
        for q,m,h in zone:
            if q==p:
                cover|=m
                break
        else:
            for q,m,h in zone:
                if p[h%6]==q[h%6]:
                    cover|=sectors(h,6)
                    break
            else:
                return 0
    assert cover
    return 4095^cover

def fits(verts,body,lo,hi):
    lower,upper=body
    if lo[0]>=0: return all(inside(p,upper) for p,_,_ in verts)
    if hi[0]<=0: return all(inside(p,lower) for p,_,_ in verts)
    cut=max((lower[-1][0],upper[1][0]),key=lambda p:p[3])
    for i,(p,_,d) in enumerate(verts):
        if p[0]<=0 and not inside(p,lower): return False
        if p[0]>=0 and not inside(p,upper): return False
        if p[0]*verts[(i+1)%len(verts)][0][0]<0:
            h=d%6
            assert h!=0
            if not cut[h]<=p[h]<=0: return False
    return True

def balanced(body):
    total=[0]*6
    for verts in body:
        for i,(p,_,d) in enumerate(verts):
            # coordinate on axis perpendicular to ray (direction index d+3)
            h=(d+3)%6
            total[h]+=verts[(i+1)%len(verts)][0][h]-p[h]
    return not any(total)

def rect(k):
    return (((0,0),(k,0),(k-1,2),(-1,2)),(3,3,3,3),(0,3,6,9),(k,1,k,1))

def point(p):
    # Recover 2x and 2y from the Pell projections.
    def decode(t):
        b=((t*pow(3*Q,-1,P)+P//2)%P)-P//2
        a=(t-3*Q*b)//P
        assert t==a*P+3*Q*b and max(abs(a),abs(b))<10000
        return [a,b]
    return decode(-p[3])+decode(p[0])

def geometry(body):
    return [[point(p) for p,m,d in z] for z in body]

def placed_data(z):
    return [[int(i>=10),[point(p) for p,b,d in verts]] for i,verts,l,h in z]

def control():
    A,B=map(rect,(2,1))
    t,r=prune(A,B)
    assert t=='ambiguous'
    body=parent_body(A,B,(0,0),4)
    t,n,z=wedge(A,B,r,body=body,depth=64,cap=3000,hard=True)
    assert t=='cover'
    # Cell units 1 by sqrt(3), with unit-square index (0,0) at bottom left.
    # (x,y,s,t) denotes lower left of the local chair before reflecting
    # its two coordinates by signs s,t, in the coordinates at that level.
    chairs=[(0,0,1,1)]
    levels=[]
    for depth in range(4):
        k=2**depth
        cells=set()
        parts=[]
        for x,y,s,t in chairs:
            for a,b,width in [(0,0,2),(0,1,1)]:
                vs=[(x+s*u,y+t*v) for u,v in
                    ((a,b),(a+width,b),(a+width,b+1),(a,b+1))]
                parts.append([width,vs])
                left,bottom=map(min,zip(*vs))
                for u in range(width):
                    assert (left+u,bottom) not in cells
                    cells.add((left+u,bottom))
        assert cells=={(i,j) for i in range(2*k) for j in range(2*k) if min(i,j)<k}
        levels.append(parts)
        chairs=[(2*x+s*i,2*y+t*j,s*u,t*v) for x,y,s,t in chairs
                for i,j,u,v in ((0,0,1,1),(4,0,-1,1),(0,4,1,-1),(1,1,1,1))]
    return {'unconstrained_cover_nodes':n,'unconstrained_cover_children':len(z),
            'rectangles_in_grid_units':levels}

def sweep():
    import hashlib,platform
    shapes,m,stats=catalogue()
    classes=Counter()
    endings=Counter()
    sample=[]
    results=[]
    digest=hashlib.sha256()
    def stream(v):
        digest.update((json.dumps(v,separators=(',',':'))+'\n').encode())
    targets={(37,52,0,9),(8,174,0,0),(21,60,3,1)}
    for i,j,tag,record in screen(shapes,m):
        classes[tag]+=1
        stream((i,j,tag,record))
        if not record: continue
        A,B=shapes[i],shapes[j]
        counts,hist,J,z=grow(A,B,record)
        stream((counts,hist,J))
        stats['joints']+=counts[0]
        stats['whole']+=counts[1]
        endings[str(hist[-1][0]) if not J else 'live']+=1
        if not J: continue
        stats['after_wedges']+=len(J)
        stats['whole_after_wedges']+=sum(z[2] for z in J)
        cases=[]
        for joint,exp,whole in J:
            unit=parent_body(A,B,joint,1)
            if balanced(unit): stats['balanced']+=1
            keep=(i,j,*joint) in targets
            if keep:
                demo=dict(pair=[i,j],joint=joint,whole=whole,
                          unit=geometry(unit),inflations=[])
                sample.append(demo)
            checks=[]
            for N in (3,4,9):
                body=parent_body(A,B,joint,N)
                status,n,z=wedge(A,B,record,body=body,depth=64,cap=300)
                if keep:
                    demo['inflations'].append(dict(area_factor=N,parent=geometry(body),
                                                   packed=placed_data(z),first_status=status))
                runs=[(status,n,len(z))]
                if status=='cap':
                    stats['retry_'+str(N)]+=1
                    status,n,z=wedge(A,B,record,body=body,depth=64,cap=3000,hard=True)
                    runs.append((status,n,len(z)))
                stats[str(N)+'_'+status]+=1
                checks.append(runs)
            cases.append((joint,whole,checks))
        results.append((i,j,hist,cases))
        stream(cases)
    return dict(python=platform.python_version(),pentagons=m,hexagons=len(shapes)-m,
                screens=classes,final_wedge=endings,stats=stats,
                trace= digest.hexdigest(),samples=sample,control=control(),results=results)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    data=sweep()
    print({k:v for k,v in data.items() if k not in ('results','control','samples')})
    file=Path(__file__).resolve().parents[1]/'certificates'/'dimer-inflation.json'
    blob=json.dumps(data,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert file.read_text()==blob
