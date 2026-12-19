"""Alternative expansion of the two depth-four cones, without ray Booleans."""
from functools import cache
from z3 import Real, And, Or, SolverFor, unsat

a = [Real("a"+str(i)) for i in range(10)]
words = "CDAXBAXCDB"
signs = ["+-+-++-+-+", "+-+--+-+--"]
ports = [(i,j) for i in range(10) for j in range(10)
         if i//5==j//5 and (i-j)%5 in (1,4)]

# (r,s) are the indices of the ray side and the other incident side.
def corner(p):
    r,s = p
    return r if (s-r)%5==1 else s

def val(p):
    return a[corner(p)]

def end(p):
    r,s = p
    return r,5*(r//5)+(2*r-s)%5

def test(p):
    return any(s[p[0]]==s[p[1]] for s in signs)

def possible(star,half):
    # read around the fan from the outer bank of the first sector
    for s in signs:
        chain = ''.join(s[i] for p in star for i in p)
        same = sum(x==y if i%2==0 else x!=y
                   for i,(x,y) in enumerate(zip(chain,chain[1:])))
        if same + ((chain[-1]==chain[0])==half)!=1:
            return False
    return True

def split(d,p,q):
    # p and q are ports at the remote ends of distinct starting slots.
    fixed = [s for s in signs if s[p[0]]==s[q[0]]]
    if not fixed and not test(p):
        return True
    return Or([And(val(p)+val(t)==1,expand(d,p[::-1],t[::-1]))
               for t in ports if all(s[p[0]]==s[t[0]] for s in fixed)
               and possible([p,t[::-1]],True)])

@cache
def expand(d,x,y):
    if d==0:
        return True
    p,q = end(x),end(y)
    if words[p[0]]!=words[q[0]]:
        return And(split(d-1,p,q),split(d-1,q,p))
    if not (test(p) or test(q)):
        return True
    ways = [val(p)+val(q)==1] if possible([p[::-1],q],True) else []
    for t in ports:
        if possible([p,t,q[::-1]],False):
            ways.append(And(val(p)+val(q)+val(t)==2,
                            expand(d-1,p[::-1],t),expand(d-1,q[::-1],t[::-1])))
    return Or(ways)

for n in range(1,5):
    solver = SolverFor('QF_LRA')
    for i,b in enumerate(a):
        solver.add(b>0,b<1,b+a[5*(i//5)+(i+1)%5]!=1)
    solver.add(sum(a[:5])==3,sum(a[5:])==3,a[0]+a[6]==1,a[1]+a[5]==1,
               a[4]+a[7]+a[8]!=2,expand(n,(0,1),(7,6)),expand(n,(2,1),(5,6)))
    result = solver.check()
    print(n,result)
assert result==unsat
