"""Cross-check flow using undirected rays and no transverse variables."""
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from ast import literal_eval
import z3

def pair(a,b):
    return tuple(sorted((a,b)))

def build(profile, aliases, mixed_required=False, records=None):
    angles = ''.join(['01022','01202'][int(i)] for i in profile)
    S = z3.SolverFor('QF_LRA')
    S.set(timeout=15000)
    L = z3.Reals(" ".join('e%d'%i for i in range(10)))
    f = z3.Reals("p q")
    S.add(f[0]+f[1]==1, *(x>0 for x in L+f))
    def ends(i):
        return (i,i-i%5+(i+1)%5)
    incident = {v:tuple(i for i in range(10) if v in ends(i)) for v in range(10)}
    def far(i,v):
        return sum(ends(i))-v
    R = {e:v for v in incident if angles[v]=='0' for e in incident[v]}
    def mate(e):
        return sum(incident[R[e]])-e
    for a,b in combinations(sorted(R),2):
        S.add((L[a]==L[b]) if (a,b) in aliases else (L[a]!=L[b]))
    eq = {}
    def count(k,x):
        eq.setdefault(k,[]).append(x)
    # A ray end is the pair (vertex, edge) in one sector.
    for a in incident:
        if angles[a]!='1': continue
        B = [i for i in incident if angles[i]=='2']
        for b,c in combinations_with_replacement(B,2):
            for x,y,z in product(incident[a],incident[b],incident[c]):
                t = z3.FreshReal()
                S.add(t>=0)
                if records is not None:
                    records[t] = ('triple', (a,b,c), (x,y,z))
                for v in (a,b,c): count(v,t)
                for v,i,w,j in [(a,x,b,y),(b,y,c,z),(c,z,a,x)]:
                    count(pair((v,i),(w,sum(incident[w])-j)),t)
    for v in incident:
        count(v,-f[v//5])
    banks=[]
    for i in incident:
        if i not in R:
            for v in ends(i): banks.append(((v,i),(far(i,v),i),None,L[i]))
    for i,j in product(R,repeat=2):
        u,v = mate(i),mate(j)
        if u!=v and pair(u,v) not in aliases: continue
        ray = pair((far(u,R[u]),u),(far(v,R[v]),v))
        if all(angles[a]=='1' for a,_ in ray): continue
        banks.append(((far(i,R[i]),i),(far(j,R[j]),j),ray,L[i]+L[j]))
    seen=set()
    mixed=[]
    for (a,b,u,d),(c,e,v,h) in combinations_with_replacement(banks,2):
        if any(angles[p[0]]==angles[q[0]]=='1' for p,q in [(a,c),(b,e)]): continue
        if u and v and (a[1]==c[1] or pair(a[1],c[1]) in aliases): continue
        k = pair(pair(a,c),pair(b,e)), tuple(sorted(i for i in [u,v] if i))
        if k in seen: continue
        seen.add(k)
        t=z3.FreshReal()
        S.add(t>=0,z3.Implies(t>0,d==h))
        if records is not None:
            records[t] = ('block', (a,b,u), (c,e,v))
        if len({end[0]//5 for end in (a,b,c,e)}) == 2:
            mixed.append(t)
        for ray in k[0]+k[1]: count(ray,-t)
        for ray in k[1]:
            for _,i in ray: count(R[i],t)
    S.add(*(z3.Sum(xs)==0 for xs in eq.values()))
    if mixed_required:
        S.add(z3.Sum(mixed)>0)
    return S, L

def verify(profile, aliases):
    solver, _ = build(profile, aliases)
    return str(solver.check())

def tests(rank,p):
    slots = [5*s+i for s,w in enumerate(p) for i in range(5) if i!=[3,1][int(w)]]
    def parts(n,k,groups):
        if n==8:
            if k==0: yield tuple(sorted(x for g in groups for x in combinations(g,2)))
            return
        yield from parts(n+1,k,groups+[[slots[n]]])
        if k:
            for g in groups:
                g.append(slots[n])
                yield from parts(n+1,k-1,groups)
                g.pop()
    def rev(a):
        return tuple(sorted(pair((x+5)%10,(y+5)%10) for x,y in a))
    return {a for a in parts(0,rank,[]) if p=='01' or a<=rev(a)}

if __name__=='__main__':
    for r in [1,2]:
        expected={(p,a) for p in ['00','01','11'] for a in tests(r,p)}
        for key in sorted(expected):
            print(r,*key,verify(*key),flush=True)
    # Separate comparison of retained files. Replays can change timeout status.
    base = Path(__file__).parent.parent/'certificates'
    check = {}
    for line in (base/'three-angle-right-flow-review.txt').read_text().splitlines():
        r,p,tail = line.split(' ',2)
        a,status = tail.rsplit(' ',1)
        key = int(r),p,literal_eval(a)
        assert key not in check
        check[key]=status
    for rank in [1,2]:
        expected={(rank,p,a) for p in ['00','01','11'] for a in tests(rank,p)}
        data=base/f'three-angle-right-oriented-flow-rank{rank}.txt'
        for line in data.read_text().splitlines():
            if line[2:4]!=' [': continue
            a,status=line[3:].rsplit(' ',1)
            key=rank,line[:2],tuple(literal_eval(a))
            expected.remove(key)
            assert status in ('unknown',check.pop(key))
        assert not expected
    assert not check
