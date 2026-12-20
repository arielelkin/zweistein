"""Finite stars and flat gluings for distinct pentagon and n-gon, n=6,7."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations

P=tuple(range(5))

def words(n):
    # Partial injections of pentagon sides into n cyclic positions.
    seen=set()
    for k in range(6):
        for slots in combinations(range(n),k):
            for labels in permutations(P,k):
                d=dict(zip(slots,labels))
                q=tuple(d.get(i,5) for i in range(n))
                if q in seen:continue
                for a,b in product((1,-1),P):
                    t=tuple((a*x+b)%5 if x<5 else 5 for x in q)
                    for i in range(n):
                        u=t[i:]+t[:i]
                        seen.update((u,u[::-1]))
                yield k,tuple(5+i if x==5 else x for i,x in enumerate(q))
    assert len(seen)=={6:4051,7:9276}[n],len(seen)

def choices(w):
    for i,j in combinations(range(len(w)),2):
        if j-i in (1,len(w)-1):continue
        yield {w[i],w[j]}

def masks(q):
    return [x|y for x in choices(P) for y in choices(q) if x.intersection(q)==y.intersection(P)]

def rev(z):
    return tuple((i,-d) for i,d in z[::-1])

def canon(z):
    return min(r[j:]+r[:j] for r in (z,rev(z)) for j in range(len(r)))

def edge(z):
    return min(z,rev(z))

def arcs(w):
    return [edge((w[i-1],x)) for i,x in enumerate(w)]

def shift(i,d,n):
    return (i+d)%5 if i<5 else 5+(i-5+d)%n

def opposite(e,n):
    (i,h),(j,g)=e
    return edge(((shift(j,-g,n),g),(shift(i,h,n),h)))

def enumerate_links(q):
    mm=masks(q)
    assert mm
    n=len(q)
    turns=defaultdict(list)
    for i,x in enumerate(P+q):
        y=(P+q)[shift(i,-1,n)]
        turns[y].append((x,(i,1)))
        turns[x].append((y,(i,-1)))
    stars=set()
    def walk(start,x,seq,counts):
        if len(seq)>=3 and x==start and all(c==2 for c in counts):
            stars.add(canon(seq))
        if len(seq)<4:
            for y,state in turns[x]:
                if y>=start:
                    new=tuple(c+(y not in m) for c,m in zip(counts,mm))
                    if max(new)<=2:walk(start,y,seq+(state,),new)
    for x in turns:walk(x,x,(),(0,)*len(mm))
    while True:
        a={e for w in stars for e in arcs(w)}
        r={w for w in stars if all(opposite(e,n) in a for e in arcs(w))}
        if stars==r:break
        stars=r
    return sorted(stars)

def minimal(stars,n):
    found=[]
    for k in range(1,len(stars)+1):
        for ww in combinations(stars,k):
            if any(set(g)<=set(ww) for g in found):continue
            if len({i for w in ww for i,d in w})<n+5: continue
            a={e for w in ww for e in arcs(w)}
            if not all(opposite(e,n) in a for e in a):continue
            found.append(ww)
    return found

def gluing(q,ww):
    n=len(q)
    for d in (1,-1):
        for cfg in product((1,2,3),repeat=5):
            if any(cfg[x]!=1 for x in P if x not in q):continue
            left={(i,j) for i in range(4) for j in (range(5) if i<2 else range(5,5+n))}
            while left:
                i,j=min(left)
                w=[]
                while (i,j) in left:
                    left.remove((i,j))
                    h=1 if i<2 else d
                    w.append((j,h))
                    x=(P+q)[shift(j,-1,n) if h==-1 else j]
                    i^=cfg[x] if x<5 else 1
                    k=x if i<2 else 5+q.index(x)
                    j=k if i>=2 and d==-1 else shift(k,1,n)
                if canon(tuple(w)) not in ww:break
            else:
                return d,cfg

def run():
    for n in (6,7):
        counts=Counter()
        for k,q in words(n):
            stars=enumerate_links(q)
            if not stars:
                counts[k,'empty']+=1
                continue
            if all(all(sum(w[j][0]<5 for j in (i-1,(i+1)%len(w)))==1
                       for i,(l,h) in enumerate(w) if l<5) for w in stars):
                counts[k,'odd']+=1
                print(q,len(stars),'odd')
                continue
            m=minimal(stars,n)
            counts[k,'map' if m else 'missing']+=1
            print(q,len(stars),len(m))
            for ww in m:
                a=gluing(q,ww)
                print(' ',a)
                assert a
        print(n,sorted(counts.items()))
if __name__=='__main__':run()
