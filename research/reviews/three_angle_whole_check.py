"""Independent exact check using Sage polyhedra, partitions and cyclotomics."""
import json
from pathlib import Path
from collections import Counter
from itertools import product, permutations, combinations
from functools import lru_cache
from math import lcm
from sage.all import QQ, Polyhedron, matrix, vector, SetPartitions, CyclotomicField

def words(c,p):
    for w in sorted(set(permutations(sum(([i]*n for i,n in enumerate(c)),[])))):
        if all(p[w[i-1]]+p[w[i]] != 1 for i in range(5)):
            if w == min(x[j:]+x[:j] for x in (w,w[::-1]) for j in range(5)):
                yield w

def fan(p,h):
    return [t for t in product(*(range(1+int(h/a)) for a in p))
            if sum(a*b for a,b in zip(p,t))==h]

def cases():
    rows=[t for t in product(range(6),repeat=3) if sum(t)==5]
    raw=set()
    for c,d in combinations(rows[::-1],2):
        if not all(a+b for a,b in zip(c,d)):
            continue
        for s in product(range(4),repeat=3):
            if sum(s)!=3:
                continue
            M=matrix(QQ,[c,d,s])
            if M.det():
                x,y,z=M.inverse()*vector([3,3,2])
                if 0<x<y<z<1:
                    raw.add(((x,y,z),c,d))
    good=[]
    result=[]
    for p,c,d in sorted(raw):
        hull=Polyhedron(vertices=fan(p,2),base_ring=QQ)
        ends=[2*vector(QQ,k)/3 for k in (c,d)]
        meet=hull.intersection(Polyhedron(vertices=ends))
        if meet.is_empty() or meet.center() in ends:
            continue
        good.append((p,c,d))
        result.extend((p,u+v) for u,v in product(words(c,p),words(d,p)))
    print('inventory',len(raw),len(good),len(result),flush=True)
    assert (len(raw),len(good),len(result))==(111,23,26)
    return result

def alphabet():
    parts=[]
    for blocks in SetPartitions(10):
        w=[None]*10
        for k,b in enumerate(sorted(blocks,key=min)):
            for i in b:
                w[int(i)-1]=k
        parts.append(tuple(w))
    assert len(set(parts))==115975
    parts.sort(key=max,reverse=True)
    eq={}
    for i in range(10):
        for j in range(i+1):
            eq[i,j]=eq[j,i]=int(''.join('1' if w[i]==w[j] else '0' for w in parts[::-1]),2)
    return parts,eq

# A sector is (incoming side slot,outgoing side slot).
def step(i,d):
    return i-i%5+(i+d)%5

V=[(i,step(i,d)) for i in range(10) for d in (-1,1)]
def corner(a):
    i,j=a
    return j if step(i,1)==j else i

def dual(a,b):
    # Across the ray, use the other incident side of each tile.
    i,j=a
    k,h=b
    return (step(k,k-h),k),(j,step(j,j-i))

def supported(ang,period,eq):
    # Exact-length walks beginning and ending at sectors, angles inclusive.
    arc={(a,b):eq[a[1],b[0]] for a in V for b in V}
    while True:
        @lru_cache(None)
        def walk(a,total):
            rest=total-ang[corner(a)]
            if rest==0:
                return {a:eq[0,0]}
            ans={}
            for b in V:
                if rest>=ang[corner(b)] and (m:=arc.get((a,b))):
                    for z,t in walk(b,rest).items():
                        if r:=m&t:
                            ans[z]=ans.get(z,0)|r
            return ans
        ok={}
        for a in V:
            for z,t in walk(a,period).items():
                if r:=t&arc.get((z,a),0):
                    ok[z,a]=r
        walk.cache_clear()
        new={key:t&ok.get(dual(*key),0) for key,t in ok.items()}
        if arc==new:
            break
        arc=new
    covered=[0]*10
    for (a,b),m in arc.items():
        covered[corner(a)]|=m
    mask=eq[0,0]
    for m in covered:
        mask&=m
    return mask

def rank(w,ang,D):
    F=CyclotomicField(2*D)
    M=matrix(F,4,max(w)+1)
    for i in range(10):
        j=i//5
        turns=sum(D-ang[k] for k in range(5*j,i+1))
        M[j,w[i]]+=F.gen()**turns
        M[j+2,w[i]]+=F.gen()**(-turns)
    return M.rank()==M.ncols()

def check(w,ang,D,faces,mate):
    edges=[]
    masses=[]
    for f in faces:
        assert abs(f) in (1,2)
        p=5*(abs(f)-1)
        for j in range(5):
            masses.append(ang[p])
            q=step(p,1 if f>0 else -1)
            edges.append(w[p if f>0 else q])
            p=q
    assert 0<len(mate)==len(edges)<=40
    ids=list(range(len(edges)))
    for i,j in enumerate(mate):
        assert 0<=j<len(ids) and i!=j and mate[j]==i and edges[i]==edges[j]
        a,b=ids[i],ids[step(j,1)]
        ids=[a if k==b else k for k in ids]
    for v in set(ids):
        assert sum(t for t,x in zip(masses,ids) if x==v)==2*D

def main():
    pairs=cases()
    parts,eq=alphabet()
    for flat in (False,True):
        name='flat' if flat else 'whole'
        data=json.loads((Path(__file__).resolve().parents[1]/'certificates'/('three-angle-'+name+'.json')).read_text())
        stats=Counter()
        for n,(p,uv) in enumerate(pairs):
            if bool(fan(p,1))!=flat:
                continue
            D=lcm(*(int(x.denominator()) for x in p))
            ang=[int(p[x]*D) for x in uv]
            remaining=supported(ang,2*D,eq)
            count=remaining.bit_count()
            roots=0
            while remaining:
                roots+=1
                w=parts[(remaining&-remaining).bit_length()-1]
                upper=eq[0,0]
                for i,x in enumerate(w):
                    upper&=eq[i,w.index(x)]
                remaining &= ~upper
                key=str(n)+'-'+''.join(map(str,w))
                if key not in data:
                    assert rank(w,ang,D),key
                    stats['rank']+=1
                else:
                    record=data.pop(key)
                    if record:
                        check(w,ang,D,*record)
                        stats[len(record[0])]+=1
                    else:
                        assert flat
                        deg=tuple(a*180//D for a in ang)
                        assert all(a*180%D==0 for a in ang)
                        if deg==(36,126,126,126,126)+(108,)*5:
                            assert len(set(w[5:]))<=2
                            assert w[1] in w[5:] and w[3] in w[5:]
                            stats['tips']+=1
                        else:
                            # Seek a strict separating projection on a 36 degree grid.
                            from sage.all import AA, QQbar
                            z=QQbar.zeta(360)
                            rays=[z**sum(180-d for d in deg[1:i+1]) for i in range(5)]
                            vec=[sum(r for r,x in zip(rays,w) if x==k) for k in set(w[:5])]
                            assert any(all(AA((v*z**j).real())>0 for v in vec)
                                       for j in range(0,360,36))
                            stats['half-plane']+=1
            print(name,n,count,roots,flush=True)
        assert not data
        print(stats,flush=True)
if __name__=='__main__':
    main()
