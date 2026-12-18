"""Cross-check seven-row placement counts and all endpoint survivors before angle gates."""
from collections import Counter
from itertools import permutations, product, combinations_with_replacement
from math import factorial, prod
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'searches'))
from sage.all import matrix, vector, QQ, Polyhedron
from unit_seven import forms, columns, representatives, TARGET
from unit_star_rank import maps, change
from unit_star_cost import residual
from obtuse_four_oriented import Vertices, union, NEXT, PREV, peel

ABC=range(12)
ALL=list(combinations_with_replacement(ABC,3))


def expand(k,r):
    # Unlabelled row orbits. Check the labelled mass against inclusion-exclusion.
    mass=0
    positive=set()
    seen=set()
    for c in columns(k,r):
        if c in seen:
            continue
        rows=tuple(tuple(j for j,t in enumerate(c) for _ in range(t.count(i))) for i in range(r))
        if len(set(rows))<r:
            continue
        images={tuple(sorted(tuple(sorted(p[i] for i in t)) for t in c)) for p in permutations(range(r))}
        seen.update(images)
        labelled=len(images)*factorial(k)//prod(factorial(n) for n in Counter(c).values())
        assert labelled%factorial(r)==0
        mass+=labelled//factorial(r)
        M=matrix(QQ,[[t.count(i) for t in rows] for i in range(k)])
        if M.rank()==r and M.augment(vector(QQ,[1]*k)).rank()==r:
            w=M.solve_right(vector(QQ,[1]*k))
            if min(w)>0:
                positive.add((rows,labelled//factorial(r)))
    assert mass==residual(k,r)
    out=list(forms(k,r,Counter()))
    assert positive=={(rows[:r],factorial(k)//len(g)) for rows,g in out}
    print('mass',k,mass,'positive',len(positive),sum(n for _,n in positive),flush=True)
    return out


def unsigned():
    def bit(i,j):
        return 1 << (12*max(i,j)+min(i,j))
    have=[[[bit(i,j)|bit(i,k)|bit(j,k) for k in ABC] for j in ABC] for i in ABC]
    def wants(i,j,k):
        return [bit(NEXT[x]%12,PREV[y]%12)|bit(NEXT[y]%12,PREV[z]%12)|bit(NEXT[z]%12,PREV[x]%12)
                for x,y,z in product((i,12+i),(j,12+j),(k,12+k))]
    seek=[[[wants(i,j,k) for k in ABC] for j in ABC] for i in ABC]
    return have,seek


def audit():
    saved=json.loads(TARGET.read_text())
    V=Vertices('0'*12)
    have,seek=unsigned()
    for k,r in [(3,4),(6,5),(9,6)]:
        expected=Counter(tuple(t) for t in saved[str(k)]['passed'])
        c=Counter()
        for raw,sym in expand(k,r):
            M=matrix(QQ,[[t.count(i) for i in ABC] for t in raw])
            K=M.right_kernel_matrix().transpose().rows()
            legal=[(i,j,l) for i,j,l in ALL if not K[i]+K[j]+K[l]]
            seen=set()
            excluded=set()
            for u in representatives(k,sym):
                key=change(raw[:r],u)
                assert key not in seen
                seen.add(key)
                for d in maps(k):
                    c['placed']+=1
                    g=tuple(d[i] for i in u)+d[k:]
                    m=0
                    for i,j,l in legal:
                        m|=have[g[i]][g[j]][g[l]]
                    for i,j,l in reversed(raw):
                        for x in seek[g[i]][g[j]][g[l]]:
                            if x&m==x:
                                break
                        else:
                            break
                    else:
                        c['unsigned']+=1
                        need=change(raw,g)
                        allow=change(legal,g)
                        reduced=V.prune(union(V.eq[t] for t in allow))
                        if not all(V.eq[t]&reduced for t in need):
                            continue
                        c['oriented']+=1
                        rep=tuple(''.join(format(i,'x') for i in t) for t in need)
                        if expected[rep]:
                            expected[rep]-=1
                            c['saved']+=1
                            continue
                        # Independently test non-saved systems for an open angle obstruction.
                        p=tuple(i for i in ABC if g[i]<5)
                        if p not in excluded:
                            E=[[-1]+[t.count(i) for i in ABC] for t in raw]+[[-1]+[int(i in p) for i in ABC]]
                            I=[[0]+list(row) for row in matrix.identity(QQ,12)]
                            B=Polyhedron(eqns=E,ieqs=I)
                            assert B.is_empty() or any(all(v[i]==0 for v in B.vertices()) for i in ABC), (raw,p)
                            excluded.add(p)
                        c['impossible']+=1
            assert len(seen)*len(sym)==factorial(k)
        assert not +expected
        print(k,c,flush=True)


if __name__=='__main__':
    audit()
