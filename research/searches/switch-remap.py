"""Generate candidate whole-seam subdivisions of a marked Hat."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from functools import cache
from math import gcd

SPECIAL=(0,3,5,9,12)

@cache
def partitions(r):
    # restricted-growth walks with no crossings on the outer face
    def step(v):
        if len(v)==r:
            if v[0]==v[-1]:return
            path=list(zip(v,v[1:]+v[:1]))
            if len(set(path))<r:return
            yield v
            return
        for a in range(max(v)+2):
            if a==v[-1]:continue
            if a in v:
                i=len(v)-1-v[::-1].index(a)
                if set(v[:i]) & set(v[i+1:]):continue
            yield from step(v+(a,))
    return tuple(step((0,)))


@cache
def parts(n,k):
    if k==1:return ((n,),) if n>=1 else ()
    return tuple((a,)+b for a in range(1,n-k+2) for b in parts(n-a,k-1))


def finalize(sizes,polys,seams,excess):
    # A corner is (face,vertex); its orbit crosses the seam starting
    # at it to the far corner of the paired side.
    links={}
    for i,f in enumerate(polys):
        for j,v in enumerate(f):
            if (i,j) in seams:
                u,w=seams[i,j]
                links[i,j]=u,(w+1)%sizes[u]
    clean=[[v for v in f] for f in polys]
    inner=14
    for i,f in enumerate(polys):
        for j,v in enumerate(f):
            if clean[i][j] is not None:continue
            orbit=[]
            x=(i,j)
            while x not in orbit:
                orbit.append(x)
                a,b=x
                if clean[a][b] is not None or x not in links:return
                x=links[x]
            if x!=(i,j) or len(orbit)<3 or len(orbit)>3+excess:return
            if len({a for a,b in orbit})!=len(orbit):return
            for a,b in orbit:clean[a][b]=inner
            inner+=1
    if inner-14!=len(seams)//2-len(sizes)+1:return
    if any(len(set(f))<len(f) for f in clean):return
    for a,b in combinations(clean,2):
        pts=set(a)&set(b)
        if len(pts)>2:return
        if len(pts)==2 and not any({a[j-1],z}==pts for j,z in enumerate(a)):return
    return tuple(tuple(f) for f in clean)


def pair(sizes,polys,seams,nouter,excess):
    nb={i:set() for i in range(len(sizes))}
    for a,b in seams.items():nb[a[0]].add(b[0])
    if sum(map(len,nb.values()))!=len(seams):return
    holes=[(i,j) for i in range(nouter) for j in range(len(polys[i]))
           if (i,j) not in seams and polys[i][j] is None]
    def fill(active,holes):
        if not holes:
            if active==len(sizes):
                c=finalize(sizes,polys,seams,excess)
                if c:yield c
            return
        a=holes[0]
        i=a[0]
        for j in range(1,len(holes)):
            b=holes[j]
            u=b[0]
            if u==i or u in nb[i]:continue
            nb[i].add(u);nb[u].add(i)
            seams[a]=b;seams[b]=a
            yield from fill(active,holes[1:j]+holes[j+1:])
            del seams[a],seams[b]
            nb[i].remove(u);nb[u].remove(i)
        if active==len(sizes):return
        for d in set(sizes[active:]):
            u=active
            v=sizes.index(d,active)
            sizes[u],sizes[v]=sizes[v],sizes[u]
            polys[u],polys[v]=polys[v],polys[u]
            b=(u,0)
            nb[i].add(u);nb[u].add(i)
            seams[a]=b;seams[b]=a
            yield from fill(active+1,holes[1:]+[(u,t) for t in range(1,d)])
            del seams[a],seams[b]
            nb[i].remove(u);nb[u].remove(i)
            sizes[u],sizes[v]=sizes[v],sizes[u]
            polys[u],polys[v]=polys[v],polys[u]
    yield from fill(nouter,holes)


def maps(k,m,q):
    # k pentagons and m q-gons.
    n=k+m
    ex=k+(6-q)*m-2
    if ex<0 or ex%2:return
    for t in range(ex//2+1):
        r=5+t
        for extra in combinations_with_replacement(range(14),t):
            x=sorted(SPECIAL+extra)
            length=[b-a for a,b in zip(x,x[1:]+[14])]
            for v in partitions(r):
                o=max(v)+1
                if o>n:continue
                occ=[[j for j,z in enumerate(v) if z==i] for i in range(o)]
                ext=[sum(length[j] for j in js) for js in occ]
                for b in range(max(0,o-k),min(o,m)+1):
                    for qs in combinations(range(o),b):
                        sizes=[q if i in qs else 5 for i in range(o)]+[q]*(m-b)+[5]*(k-o+b)
                        deg=[a-bb for a,bb in zip(sizes,ext+[0]*(n-o))]
                        if max(deg)>=n:continue
                        if (n-o)>=3 and sum(deg[o:])-2*(3*(n-o)-6)>sum(deg[:o])-2*(o-1):continue
                        choices=[]
                        for i,js in enumerate(occ):
                            def valid(ds):
                                for j,nextj,d in zip(js,js[1:]+js[:1],ds):
                                    if (v[(j+1)%r]==v[nextj-1])!=(d==1):return False
                                return True
                            c=[d for d in parts(deg[i],len(js)) if valid(d)]
                            if not c:break
                            choices.append(c)
                        if len(choices)<o:continue
                        for distribution in product(*choices):
                            d={j:s for i,ds in enumerate(distribution) for j,s in zip(occ[i],ds)}
                            polys=[[] for _ in range(o)]+[[None]*a for a in sizes[o:]]
                            first=[];last=[]
                            for j,i in enumerate(v):
                                p=polys[i]
                                last.append((i,(len(p)-1)%sizes[i]))
                                p+=list(range(x[j],x[j]+length[j]))
                                first.append((i,len(p)))
                                p+=[x[(j+1)%r]]+[None]*(d[j]-1)
                            seams={}
                            for a,c in zip(first,last[1:]+last[:1]):
                                if a in seams and seams[a]!=c or c in seams and seams[c]!=a:break
                                seams[a]=c;seams[c]=a
                            else:
                                yield from pair(sizes,polys,seams,o,ex//2-t)


def census(n):
    for k in range(1,n):
        for q in range(6,n+4):
            lst=list(maps(k,n-k,q))
            if lst:
                print(k,n-k,q,len(lst),lst[0],flush=True)

if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):census(n)
