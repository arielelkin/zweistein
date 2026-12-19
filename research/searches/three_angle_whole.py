"""Whole-edge reduction by angular paths, rank tests and conditional maps."""
import sys
import json
from collections import Counter
from pathlib import Path
from itertools import permutations, product, combinations
from math import lcm, isqrt

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"reviews"))
from three_angle_inventory import inventory, words, allstars

def cases():
    for p,c,d in inventory():
        for u in sorted(words(p,c)):
            for v in sorted(words(p,d)):
                yield p,u,v

def arc(p,u,v,parts,data):
    # A directed sector i of either hand has incoming and outgoing side slots.
    den=lcm(*(x.denominator for x in p))
    angles=[int(p[k]*den) for k in u+v for _ in range(2)]
    def step(i,d):
        return i-i%5+(i+d)%5
    def other(a):
        return 2*step(a//2,1-2*(a%2))+a%2
    def slot(a):
        return step(a//2,-(a%2))
    universe=(1<<len(parts))-1
    mask={(a,b):data.get(tuple(sorted((slot(a),slot(b^1)))),universe)
          for a,b in product(range(20),repeat=2)}
    active=universe
    while True:
        support={}
        covered=[0]*10
        adj=[[] for _ in range(20)]
        for (i,j),val in mask.items():
            adj[i].append((j,val))
        for a in range(20):
            # Paths a ... i with all sectors counted except i.
            dp=[{} for _ in range(2*den)]
            dp[0][a]=active
            for mass,layer in enumerate(dp):
                for i,q in layer.items():
                    h=mass+angles[i]
                    if h>2*den:
                        continue
                    if h==2*den:
                        if (r:=q&mask.get((i,a),0)):
                            support[i,a]=r
                            covered[i//2]|=r
                        continue
                    target=dp[h]
                    for j,t in adj[i]:
                        if angles[j]+h<=2*den and (r:=q&t):
                            target[j]=target.get(j,0)|r
        for t in covered:
            active&=t
        new={}
        for (a,b),t in support.items():
            if (r:=t&active&support.get((other(b^1)^1,other(a)),0)):
                new[a,b]=r
        if new==mask:
            break
        mask=new
    return [w for i,w in enumerate(parts) if active>>i&1]

def partitions(w=(0,)):
    if len(w)==10:
        yield w
    else:
        for i in range(max(w)+2):
            yield from partitions(w+(i,))

def table(parts):
    data={}
    for i,j in combinations(range(10),2):
        data[i,j]=int(''.join('1' if w[i]==w[j] else '0' for w in reversed(parts)),2)
    return data

def roots(kept):
    seen=[]
    for w in sorted(kept,key=max,reverse=True):
        if not any(all(w[i]==w[j] for i,j in eq) for _,eq in seen):
            seen.append((w,[(i,w.index(k)) for i,k in enumerate(w) if i!=w.index(k)]))
    return [w for w,_ in seen]
def full(p,u,v,w):
    n=2*lcm(*(x.denominator for x in p))
    def primitive():
        for q in range(n+1,100000,n):
            if all(q%i for i in range(2,isqrt(q)+1)):
                for r in range(2,q):
                    if pow(r,n,q)==1 and all(pow(r,j,q)!=1 for j in range(1,n)):
                        return q,r
    q,r=primitive()
    size=1+max(w)
    matrix=[]
    for i,word in enumerate((u,v)):
        for sign in (-1,1):
            t=0
            row=[0]*size
            for j in range(5):
                row[w[5*i+j]]+=pow(r,t,q)
                t+=int(sign*n//2*(1-p[word[(j+1)%5]]))
            matrix.append(row)
    for sub in combinations(matrix,size):
        det=0
        for perm in permutations(range(size)):
            z=1
            for i,j in enumerate(perm):
                z*=sub[i][j]*(-1)**sum(k>j for k in perm[:i])
            det+=z
        if det%q:
            return True
    return False

def larger(p,u,v,w,count=4,budget=10000):
    den=lcm(*(x.denominator for x in p))
    n=10*count
    ne=[i-i%5+(i+1)%5 for i in range(n)]
    prev=[i-i%5+(i-1)%5 for i in range(n)]
    legal=set()
    for row in allstars(p):
        for r in product(*(range(k+1) for k in row)):
            legal.add(sum(int(a*den)*b for a,b in zip(p,r)))
    labs={}
    for f in (1,-1,2,-2):
        d=1 if f>0 else -1
        s=abs(f)-1
        labs[f]=([w[(j*d-(d<0))%5+5*s] for j in range(5)],
                 [int(p[(u,v)[s][(j*d)%5]]*den) for j in range(5)])
    mate=[-1]*n
    def rec(faces,edges,ang):
        nonlocal budget
        budget-=1
        if budget<0:
            return
        free=[i for i in range(len(edges)) if mate[i]<0]
        if not free:
            yield faces,tuple(mate[:len(edges)])
            return
        def score(i):
            return (int(mate[prev[i]]>=0)+int(mate[ne[i]]>=0),-w.count(edges[i]))
        i=max(free,key=score)
        for f in (0,-1,1,-2,2):
            if f:
                if sum(abs(h)==abs(f) for h in faces)>=count:
                    continue
                new=faces+(f,)
                b=edges+labs[f][0]
                a=ang+labs[f][1]
                todo=range(len(edges),len(b))
            else:
                new,b,a,todo=faces,edges,ang,free
            for j in todo:
                if i==j or b[i]!=b[j]:
                    continue
                mate[i]=j
                mate[j]=i
                ok=True
                for start in (i,j):
                    k=start
                    mass=0
                    while True:
                        mass+=a[k]
                        if mate[k]<0:
                            k=start
                            while mate[prev[k]]>=0:
                                k=mate[prev[k]]
                                mass+=a[k]
                            if mass>2*den or mass not in legal:
                                ok=False
                            break
                        k=ne[mate[k]]
                        if k==start:
                            if mass!=2*den:
                                ok=False
                            break
                if ok:
                    yield from rec(new,b,a)
                mate[i]=mate[j]=-1
    return next(rec((1,),*labs[1]),None)



def check_map(p,u,v,w,faces,mate):
    assert faces and len(mate)==len(faces)*5<=40
    edge=[]
    angle=[]
    for f in faces:
        assert f in (-2,-1,1,2)
        s=abs(f)-1
        for j in range(5):
            corner=j if f>0 else -j
            edge.append(w[5*s+(corner if f>0 else corner-1)%5])
            angle.append(p[(u,v)[s][corner%5]])
    for i,k in enumerate(mate):
        assert 0<=k<len(mate) and i!=k and mate[k]==i and edge[i]==edge[k]
    unused=set(range(len(mate)))
    while unused:
        i=start=min(unused)
        mass=0
        while i in unused:
            unused.remove(i)
            mass+=angle[i]
            k=mate[i]
            i=k-k%5+(k+1)%5
        assert i==start and mass==2

def main():
    parts=list(partitions())
    assert len(parts)==115975
    data=table(parts)
    flat="--flat" in sys.argv
    path=Path(__file__).resolve().parents[1]/"certificates"/("three-angle-flat.json" if flat else "three-angle-whole.json")
    generate="--generate" in sys.argv
    records={} if generate else json.loads(path.read_text())
    total=Counter()
    for n,(p,u,v) in enumerate(cases()):
        if flat!=any(all(i%2==0 for i in r) for r in allstars(p)):
            continue
        kept=arc(p,u,v,parts,data)
        rr=roots(kept)
        counts=Counter()
        for w in rr:
            key=str(n)+"-"+"".join(map(str,w))
            if full(p,u,v,w):
                counts["rank"]+=1
                continue
            if generate:
                answer=larger(p,u,v,w,count=2) or larger(p,u,v,w)
                records[key]=answer
            if records[key] is None:
                assert flat
                if n==1:
                    assert u==(0,2,2,2,2) and v==(1,)*5
                    assert len(set(w[5:]))<=2 and {w[1],w[3]}<=set(w[5:])
                    counts["tips"]+=1
                else:
                    assert (n,"".join(map(str,w))) in {
                        (2,"0100211111"), (2,"0112122222"),
                        (5,"0010211111"), (5,"0102022222")}
                    counts["half-plane"]+=1
                continue
            check_map(p,u,v,w,*records[key])
            counts[len(records[key][0])]+=1
        print(n,len(kept),len(rr),dict(counts),flush=True)
        total.update(counts)
        if generate:
            path.write_text(json.dumps(records,sort_keys=True,separators=(",",":"))+"\n")
    print(total)

if __name__=="__main__":
    main()
