"""Independent integer-row and rational elimination replay, Python 3."""
from itertools import combinations_with_replacement, combinations, permutations, product
from fractions import Fraction as F




def rows(n):
    for seq in combinations_with_replacement(range(3), n):
        yield tuple(seq.count(i) for i in range(3))


def solve(*eqs):
    m = [list(map(F, (*r, v))) for r,v in eqs]
    for j in range(3):
        i = next((i for i in range(j,3) if m[i][j]),None)
        if i is None:
            return
        m[i],m[j] = m[j],m[i]
        m[j] = [x/m[j][j] for x in m[j]]
        for k in range(3):
            if k != j:
                m[k] = [x - m[k][j]*y for x,y in zip(m[k],m[j])]
    x,y,z = [r[-1] for r in m]
    if 0 <= x <= y <= z <= 1:
        return x,y,z


def strict(p):
    return p and 0 < p[0] < p[1] < p[2] < 1


def blend(a,b,t):
    return tuple(x+t*(y-x) for x,y in zip(a,b))



def dot(v,p):
    return sum(i*j for i,j in zip(v,p))


def allstars(p):
    # Half-fans doubled are full rows already.
    return list(v for n in range(3,2//p[0]+1) for v in rows(n) if dot(v,p)==2)


def words(p,c,q=None):
    letters=tuple(i for i in range(3) for _ in range(c[i]))
    for w in set(permutations(letters)):
        if all(p[w[i-1]]+p[w[i]]!=1 or (q is not None and q[w[i-1]]+q[w[i]]!=1) for i in range(5)):
            if w==min(v[j:]+v[:j] for v in (w,w[::-1]) for j in range(5)):
                yield w


def feasible(p,c,d):
    # Intersection of the star hull with the species line.
    # Projection to first two coordinates is injective on the star plane.
    stars=allstars(p)
    j=next(i for i in range(3) if c[i]!=d[i])
    def side(v):
        return (3*v[0]-2*c[0])*(d[1]-c[1])-(3*v[1]-2*c[1])*(d[0]-c[0])
    def fraction(v):
        return F(3*v[j]-2*c[j],2*(d[j]-c[j]))
    weights=[fraction(v) for v in stars if side(v)==0]
    for v,w in combinations(stars,2):
        a,b=side(v),side(w)
        if a*b<0:
            weights.append((a*fraction(w)-b*fraction(v))/(a-b))
    return weights and min(weights)<1 and max(weights)>0


def inventory():
    unequal=set()
    lines=set()
    walls=[((1,0,0),0),((0,0,1),1),((1,-1,0),0),((0,1,-1),0)]
    for s in rows(3):
        for c,d in combinations(rows(5),2):
            if min(i+j for i,j in zip(c,d)):
                p=solve((s,2),(c,3),(d,3))
                if strict(p):
                    unequal.add((p,c,d))
        for c in rows(5):
            if min(c):
                ends={solve((s,2),(c,3),wall) for wall in walls}-{None}
                if len(ends)==2 and strict(blend(*ends,F(1,2))):
                    lines.add((c,*sorted(ends)))
    print('unequal',len({p for p,c,d in unequal}),max(x.denominator for p,c,d in unequal for x in p),'lines',len(lines))
    bound=0
    events=set()
    essential=set()
    entries=set()
    good=[]
    free=0
    for c,a,b in sorted(lines):
        m=blend(a,b,F(1,2))
        bound=max(bound,2//m[0])
        persistent=set()
        for n in range(3,2//m[0]+1):
            for v in rows(n):
                L,R=dot(v,a),dot(v,b)
                if L==R:
                    if L==2:
                        persistent.add(v)
                elif min(L,R)<2<max(L,R) and L+R<=4:
                    p=blend(a,b,(2-L)/(R-L))
                    events.add(p)
                    signs=[dot(w,b)-dot(w,a) for w in allstars(p)]
                    if min(signs)<0<max(signs):
                        essential.add((c,p))
                        entries.add((c,a,b,p))
        if min(persistent)<=tuple(F(2*i,3) for i in c)<=max(persistent):
            free+=int(any(words(a,c,b)))
            good.append((c,a,b))
            ts=[v for v in rows(3) if dot(v,a)==dot(v,b)==2]
            assert len(ts)==1 and min(x-y for x,y in zip(c,ts[0]))>=0
    print("clean exceptions",sum(bool(list(words(p,c))) for c,p in essential))
    print('entries',len(entries),'free',free)
    print('good',len(good),'events',len(events),'bound',bound,'essential',len(essential),len({p for c,p in essential}))
    survivors=[(p,c,d) for p,c,d in sorted(unequal) if feasible(p,c,d)]
    clean=[(p,c,d) for p,c,d in survivors if list(words(p,c)) and list(words(p,d))]
    for S in (unequal,survivors,clean):
        print('points, inventories',len({p for p,c,d in S}),len(S))
    print('word pairs',sum(len(list(words(p,c)))*len(list(words(p,d))) for p,c,d in clean))
    return clean


if __name__=='__main__':
    inventory()
