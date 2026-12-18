"""Bound-four oblique grid with angular and metric lookahead and early quotient recovery."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from pathlib import Path
from math import gcd
import argparse
import json
import runpy

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent / "certificates"
M=runpy.run_path(str(HERE / "oblique-joint-frontier.py"))
V=runpy.run_path(str(HERE.parent / "reviews" / "oblique-frontier-verify.py"))
D=M['D']
add,sub,mul,cross,norm=(M[k] for k in ('add','sub','mul','cross','norm'))
ALL=M['ALL']
DEPTHS=(12,16,20,26,34,46,62,86,120,168)


def palette(A,B):
    p,q=sorted((M['signature'](A),M['signature'](B)),key=lambda s:(len(s),s))
    k=gcd(*p,*q)
    return tuple(tuple(x//k for x in k0) for k0 in (p,q))


def old_palettes():
    original=json.loads((ROOT / 'oblique-joint-frontier.json').read_text())
    early=json.loads((ROOT / 'oblique-frontier-early-period.json').read_text())
    return {palette(*map(V['poly'],item['unit']))
            for item in [original['best'],*early['periods']]}


def pack(P):
    h=tuple(M['heading'](sub(b,a)) for a,b in M['sides'](P))
    masks=tuple(M['sector'](h[i],(h[i-1]+6)%12) for i in range(len(P)))
    return P,h,masks,M['projections'](P)


def phase_quotient(patch):
    """Project every compatible patch tile to the candidate lattice."""
    groups=defaultdict(list)
    rows=[]
    for species,_,(P,*_) in patch:
        a=min(P)
        q=M['normalize'](P)
        groups[species,q].append(a)
        rows.append((species,q,a,P))
    supports=Counter(sub(b,a) for group in groups.values()
                     for a,b in combinations(sorted(group),2))
    vectors=tuple(v for v,_ in sorted(supports.items(),key=lambda z:(-z[1],norm(z[0]),z[0]))[:10])
    for u,v in combinations(vectors,2):
        det=cross(u,v)
        if not det:
            continue
        if det<0:
            u,v=v,u
            det=-det
        reps={}
        area2=0
        for k,q,a,p in rows:
            key=k,q,cross(a,v)%det,cross(u,a)%det
            if key not in reps:
                area2+=M['area2'](p)
                if area2>2*det:
                    break
                reps[key]=(k,p)
        if area2!=2*det:
            continue
        witness=dict(vectors=[u,v],area=det,tiles=list(reps.values()))
        try:
            V['check_period'](witness, [next(p for k1,_,_,p in rows if k1==k) for k in (0,1)])
        except AssertionError:
            continue
        return witness
    return None


@cache
def abstract_angles(angles):
    sums={(0,0)}
    for _ in range(13):
        fresh={add(a,b) for a,b in product(sums,angles) if add(a,b)[0]<=7}
        if fresh<=sums:
            break
        sums|=fresh
    return frozenset(sums)


def angle_gate(A,B):
    angles=tuple(sorted(set(M['data'](A)[0]+M['data'](B)[0])))
    stars=abstract_angles(angles)
    return all(sub((4,0),x) in stars or sub((2,0),x) in stars for x in angles)


def growth(A,B,seed,quota,cap,depths,branching, wide=False, extended=False):
    anchor,Q,_=seed
    A=M['shift'](A,mul(-1,anchor))
    Q=M['shift'](Q,mul(-1,anchor))
    pics=M['images'](A,B)
    flats=defaultdict(set)
    if extended:
        for s,P in enumerate((A,B)):
            for Q0 in M['orientations'](P):
                _,H0,_,_=pack(Q0)
                for (a,b),i in zip(M['sides'](Q0),H0):
                    d=D[i]
                    length=gcd(*sub(b,a))
                    for k in range(1,length):
                        q=M['shift'](Q0,mul(-1,add(a,mul(k,d))))
                        flats[i].add((s,M['sector'](i,(i+6)%12),q))
    placed=[]
    counts=Counter()
    deepest=[]
    period=None

    @cache
    def completions(start, stop):
        if start==stop:
            return True
        width=(stop-start)%12
        return any(completions((start+s.bit_count())%12,stop)
                   for _,s,_ in pics.get(start,()) if s.bit_count()<=width)

    @cache
    def local_options(start,stop):
        gap=M['sector'](start,stop)
        return tuple((s,q) for s,m,q in pics.get(start,()) if m&gap==m
                     and ((stop-start)%12>=6 or completions((start+m.bit_count())%12,stop)))

    def insert(s,item,levels,occupied,record):
        points=occupied.copy()
        verts,_,masks,_=item
        for p,m in zip(verts,masks):
            mask=points.get(p)
            if mask is None:
                mask=0
                for _,_,other in placed:
                    mask|=M['side_sector'](p,other)
            points[p]=mask|m
        for p in occupied.keys()-set(verts):
            if occupied[p]!=ALL:
                points[p]|=M['side_sector'](p,item)
        if record:
            placed.append((s,levels,item))
        return points

    def follow(occupied, inherited):
        nonlocal deepest, period
        counts['nodes']+=1
        active=sorted((norm(p),length,p,start,stop)
                      for p,mask in occupied.items() for start,stop,length in M['gaps'](mask))
        proper=[row for row in active if row[1]<6]
        if any(not local_options(a,b) for _,_,_,a,b in proper):
            counts['angular_reject']+=1
            return False
        choice=[]
        levels=inherited
        # All near proper gaps receive exact shape-overlap lookahead. Wide mode
        # checks every such gap before switching to a larger sector.
        fronts=(proper if wide else proper[:branching]) or active[:(branching if extended else 1)]
        for r,length,p,start,stop in fronts:
            options=[]
            images=local_options(start,stop)
            if extended and not proper:
                mask=M['sector'](start,stop)
                headings=tuple((start+j)%12 for j in range(length))
                images=sorted({(s,q) for i in headings
                               for s,m,q in (*pics.get(i,()),*flats[i]) if m&mask==m},
                              key=lambda row:(row[0],M['normalize'](row[1]),row[1]))
            for s,q in images:
                item=pack(M['shift'](q,p))
                if all(M['miss'](item[3],other[3]) for _,_,other in placed):
                    options.append((s,item))
            if not options and proper:
                counts['metric_reject']+=1
                return False
            if not choice or (proper and len(options)<len(choice)):
                levels,choice=max(inherited,r),options
        n=len(placed)
        if n>len(deepest):
            deepest=list(placed)
            if n in depths:
                counts['period_probes']+=1
                period=phase_quotient(placed)
                if period is None and n in (26,46,86):
                    period=M['period_attack'](placed)
                if period is not None:
                    assert {s for s,_ in period['tiles']}=={0,1}
                    return True
        if n>=quota or counts['nodes']>=cap:
            return True
        for s,item in choice:
            update=insert(s,item,levels,occupied,True)
            stop=follow(update,levels)
            placed.pop()
            if stop or counts['nodes']>=cap:
                return True
        return False

    pts=insert(0,pack(A),0,{},True)
    pts=insert(1,pack(Q),0,pts,True)
    follow(pts,0)
    return deepest, counts, period


def data(patch):
    return [[s,l,p] for s,l,(p,*_) in patch]


def inside(patch):
    """Squared distance from the original joint to the exposed boundary."""
    lines=defaultdict(Counter)
    for _,_,(p,head,*_) in patch:
        for (a,b),i in zip(M['sides'](p),head):
            d=D[i%6]
            c=cross(d,a)
            ta,tb=(d[0]*x+d[1]*y for x,y in (a,b))
            line=lines[i%6,c]
            line[ta]+=1
            line[tb]-=1
    dist=None
    for (i,c),events in lines.items():
        active=0
        prev=None
        for x,n in sorted(events.items()):
            if active and prev<x:
                sq=Fraction(c*c+min(abs(prev),abs(x))**2,norm(D[i])) if prev*x>0 else Fraction(c*c,norm(D[i]))
                dist=sq if dist is None else min(dist,sq)
            active+=n
            prev=x
    return dist


def sweep(bound, hepts, cap, quota):
    rows,excluded=M['shape_catalogue'](bound)
    ps=sum(len(p)==5 for _,p in rows)
    qs=len(rows)-ps
    pairs=list(combinations(range(ps),2))
    pairs.extend((i,ps+(k*qs//hepts+17*i)%qs) for i in range(ps) for k in range(min(qs,hepts)))
    baseline=old_palettes()
    seen=set()
    counts=Counter()
    deep=[]
    periods=[]
    histogram=Counter()
    for index,(i,j) in enumerate(pairs):
        A,B=rows[i][1],rows[j][1]
        sig=palette(A,B)
        if sig in baseline or sig in seen:
            counts['known_or_scale_duplicate']+=1
            continue
        seen.add(sig)
        if not angle_gate(A,B):
            counts['angular_preflight']+=1
            continue
        joints=list(M['native_joints'](A,B))
        if M['periodic_dimer'](A,B,joints):
            counts['dimer_preflight']+=1
            continue
        if not joints:
            counts['no_joints']+=1
            continue
        counts['pairs']+=1
        best=None
        for seed in joints:
            patch, stats, period=growth(A,B,seed,quota,cap,DEPTHS,3)
            counts.update(stats)
            counts['joints']+=1
            n=len(patch)
            if n>=16:
                d=inside(patch)
                row=dict(pair=[i,j],unit=[A,B],seed=seed,depth=n,inside_squared=str(d),pieces=data(patch))
                if period:
                    row.update(witness=period)
                    periods.append(row)
                    best=None
                    break
                if best is None or (d,n)>(Fraction(best['inside_squared']), best['depth']):
                    best=row
            elif period:
                periods.append(dict(pair=[i,j],unit=[A,B],seed=seed,depth=n,pieces=data(patch),witness=period))
                best=None
                break
        if best:
            deep.append(best)
            histogram[best['depth']]+=1
        if (index+1)%100==0:
            print('pairs',index+1,'/',len(pairs),'periods',len(periods),'survivors',len(deep),'nodes',counts['nodes'],flush=True)
    deep.sort(key=lambda t:(Fraction(t['inside_squared']),t['depth']),reverse=True)
    return dict(bound=bound,catalogue=[ps,qs],sampled_heptagons=hepts,excluded=excluded,quota=quota,cap=cap,
                total_pairs=len(pairs),counts=counts,histogram=histogram, deepest=deep[:12],periods=periods)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound',type=int,default=4)
    parser.add_argument('--hepts',type=int,default=24)
    parser.add_argument('--cap',type=int,default=160)
    parser.add_argument('--quota',type=int,default=180)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=sweep(args.bound,args.hepts,args.cap,args.quota)
    print({k:v for k,v in result.items() if k not in ('deepest','periods')},flush=True)
    print([(d['pair'],d['depth'],d['inside_squared']) for d in result['deepest']],flush=True)
    print('periods',len(result['periods']),flush=True)
    blob=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-large.json').read_text()


if __name__=='__main__':
    main()
