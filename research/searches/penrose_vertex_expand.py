"""Incidence realizability on a Penrose rhombus patch by vertex splitting."""
from penrose_spoke_geometry import rhombs,rh
from collections import defaultdict, Counter
from itertools import product
from ortools.sat.python import cp_model

def cuts(n):
    # Dissections of cyclic n-gon by noncrossing interior diagonals
    def rec(options, current):
        yield current
        for t,(a,b) in enumerate(options):
            yield from rec([(c,d) for c,d in options[t+1:] if not (a<c<b<d)],current+[(a,b)])
    yield from rec([(i,j) for i in range(n) for j in range(i+2,n) if (i,j)!=(0,n-1)],[])

def board():
    links=defaultdict(dict)
    for i,p in enumerate(rhombs):
        for j,a in enumerate(p):
            links[a][p[(j+1)%4]]=i,j,p[j-1]
    for v in links.values():
        if set(v)!={r for i,j,r in v.values()}:
            continue
        r=next(iter(v))
        star=[]
        for _ in v:
            i,j,r=v[r]
            star.append((i,j))
        assert len(set(star))==len(v)
        yield star

def incidence(m, k, l):
    counts={}
    for i in range(len(rhombs)):
        n=(k,l)[rh[i][0]]
        slots=[m.new_int_var(0,n,'') for _ in range(4)]
        counts.update({(i,j):x for j,x in enumerate(slots)})
        m.add(sum(slots)==n)
    for star in board():
        options=[]
        for d in cuts(len(star)):
            deg=Counter(p for ab in d for p in ab)
            options.append([deg[p] for p in range(len(star))])
        m.add_allowed_assignments([counts[x] for x in star],options)
    return counts

def main():
    bounds={(i,j):len(s)-3 for s in board() for i,j in s}
    caps=[]
    for t in range(2):
        cap,i=min((sum(bounds[i,j] for j in range(4)),i)
                  for i in range(len(rhombs)) if rh[i][0]==t
                  and all((i,j) in bounds for j in range(4)))
        print("species",t,"cap",cap,"face",i)
        caps.append(cap)
    for k,l in product(*(range(1,x+1) for x in caps)):
        m=cp_model.CpModel()
        incidence(m,k,l)
        s=cp_model.CpSolver()
        s.parameters.num_search_workers=1
        print(k,l,s.status_name(s.solve(m)))

if __name__=="__main__":
    main()
