"""Find flat quotients with a fixed local crown and hand at each face."""
from collections import defaultdict
from functools import lru_cache
from sage.all import QQ
from mirror_heptagon_reciprocal import requirements
from unrestricted_obtuse import ANGLES, verify_torus, equation


def offer(r,i):
    return tuple(sorted((k,r[k]) for k in ((i-1)%len(r),i,(i+1)%len(r))))


def lift(words,path,rings):
    """Propagate an oriented crown. Collapse equal placements up to translation."""
    mat = equation(frozenset(path))
    @lru_cache(maxsize=None)
    def heading(h,i,d):
        v = [0]*12 + [180*i*d+90*(1-d)]
        for j in ANGLES[h][1:i+1]:
            v[j] -= d
        for row in mat.basis_matrix():
            k = next(i for i,x in enumerate(row) if x)
            if v[k]:
                v[-1] += v[k]*row[-1]
                for i in range(k+1,12):
                    v[i] -= v[k]*row[i]
                v[k]=0
        return tuple(v)

    index=defaultdict(list)
    for h,cr in enumerate(rings):
        for r in cr:
            for i in range(len(r)):
                index[h,offer(r,i)].append(r)

    def visit(root):
        active=[(0,root,1,(0,)*13)]
        seen={active[0]:0}
        partners=[]
        for h,r,d,a in active:
            row=[]
            for l in range(len(r)):
                i=l if d==1 else len(r)-1-l
                t,j,s=r[i]
                options=index[requirements(words,h,r,i)]
                if len(options)!=1:
                    return None
                u=options[0]
                e=-s*d
                v=heading(h,i,d)
                w=heading(t,j,e)
                b=tuple(x+y-z for x,y,z in zip(a,v,w))
                b=b[:-1]+((b[-1]+180)-360*(QQ(b[-1]+180)/360).floor(),)
                key=(t,u,e,b)
                if key not in seen:
                    if len(seen)>=48: return None
                    seen[key]=len(active)
                    active.append(key)
                row.append([seen[key],j if e==1 else len(u)-1-j])
            partners.append(row)
        order=sorted(range(len(active)),key=lambda i:active[i][0])
        if sum(active[i][0] for i in order)*2!=len(order):
            return None
        hands=[active[i][2] for i in order]
        partners=[[[order.index(t),k] for t,k in partners[i]] for i in order]
        try:
            verify_torus(words,mat,hands,partners)
        except (AssertionError,AttributeError):
            return None
        return hands,partners
    for root in rings[0]:
        sol=visit(root)
        if sol: return sol
