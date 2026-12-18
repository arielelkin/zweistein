"""Balanced rank-ten systems with several merged labels in the projection."""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations, combinations_with_replacement
from math import gcd, lcm
from unit_projection import project, support
from unit_projection_lift import canonical


@lru_cache(None)
def compositions(n, k):
    return [tuple(y-x for x,y in zip((0,)+s,s+(n,)))
            for s in combinations(range(1,n), k-1)]


def multiplicities(n, q):
    for growth in combinations_with_replacement([j for j,x in enumerate(n) if x>1], q):
        sizes = tuple(1+growth.count(i) for i in range(len(n)))
        if any(s>c for s,c in zip(sizes,n)):
            continue
        for parts in product(*(compositions(c,s) for s,c in zip(sizes,n))):
            if parts <= tuple(t[::-1] for t in parts):
                yield parts


def primitives(r):
    s = gcd(*r)
    if s==0:
        return r
    if next(x for x in r if x)<0:
        s = -s
    return tuple(x//s for x in r)


def eliminate(r, basis):
    for pivot,row in basis:
        a = r[pivot]
        if a:
            r = tuple(row[pivot]*x-a*y for x,y in zip(r,row))
    return primitives(r)


def expand(labels, star):
    first,second,third = (labels[i] for i in star)
    return tuple((a,b,c) for a,b,c in product(first,second,third) if a<=b<=c)


def bases(v,n,e,labels):
    # Choose n and s-2 independent collapsed rows. Trying the omission of a
    # row requires recalculating the support, with rank s-1 still necessary.
    remove = max(range(len(v)), key=lambda a:abs(v[a]))
    order = [i for i in range(len(v)) if i!=remove]
    free = len(order)
    start = tuple(n[i] for i in order)
    es = sorted(e,key=lambda r:len(expand(labels,r)))
    rows = {r:tuple(r.count(i) for i in order) for r in es}

    def visit(live, selected, mat, offset):
        if len(mat)==free:
            yield order, selected, live
            return
        for pos in range(offset,len(es)):
            t = es[pos]
            if t not in live:
                continue
            r = eliminate(rows[t], mat)
            if not any(r):
                continue
            pivot = next(i for i,x in enumerate(r) if x)
            yield from visit(live, selected+(t,), mat+((pivot,r),), pos+1)
            active = support(n,[s for s in live if s!=t])
            if not active or not active[0] or not set(selected).issubset(active[1]):
                return
            live = active[1]
    yield from visit(es, (), ((0,start),), 0)


def lift_forms(n,parts,labels,order,selected,q):
    # Solve the collapsed equations plus the multiplicity equation,
    # leaving sorted positive gaps as the only variables.
    offsets = []
    section = []
    for i,grp in enumerate(labels):
        for j in grp:
            section.append(i)
            offsets.append(tuple(int(grp[0]-i<=h<j-i) for h in range(q)))
    mult = [t for block in parts for t in block]
    total = tuple(sum(a*b for a,b in zip(column,mult)) for column in zip(*offsets))
    size = len(order)
    mat = [tuple(n[i] for i in order)+total]
    for r in selected:
        a,b,c = (offsets[i] for i in r)
        lhs = tuple(sum(section[j]==i for j in r) for i in order)
        mat.append(lhs+tuple(x+y+z for x,y,z in zip(a,b,c)))
    for i in range(size):
        k = next(k for k in range(i,size) if mat[k][i])
        mat[i],mat[k] = mat[k],mat[i]
        p = mat[i]
        for j in range(size):
            w = mat[j]
            if j!=i and w[i]:
                mat[j] = tuple(x*p[i]-w[i]*y for x,y in zip(w,p))
    D = lcm(*(r[i] for i,r in enumerate(mat)))
    forms = [(0,)*q]*len(n)
    for i,r in enumerate(mat):
        forms[order[i]] = tuple(-x*D//r[i] for x in r[size:])
    return [tuple(x+y*D for x,y in zip(forms[i],off)) for i,off in zip(section,offsets)]


def better(A,q):
    # An eligible direction losing fewer labels is checked elsewhere.
    # Require a nonzero killed vector here to guarantee eligibility.
    for a,b,_ in A:
        if not (a or b):
            continue
        values = {a*y-b*x for x,y,t in A}
        if len(values)>len(A)-q and len(set(map(abs,values)))<=9:
            return True
    return False


def solve(m,q,data):
    sizes = Counter()
    found = set()
    for v,n,e,f in data:
        if not f or len(v)+q>12:
            continue
        e = [tuple(s) for s in e]
        for parts in multiplicities(n,q):
            sizes['part'] += 1
            labels = []
            j = 0
            for t in parts:
                labels.append(tuple(range(j,j+len(t))))
                j += len(t)
            us = [x for x,t in zip(v,parts) for _ in t]
            mult = [x for t in parts for x in t]
            for order,selected,live in bases(v,n,e,labels):
                sizes['base'] += 1
                expanded = [s for row in live for s in expand(labels,row)]
                seen = set()
                for picked in product(*(expand(labels,s) for s in selected)):
                    sizes['total'] += 1
                    forms = lift_forms(n,parts,labels,order,picked,q)
                    rows = sparse_forms(forms,expanded)
                    for gap in forced_rays(q,rows):
                        assert min(gap)>0
                        sizes['gap'] += 1
                        y = primitives(tuple(sum(x*t for x,t in zip(r,gap)) for r in forms))
                        if y in seen:
                            continue
                        seen.add(y)
                        A = tuple(zip(us,y,mult))
                        if better(A,q):
                            continue
                        zero = [s for s in expanded if not sum(y[i] for i in s)]
                        if support(mult,zero):
                            sizes['pass'] += 1
                            found.add(canonical(A))
    sizes['count'] = len(found)
    print(m,q,sizes,flush=True)
    return dict(sizes),found


def sparse_forms(forms,expanded):
    # Divide by a positive gcd only. Opposite oriented equations must
    # remain distinct until we have used the balance condition.
    rows = set()
    for i,j,k in expanded:
        u = tuple(x+y+z for x,y,z in zip(forms[i],forms[j],forms[k]))
        if min(u)<0<max(u):
            h = gcd(*u)
            rows.add(tuple(x//h for x in u))
    return rows


def forced_rays(q,rows):
    # The true equations must span a hyperplane through a positive point
    # AND admit a strictly positive linear dependence. Therefore the column
    # at each remaining gap must take both signs in true equations as long
    # as at least two gap variables remain.
    def visit(free, left, mat):
        if len(free)==1:
            D = lcm(*(w[p] for p,w in mat))
            k, = free
            v = [D]*q
            for p,w in mat:
                v[p] = -w[k]*D//w[p]
            yield tuple(v)
            return
        if len(left)<len(free):
            return
        i = min(free,key=lambda j:min(sum(r[j]>0 for r in left),sum(r[j]<0 for r in left)))
        pos = sorted(r for r in left if r[i]>0)
        neg = sorted(r for r in left if r[i]<0)
        chosen = pos if len(pos)<=len(neg) else neg
        for row in chosen:
            left.remove(row)
            v = row if row[i]>0 else tuple(-x for x in row)
            d = v[i]
            out = set()
            for u in left:
                c = u[i]
                if not c:
                    out.add(u)
                else:
                    w = tuple(d*x-c*y for x,y in zip(u,v))
                    if min(w)<0<max(w):
                        h = gcd(*w)
                        out.add(tuple(x//h for x in w))
            basis = []
            for p,r in mat:
                a = r[i]
                if a:
                    r = tuple(d*x-a*y for x,y in zip(r,v))
                    if min(r)>=0:
                        break
                    h = gcd(*r)
                    r = tuple(x//h for x in r)
                basis.append((p,r))
            else:
                basis.append((i,v))
                yield from visit(tuple(p for p in free if p!=i),out,basis)
    yield from visit(tuple(range(q)),rows,[])
