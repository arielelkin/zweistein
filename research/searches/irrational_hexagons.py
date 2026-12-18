"""Finite local support for growth of an irrational angle along a trivalent network."""
from collections import Counter,defaultdict
from itertools import combinations,product
from functools import cmp_to_key
from math import gcd
from research.discovery.preflight import distances,omission_matches
from research.searches.pinwheel_closure import hull,turn,edges

def generate(n):
    vectors={}
    for x,y,h in ((5,0,0),(3,4,1),(3,-4,-1)):
        for _ in range(4):
            vectors[x,y]=h
            x,y=-y,x
    def order(a,b):
        if (a<(0,0)) != (b<(0,0)):
            return -1 if a<(0,0) else 1
        return -turn((0,0),a,b)
    out={}
    for vs in combinations(sorted(vectors,key=cmp_to_key(order)),6):
        if min(turn((0,0),a,b) for a,b in edges(vs))<=0:
            continue
        sums=defaultdict(list)
        for i in product(range(1,n+1),repeat=3):
            sums[tuple(sum(k*v[d] for k,v in zip(i,vs[:3])) for d in [0,1])].append(i)
        for j in product(range(1,n+1),repeat=3):
            for i in sums[tuple(-sum(k*v[d] for k,v in zip(j,vs[3:])) for d in [0,1])]:
                pts=[(0,0)]
                for k,v in zip(i+j,vs):
                    pts.append(tuple(a+k*b for a,b in zip(pts[-1],v)))
                assert pts.pop()==(0,0) and len(hull(pts))==6
                p=tuple(pts)
                out.setdefault(distances(p),(p,i+j,tuple(vectors[v] for v in vs)))
    return list(out.values())

def corners(shape):
    p,ls,h=shape
    corners=[]
    for i,b in enumerate(p):
        a,c=p[i-1],p[(i+1)%6]
        x=(a[0]-b[0])*(c[0]-b[0])+(a[1]-b[1])*(c[1]-b[1])
        y=turn(a,b,c)
        g=gcd(x,y)
        corners.append((ls[i-1],ls[i],x//g,y//g,h[i-1],h[i]))
    return corners+[(y,x,d,c,-k,-h) for x,y,d,c,h,k in reversed(corners)]

from functools import cache
@cache
def complement(x,y,z,t):
    a,b=x*z-y*t,-x*t-y*z
    if b<=0:
        return None
    g=gcd(a,b)
    return a//g,b//g

def nxt(a):
    return a+1 if a%6<5 else a-5

def prev(a):
    return a-1 if a%6 else a+5

def stars(cr):
    by_out=defaultdict(list)
    by_sig=defaultdict(list)
    for i,(l,r,x,y,_,_) in enumerate(cr):
        by_out[r].append(i)
        by_sig[l,r,x,y].append(i)
    for i,(l,r,x,y,_,_) in enumerate(cr):
        for j in by_out[l]:
            b,_,z,t,_,_=cr[j]
            if j<i:
                continue
            comp=complement(x,y,z,t)
            if comp:
                for k in by_sig.get((r,b,*comp),()):
                    if k>=i and (i,j,k)<=min((j,k,i),(k,i,j)):
                        yield ((i,j),(j,k),(k,i))

def prune(cr):
    legal=list(stars(cr))
    while legal:
        arcs={e for tri in legal for e in tri}
        if len({a for a,b in arcs})<len(cr):
            return []
        keep=[tri for tri in legal if all((nxt(b),prev(a)) in arcs for a,b in tri)]
        if len(keep)==len(legal):
            return legal
        legal=keep
    return []

def flat(cr,legal):
    dct={}
    for i in range(len(cr)//6):
        dct.setdefault(i,0)
        changed=True
        while changed:
            changed=False
            for tri in legal:
                for a,b in tri:
                    j,k=a//6,b//6
                    if j not in dct:
                        continue
                    v=dct[j]+cr[a][4]-cr[b][5]
                    if k not in dct:
                        dct[k]=v
                        changed=True
                    elif dct[k]!=v:
                        return False
    return True

def rings(cr,legal):
    while legal:
        by=defaultdict(list)
        for t in legal:
            for position,(a,b) in enumerate(t):
                c=t[(position+1)%3][1]
                by[a].append((b,prev(c),t))
        supported=set(legal)
        sizes=[]
        for i in range(0,len(cr),6):
            valid=set()
            count=0
            def walk(a,entry,current,used):
                nonlocal count
                if a==i+6:
                    if current==entry:
                        valid.update(used)
                        count+=1
                else:
                    for b,d,t in by[a]:
                        if current==b:
                            walk(a+1,entry,d,used+[t])
            for b,d,t in by[i]:
                walk(i+1,b,d,[t])
            sizes.append(count)
            if not count:
                return [],sizes
            supported-={t for t in legal if any(a//6==i//6 for a,b in t)}-valid
        if len(supported)==len(legal):
            return legal,sizes
        legal=[t for t in legal if t in supported]
    return [],[]

def pilot(n):
    from pathlib import Path
    import platform,json
    shapes=generate(n)
    labels={i:corners(s) for i,s in enumerate(shapes) if not omission_matches([s[0]])}
    solo={i for i,row in labels.items() if prune(row)}
    print(n,len(shapes),len(labels),len(solo),flush=True)
    stats=Counter()
    records=[]
    for i,j in combinations(sorted(labels.keys()-solo),2):
        cr=labels[i]+labels[j]
        legal=prune(cr)
        if not legal:
            stats['rejected']+=1
        elif flat(cr,legal):
            stats['flat']+=1
        else:
            final,sizes=rings(cr,legal)
            state='no_ring' if not final else 'flat_ring' if flat(cr,final) else 'curved_ring'
            print(i,j,len(legal),len(final),sizes,state,flush=True)
            stats[state]+=1
            records.append(dict(id=f'rotor-{i}-{j}',polygons=[shapes[i][0],shapes[j][0]],triples=legal,
                                rings=sizes,remaining=final,status=state))
    print(stats,flush=True)
    return dict(max_length=n,python=platform.python_version(),total=len(shapes),noncentral=len(labels),
                solo_support=len(solo),pairs=stats,examples=records)
if __name__=='__main__':
    import sys,json
    from pathlib import Path
    data=pilot(int(sys.argv[1]))
    Path(sys.argv[2]).write_text(json.dumps(data)+'\n')
