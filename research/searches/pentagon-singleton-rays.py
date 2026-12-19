"""Exact four-level test for singleton discrepancies. Units pi, corners after sides."""
from itertools import product, combinations_with_replacement
from z3 import And, Bool, Implies, Or, Reals, Solver, unsat, sat
import sys
U = {a:int(b) for a,b in zip("XABCD","0"+sys.argv[1])}
L = 4
slots = 'AXBCDXCABD'
angles = Reals('p0 p1 p2 p3 p4 q0 q1 q2 q3 q4')
solver = Solver()
from functools import cache
@cache
def eq(n,*sides):
 return sum(angles[i[0]] for i in sides)==n
for a in angles:
    solver.add(a > 0, a < 1)
for word in (angles[:5], angles[5:]):
    solver.add(sum(word) == 3)
    for i in range(5):
        solver.add(word[i-1] + word[i] != 1)
ports = list(product(range(10), range(2)))
def other(i):
    return i[0], 1-i[1]
def far(i):
    c,k = i
    return (c+2*k-1)%5 + 5*(c//5), 1-k
def slot(i):
    c,k = i
    return slots[(c+k)%5 + 5*(c//5)]
def col(i):return U[slot(i)]
def agree(i):return i[0] in (3,7)
@cache
def pair(d,i,j):
    if d == 0:return True
    return Bool('ray'+str(d)+str(sorted([i,j])))
def whole(d,i,j):
    a,b = other(i),other(j)
    cases=[]
    if not agree(i) and not agree(j):
        for z in ports:
            if agree(z) or col(z)!=col(a):continue
            if col(other(z))!=col(b):
                cases.append(And(eq(1,i,j,z),pair(d-1,a,z)))
            for w in ports:
                if not agree(w) and col(w)==col(other(z)) and col(other(w))==col(b):
                    cases.append(And(eq(2,i,j,z,w),
                        pair(d-1,a,z),pair(d-1,other(z),w),pair(d-1,b,other(w))))
    if agree(i)+agree(j)+(col(a)==col(b))==1:
        cases.append(eq(1,i,j))
    for z in ports:
        if sum((agree(i), agree(j), agree(z), col(a)^col(z), col(b)^col(other(z))))==1:
            cases.append(And(eq(2,i,j,z),
                             pair(d-1,a,z), pair(d-1,b,other(z))))
    return Or(cases)
def mismatch(d,i,j):
    a = other(i)
    cases = []
    fixed = col(i)==col(j)
    if not fixed and not agree(i):
        for z,w in product(ports,repeat=2):
            if not agree(z) and not agree(w) and col(z)==col(a) and col(w)==col(other(z)) and col(other(w))!=col(i):
                cases.append(And(eq(1,i,z,w),
                                  pair(d-1,a,z),pair(d-1,other(z),w)))
    for z in ports:
        if (col(i)^col(z)) and fixed:continue
        if sum((agree(i), agree(z), col(i)==col(z), col(a)^col(other(z))))==1:
            cases.append(And(eq(1,i,z), pair(d-1,a,other(z))))
    return Or(cases)
for d in range(1,L+1):
    for i,j in combinations_with_replacement(ports,2):
        if slot(i) == slot(j):
            rule = Or(whole(d,far(i),far(j)),whole(d,far(j),far(i)))
        else:
            rule = And(mismatch(d,far(i),j), mismatch(d,far(j),i))
        solver.add(Implies(pair(d,i,j),rule))
# transverse ports used by internal states
states=[p for p in ports if not agree(p) and not agree(far(other(p)))]
def reverse(p):return other(far(other(p)))
assert len(states)==12
def ok(i,j):
    if i==j:return False
    a,b=i,reverse(j)
    if col(other(a))!=col(other(b)) or col(a)!=col(b):return False
    if slot(a)!=slot(b) and (agree(far(a)) or agree(far(b))):return False
    return True
def cycles(start,seq):
    for j in states:
        if j<start or not ok(seq[-1],j):continue
        if j==start: yield tuple(seq)
        elif j not in seq:yield from cycles(start,seq+[j])
def key(seq):
    rev=[reverse(x) for x in seq[::-1]]
    k=rev.index(min(rev))
    return min(seq,tuple(rev[k:]+rev[:k]))
def counts(seq):return ''.join(sorted(slot(other(x)) for x in seq))
def feasible(*query):
    result=solver.check(*query)
    assert result in (sat,unsat)
    return result==sat
good={(a,j) for a,j in product(states,repeat=2) if ok(a,j) and feasible(pair(L,a,reverse(j)),eq(1,a,reverse(j)))}
print(len(good),flush=True)
ok=lambda a,j:(a,j) in good
candidates=sorted({key(seq) for x in states for seq in cycles(x,[x])},key=lambda p:(len(p),p))
print(sys.argv[1],L,len(candidates),flush=True)
for seq in candidates:
    query=[And(pair(L,a,reverse(j)),eq(1,a,reverse(j))) for a,j in zip(seq,seq[1:]+seq[:1])]
    result=solver.check(*query)
    if result==sat:
        print(counts(seq),seq,flush=True)
        assert sys.argv[1]=='0001' and counts(seq)=='CX'
        assert solver.check(*query,4*(angles[7]+angles[8])<5)==unsat
    else:assert result==unsat
print('done',flush=True)
