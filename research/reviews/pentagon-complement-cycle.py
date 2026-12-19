"""Independent YCABD check. Oriented pairs are consecutive side indices."""
from collections import Counter
from functools import cache
from itertools import product, permutations, combinations
import z3 as z

W = "AXBCDYCABD"
positive = [c in "ABY" for c in W]
def step(i,d):
    return i//5*5+(i+d)%5

ports = [(i,step(i,d)) for i in range(10) for d in (-1,1)]
def corner(p):
    i,j = p
    return i if j==step(i,1) else j

def flip(p):
    return p[0],step(p[0],p[0]-p[1])

a = [z.Real(f"a{i}") for i in range(10)]
b = [z.Real(f"b{i}") for i in range(10)]
solver = z.SolverFor("QF_LRA")
for i in range(10):
    solver.add(a[i]>0,a[i]<1,b[i]>=0,b[i]<=1,a[i]+a[step(i,1)]!=1)
for x in [a,b]:
    solver.add(sum(x[:5])==3,sum(x[5:])==3)

@cache
def angle(indices,n):
    return z.And([sum(x[i] for i in indices)==n for x in [a,b]])

def good(fan,n):
    unchanged = sum(positive[i]==positive[j] for i,j in fan)
    unchanged += sum(positive[p[1]]!=positive[q[0]] for p,q in zip(fan,fan[1:]))
    unchanged += (positive[fan[0][0]]==positive[fan[-1][1]])==(n==1)
    return unchanged == n+2-len(fan)

def attach(fan,n,d):
    return z.And(angle(tuple(sorted(map(corner,fan))),n),
                 *[ray(d,p[::-1],q) for p,q in zip(fan,fan[1:])])

@cache
def split(p,fixed,d):
    return z.Or([attach(fan,1,d) for m in (1,2) for add in product(ports,repeat=m)
                 if not fixed or positive[p[0]]==positive[add[-1][1]]
                 if good(fan:=(p,)+add,1)])

@cache
def ray(d,x,y):
    if not d:
        return True
    p,q = flip(x),flip(y)
    if W[p[0]]!=W[q[0]]:
        fixed = positive[p[0]]==positive[q[0]]
        return z.And(split(p,fixed,d-1),split(q,fixed,d-1))
    # Cut a full link at the given returning edge, so it is never queried.
    cases = [attach(fan,2,d-1) for m in (1,2) for add in product(ports,repeat=m)
             if good(fan:=(p,)+add+(q[::-1],),2)]
    if good((p[::-1],q),1):
        cases.append(angle((corner(p),corner(q)),1))
    for i,j in [(p,q),(q,p)]:
        for t in ports:
            if good((i[::-1],j,t),1):
                cases.append(z.And(angle((corner(i),corner(j),corner(t)),1),
                                   ray(d-1,j[::-1],t)))
    return z.Or(cases)

def cycles(sign):
    states = [(i,j) for i,j in ports if positive[i]==sign and
              all(positive[step(i,k)]!=sign for k in (-1,1))]
    assert len(states)==6
    edges = {}
    for p,q in permutations(states,2):
        x,y = p[::-1],flip(q)[::-1]
        if W[x[0]]!=W[y[0]] and any(positive[i]==positive[j] for i,j in (flip(x),flip(y))):
            continue
        edges[p,q] = z.And(ray(4,x,y),angle((corner(x),corner(y)),1))
    out=[]
    for n in range(2,7):
        for seq in permutations(states,n):
            if seq[0]!=min(seq):
                continue
            pairs = list(zip(seq,seq[1:]+seq[:1]))
            if all(e in edges for e in pairs):
                out.append((Counter(W[p[0]] for p in seq),z.And([edges[e] for e in pairs])))
    assert len(out)==59
    return out

P,N = cycles(True),cycles(False)

def reject(cases):
    answer=solver.check(z.Or(cases))
    print(len(cases),answer,flush=True)
    assert answer==z.unsat

reject([z.And(c,d) for (x,c),(y,d) in combinations(P,2)
        if any(x[s]*y.total()!=y[s]*x.total() for s in set(W))])

base=[6,4,7,6,1,2,2,7,6,7]
special=set()
for k in (0,5):
    for i,j,u,v in product(range(5),range(5),(-1,1),(-1,1)):
        order=[step(k+i,u*l) for l in range(5)]+[step(5-k+j,v*l) for l in range(5)]
        if any((W[m]==W[n])!=(W[order[m]]==W[order[n]]) for m,n in combinations(range(10),2)):
            continue
        special.add(tuple(base[corner((s,order[step(t,1)]))] for t,s in enumerate(order)))
assert len(special)==4
reject([z.And(z.Or([c for _,c in P]),z.Or([c for _,c in N]),
              *[z.Or([8*x!=y for x,y in zip(a,f)]) for f in sorted(special)])])

@cache
def gaps(active):
    tests=[]
    for start in [0,5]:
        indices=[i for i in range(start,start+5) if W[i] in active]
        if not indices:
            continue
        def gap(i,j):
            return sum(1-b[step(i,h)] for h in range((j-i)%5 or 5))
        values=[gap(i,j) for i,j in zip(indices,indices[1:]+indices[:1])]
        tests.append(z.Or(z.And([x<1 for x in values]),
                          z.And([z.Or(x==0,x==1) for x in values])))
    return z.And(tests)

reject([z.And(c,gaps(sub)) for x,c in P for size in range(1,7)
        for sub in combinations(sorted(set(W)-set(x)),size)])
