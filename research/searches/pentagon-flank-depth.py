"""Finite two-sign paired-ray test for CDAXB / AXCDB. Units of pi."""
from itertools import product, combinations_with_replacement
from z3 import And, Bool, Implies, Or, Reals, Solver, unsat

slots = 'CDAXBAXCDB'
angles = Reals('p0 p1 p2 p3 p4 q0 q1 q2 q3 q4')
solver = Solver()
for a in angles:
    solver.add(a > 0, a < 1)
for word in (angles[:5], angles[5:]):
    solver.add(sum(word) == 3)
    for i in range(5):
        solver.add(word[i-1] + word[i] != 1)
solver.add(angles[0]+angles[6] == 1, angles[1]+angles[5] == 1,
           angles[4]+angles[7]+angles[8] != 2)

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
    return {'A':0, 'C':0, 'D':3, 'X':3, 'B':2}[slot(i)]


def agree(i):
    return 3 ^ col(i) ^ col(other(i))


def ok(*masks):
    return all(sum((n >> i) & 1 for n in masks) == 1 for i in (0,1))


def pair(d,i,j):
    if d == 0:
        return True
    return Bool('ray'+str(d)+str(sorted([i,j])))


def angle(i):
    return angles[i[0]]


def whole(d,i,j):
    # i,j are opposite ends from the tested ray start.
    a,b = other(i),other(j)
    if agree(i) == agree(j) == 0:
        return True
    cases = []
    if ok(agree(i), agree(j), 3 ^ col(a) ^ col(b)):
        cases.append(angle(i)+angle(j) == 1)
    for z in ports:
        if ok(agree(i), agree(j), agree(z), col(a)^col(z), col(b)^col(other(z))):
            cases.append(And(angle(i)+angle(j)+angle(z) == 2,
                             pair(d-1,a,z), pair(d-1,b,other(z))))
    return Or(cases)


def mismatch(d,i,j):
    # i is the far endpoint on this bank. j starts the other bank.
    a = other(i)
    cases = []
    fixed = 3 ^ col(i) ^ col(j)
    if not fixed and not agree(i):
        return True
    for z in ports:
        if (col(i)^col(z)) & fixed:
            continue
        if ok(agree(i), agree(z), 3 ^ col(i) ^ col(z), col(a)^col(other(z))):
            cases.append(And(angle(i)+angle(z) == 1, pair(d-1,a,other(z))))
    return Or(cases)


for d in range(1,5):
    for i,j in combinations_with_replacement(ports,2):
        if slot(i) == slot(j):
            rule = whole(d,far(i),far(j))
        else:
            rule = And(mismatch(d,far(i),j), mismatch(d,far(j),i))
        solver.add(Implies(pair(d,i,j),rule))
    result = solver.check(pair(d,(0,0),(6,1)), pair(d,(1,1),(5,0)))
    print(d,result)
assert result == unsat
