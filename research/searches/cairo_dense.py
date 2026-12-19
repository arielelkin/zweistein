"""Dense Cairo arm classification, stage one."""
import json
from itertools import product,combinations,permutations
from collections import Counter
from pathlib import Path
from sage.all import QuadraticField,AA,matrix,vector
K=QuadraticField(3,'w',embedding=AA(3).sqrt());w=K.gen()
root=Path("research/certificates")
R=json.loads((root/'partial-contact-cairo-generic-repeated-patterns.json').read_text())['records']

def reps():
    seen=set()
    for r in R:
        if r['internal_types']!=['D','D'] or r['status']!='generic-beta-obstruction' or len(r['cross_block_matches'])<3:continue
        p=r['cross_block_matches']
        pat=min(tuple(sorted(((3-i if x else i),(3-j if y else j)) for a,b in p for i,j in [(a,b) if z else (b,a)])) for x,y,z in product((0,1),repeat=3))
        if pat in seen or pat==tuple((i,i) for i in range(4)):continue
        seen.add(pat)
        yield r

def slots(L):
    events=[[L[i]+L[j] for j in range(8) if L[i^1]==L[j^1]] for i in range(8)]
    return events+[[L[8]],[L[9]]]

def arrangements(r):
    L=[vector(K,t) for t in r['arm_forms']+r['e_forms']]
    n=len(L[0]);assert n<=3
    sums=slots(L)
    events={tuple(x) for v in sums for x in v}
    hp=set()
    for i,j in combinations(sorted(events),2):
        delta=vector(K,i)-vector(K,j)
        if delta:hp.add(tuple(delta/next(x for x in delta if x)))
    for f in sorted(hp):
        yield [vector(K,[x*t for t in matrix(K,[f]).right_kernel().basis()]) for x in L]
    if n==3:
        rays=set()
        for i,j in combinations(sorted(hp),2):
            z=vector(K,i).cross_product(vector(K,j))
            if z[0]:rays.add(tuple(z/z[0]))
        for z in sorted(rays):yield [vector(K,[x*vector(K,z)]) for x in L]

def positive(L):
    if len(L[0])==1:return all(x[0]>0 for x in L)
    # Normalize first nonzero arm to 1
    a=L[0]
    if not a:return False
    o=vector(K,[1/a[0],0] if a[0] else [0,1/a[1]])
    d=vector(K,[a[1],-a[0]])
    lo=None;hi=None
    for z in L:
        u=z*d;v=z*o
        if not u and v<=0:return False
        if u>0 and (lo is None or -v/u>lo):lo=-v/u
        if u<0 and (hi is None or -v/u<hi):hi=-v/u
    return lo is None or hi is None or lo<hi

def stars(L):
    events=slots(L)
    ok={(i,j) for i,j in product(range(10),repeat=2) if (i<8 and j<8 and L[i]==L[j]) or any(t in events[j] for t in events[i])}
    corners=[(8,0),(1,2),(3,8),(9,4),(5,6),(7,9)]
    oriented=corners+[x[::-1] for x in corners]
    for a,b in corners:
        if not any((b,c) in ok and (d,e) in ok and (f,a) in ok for c,d in oriented for e,f in oriented):return False
    return True

def cases():
    for r in reps():
        count=Counter()
        for k,L in enumerate(arrangements(r)):
            if len(set(map(tuple,L[:8])))!=8-len(r['cross_block_matches']):count['extra']+=1
            elif not positive(L):count['nonpositive']+=1
            elif not stars(L):count['missing']+=1
            else:
                count[len(L[0])]+=1
                yield r['pattern_id'],k,L
        print(r['pattern_id'],count,flush=True)
if __name__=='__main__':
    caseslist=[(p,k,[list(map(str,x)) for x in L]) for p,k,L in cases()]
    (root/'cairo-dense.json').write_text(json.dumps(caseslist,indent=2)+'\n')
