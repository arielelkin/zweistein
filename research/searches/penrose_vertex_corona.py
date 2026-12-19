"""Enumerate the exact three-length isolated corona and thick split."""
from itertools import product, permutations
from collections import Counter
from functools import cache
def edge(w,x):
    for i,y in enumerate(w):
        if y==x:
            yield i,(i+1)%5,w[i-1],w[(i+1)%5]
            yield (i+1)%5,i,w[(i+1)%5],w[i-1]
def bridge(w,x,y,n):
    if n==0:
        if x==y:yield ()
        return
    for i in range(5):
        for a,b in {(w[i-1],w[i]),(w[i],w[i-1])}:
            if a==x:
                for p in bridge(w,b,y,n-1):yield (i,)+p
def split(w):
    for x in set(w):
        for (i,j,a,b),(k,l,c,d) in product(edge(w,x),repeat=2):
            for p,q in product(bridge(w,a,c,1),bridge(w,b,d,2)):
                yield tuple(sorted((i,k)+p)),tuple(sorted((j,l)+q))
def isolated(w,v):
    for e in product(*(edge(w,x) for x in v)):
        choices=[]
        for i in range(5):
            j,k=e[i-1][1],e[i][0]
            choices.append([tuple(sorted((j,k)+p)) for n in (0,1) for p in bridge(w,e[i-1][3],e[i][2],n)])
        for rows in product(*choices):
            inds=[i for i,row in enumerate(rows) if len(row)==3]
            if len(inds)<2 or len(inds)==2 and (inds[0]-inds[1])%5 in (2,3):yield rows
def coords(c,d):
    from sympy import Matrix
    from math import lcm
    m=Matrix([[1]*5+[-3],[c.count(i)for i in range(5)]+[-2],[d.count(i) for i in range(5)]+[-2]])
    N=m.nullspace()
    if len(N)!=3:
        assert len(N)==4 and tuple(sorted(d))==(d[0],d[0],d[3],d[3]) and (d[0]-d[3])%5 in (1,4)
        return None
    return tuple(sum(int(x*lcm(*(v.q for v in n)))*10000**j for j,n in enumerate(N) for x in [n[i]]) for i in range(6))

def candidate(w,v):
    coronas=sorted(set(isolated(w,v)))
    for c,d in sorted(set(split(w))):
        y=coords(c,d)
        if y is None:continue
        *T,h=y
        if any(T[i] in (0,h) or T[i]+T[i-1]==h for i in range(5)):continue
        for b in coronas:
            S=tuple(2*h-sum(T[j] for j in p) for p in b)
            if sum(S)!=3*h:continue
            if any(S[i] in (0,h) or S[i]+S[i-1]==h for i in range(5)):continue
            yield tuple(T),S,h

def vertices(words,angs,h,species):
    def rec(k,cur,L,R,total):
        if k==len(species):
            if R==L and total==2*h:yield cur
            return
        t=species[k]
        w=words[t]
        for j in range(5):
            for d in (-1,1):
                a=w[j-(d==1)]
                if k and R!=a:continue
                yield from rec(k+1,cur+((t,j,d),),L if k else a,w[j-(d==-1)],total+angs[t][j])
    yield from rec(0,(),None,None,0)
def tri(w,v):
    for T,S,h in sorted(set(candidate(w,v))):
        tr=[list(vertices((v,w),(S,T),h,p))for p in [(0,0,1),(0,1,1),(1,1,1)]]
        if all(tr):yield T,S,h
from penrose_vertex_angles import board,rh,regions
from collections import defaultdict,deque
stars=sorted(board(),key=len)
inc=defaultdict(list)
for z,s in enumerate(stars):
    for i,j in s:inc[i].append(z)
@cache
def masks(j,g,a,d):
    mask=0
    for bit,(gain,start,step) in enumerate(product(range(4),range(5),(-1,1))):
        k=(j-gain)%4
        if g==(k==0) and d==step and a==(start+step*(k+bool(k)))%5:mask|=1<<bit
    return mask
def propagate(w,v,T,S,h):
    @cache
    def vert(spec):return list(vertices((v,w),(S,T),h,spec))
    @cache
    def opts(spec):
        result=[]
        for gains,groups in regions(len(spec)):
            st=[{}]
            for group in sorted(groups,key=len):
                if not st:break
                vs=vert(tuple(spec[i] for i,r in group))
                temp=[]
                for u in vs:
                    row={i:((a+r*d)%5,-d) for (i,r),(t,a,d) in zip(group,u)}
                    for other in st:
                        if all(other[i]==row[i] for i in other.keys()&row.keys()):temp.append(other|row)
                st=temp
            result.extend(tuple((g,*row[i]) for i,g in enumerate(gains)) for row in st)
        return result
    D=[(1<<40)-1]*len(rh)
    queue=deque(range(len(stars)))
    while queue:
        z=queue.popleft()
        s=stars[z]
        if len(s)>5:continue
        support=[0]*len(s)
        for row in opts(tuple(rh[i][0] for i,j in s)):
            if all(D[i]&masks(j,*r) for (i,j),r in zip(s,row)):
                for k,((i,j),r) in enumerate(zip(s,row)):support[k]|=masks(j,*r)
        for (i,j),m in zip(s,support):
            if not m:return len(s)
            if D[i]&~m:
                D[i]&=m
                queue.extend(a for a in inc[i] if a!=z)
    return 0
if __name__=='__main__':
    for w,v in permutations(('00012','00102')):
        A=list(tri(w,v))
        C=Counter(propagate(w,v,*x) for x in A)
        print(w,len(set(split(w))),len(set(isolated(w,v))),len(A),C)
        assert not C[0]
