"""One sign, four levels, and degenerations for AXBCD / YCABD. Units of pi."""
from itertools import product, combinations_with_replacement
from z3 import And, Bool, Implies, Or, Reals, Solver, unsat

slots = 'AXBCDYCABD'
angles = Reals('p0 p1 p2 p3 p4 q0 q1 q2 q3 q4')
limit=Reals(" ".join("t"+str(i) for i in range(10)))
solver = Solver()
for x in limit:solver.add(x>=0,x<=1)
solver.add(sum(limit[:5])==3,sum(limit[5:])==3)
def eq(n,*sides):
 return And(sum(angles[i[0]] for i in sides)==n,sum(limit[i[0]] for i in sides)==n)
for a in angles:
    solver.add(a > 0, a < 1)
for word in (angles[:5], angles[5:]):
    solver.add(sum(word) == 3)
    for i in range(5):
        solver.add(word[i-1] + word[i] != 1)
# A port (c,k) chooses preceding (0) or following (1) side at corner c.
ports = list(product(range(10), range(2)))


def other(i):
    return i[0], 1-i[1]


def far(i):
    c,k = i
    return (c+2*k-1)%5 + 5*(c//5), 1-k


def slot(i):
    c,k = i
    return slots[(c+k)%5 + 5*(c//5)]


def col(i):
    # A set bit means negative on the corresponding test.
    return {'A':0, 'C':3, 'D':3, 'X':3, 'B':0,'Y':0}[slot(i)]


def agree(i):
    return 3 ^ col(i) ^ col(other(i))


def ok(*masks):
    return all(sum((n >> i) & 1 for n in masks) == 1 for i in (0,1))


def pair(d,i,j):
    if d == 0:
        return True
    return Bool('ray'+str(d)+str(sorted([i,j])))



def whole(d,i,j):
    # i,j are opposite ends from the tested ray start.
    a,b = other(i),other(j)
    cases=[]
    if agree(i)==agree(j)==0:
        for z in ports:
            if agree(z) or col(z)!=col(a):continue
            if col(other(z))!=col(b):
                cases.append(And(eq(1,i,j,z),Or(pair(d-1,a,z),pair(d-1,b,z))))
            if col(other(z))!=col(b):
                for w in ports:
                    if not agree(w) and col(w)==col(other(z)):
                        cases.append(And(eq(2,i,j,z,w),
                            pair(d-1,a,z),pair(d-1,other(z),w),pair(d-1,b,other(w))))

    if ok(agree(i), agree(j), 3 ^ col(a) ^ col(b)):
        cases.append(eq(1,i,j))
    for z in ports:
        if ok(agree(i), agree(j), agree(z), col(a)^col(z), col(b)^col(other(z))):
            cases.append(And(eq(2,i,j,z),
                             pair(d-1,a,z), pair(d-1,b,other(z))))
    return Or(cases)


def mismatch(d,i,j):
    # i is the far endpoint on this bank. j starts the other bank.
    a = other(i)
    cases = []
    fixed = 3 ^ col(i) ^ col(j)
    if not fixed and not agree(i):
        for z,w in product(ports,repeat=2):
            if not agree(z) and not agree(w) and col(z)==col(a) and col(w)==col(i):
                cases.append(And(eq(1,i,z,w),
                                  pair(d-1,a,z),pair(d-1,other(z),w)))
    for z in ports:
        if (col(i)^col(z)) & fixed:
            continue
        if ok(agree(i), agree(z), 3 ^ col(i) ^ col(z), col(a)^col(other(z))):
            cases.append(And(eq(1,i,z), pair(d-1,a,other(z))))
    return Or(cases)


for d in range(1,5):
    for i,j in combinations_with_replacement(ports,2):
        if slot(i) == slot(j):
            rule = whole(d,far(i),far(j))
        else:
            rule = And(mismatch(d,far(i),j), mismatch(d,far(j),i))
        solver.add(Implies(pair(d,i,j),rule))


def possible(labs):
 t=[]
 for k in [0,5]:
    active=[i for i in range(5) if slots[i+k] in labs]
    if not active:continue
    g=[]
    for i,j in zip(active,active[1:]+[active[0]+5]):
        g.append(sum(1-limit[k+l%5] for l in range(i,j)))
    t.append(Or(And(*[h<1 for h in g]),
                      And(*[Or(h==0,h==1) for h in g])))
 return And(t)

ends=[(0,1),(4,0),(1,0),(2,1),(5,1),(9,0)]
neg=[(5,0),(6,1),(9,1),(8,0),(1,1),(0,0)]
from itertools import permutations
def cycles(ports):
 for n in range(2,7):
    for seq in permutations(range(6),n):
        if seq[0]!=min(seq):continue
        conditions=[]
        for i,j in zip(seq,seq[1:]+seq[:1]):
            a,b=ports[i],ports[j^1]
            if slot(a)!=slot(b) and (agree(far(a)) or agree(far(b))):break
            conditions.extend([eq(1,a,b),pair(4,a,b)])
        else:yield seq,And(conditions)
P=dict(cycles(ends))
N=dict(cycles(neg))

from collections import Counter
def counts(seq,ports):
    return Counter(slot(other(ports[i])) for i in seq)

print("cycle lists",len(P),len(N),flush=True)
# No two different count ratios among positive cycles.
# Use exact cross multiplication on counts, without numerical division.
different=[]
for a,b in combinations_with_replacement(P,2):
    if any(counts(a,ends)[x]*len(b)!=counts(b,ends)[x]*len(a) for x in "ABY"):
        different.append(And(P[a],P[b]))
def reject(*conditions):
    result=solver.check(*conditions)
    print(result,flush=True)
    assert result==unsat
print("different proportions",len(different))
reject(Or(different))
# Exclude simultaneous opposite cycles except the orbit of the sample.
base=(6,4,7,6,1,2,2,7,6,7)
# Instead generate the symmetry orbit by cycling the letter names.
from itertools import permutations
def orbit():
 for perm in permutations("ABCDXY"):
    f=dict(zip("ABCDXY",perm))
    idx=[]
    for word in (slots[:5],slots[5:]):
        sub="".join(f[q] for q in word)
        for j in (0,5):
            for start in range(5):
                for sign in (-1,1):
                    pos=[j+(start+k*sign)%5 for k in range(5)]
                    if "".join(slots[i] for i in pos)==sub:
                        idx.extend(pos if sign==1 else pos[1:]+pos[:1])
    if len(idx)==10:yield tuple(base[k] for k in idx)
special=set(orbit())
print("sample orbit",len(special))
reject(Or(list(P.values())),Or(list(N.values())),
       *[Or([8*t!=v for t,v in zip(angles,vec)]) for vec in sorted(special)])
# A vanishing cycle can have no surviving normalized slot set.
cases=[]
for seq,c in P.items():
    labs=sorted(set(slots)-set(counts(seq,ends)))
    for n in range(1,1<<len(labs)):
        remain={x for j,x in enumerate(labs) if n&(1<<j)}
        cases.append(And(c,possible(remain)))
print("vanishing cases",len(cases))
reject(Or(cases))
