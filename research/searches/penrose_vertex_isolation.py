"""Small independent dissection replay for the thin-face isolation test."""
from penrose_vertex_expand import board,rh
from itertools import combinations, product
from collections import defaultdict,deque

def options(star):
    n=len(star)
    paths=[(i,j) for i in range(n) for j in range(i+2,n) if (i,j)!=(0,n-1)]
    for count in range(n//2+1):
        for chords in combinations(paths,count):
            ends={x for e in chords for x in e}
            if len(ends)!=2*count:continue
            if any(a<c<b<d for (a,b),(c,d) in combinations(chords,2)):continue
            # A region lies on one side of each chord, including its endpoints.
            cells=[]
            for signs in product((0,1),repeat=count):
                region=[p for p in range(n) if all((a<=p<=b if sign else p<=a or p>=b)
                        for (a,b),sign in zip(chords,signs))]
                if len(region)>=3:cells.append(region)
            assert len(cells)==count+1
            mixed=[r for r in cells if sum(rh[star[p][0]][0]==0 for p in r)>=2]
            yield tuple((int(i in ends),sum(i in r for r in mixed)) for i in range(n))

stars=list(board())
indices=defaultdict(list)
for s,star in enumerate(stars):
    for k,(i,j) in enumerate(star):indices[i].append((s,k))
relevant={i for i,xs in indices.items() if not rh[i][0] and len(xs)==4 and all(sum(rh[j][0]==0 for j,k in stars[s])<2 or len(stars[s])>3 for s,k in xs)}
def check(domains,queue,require_contact=True):
    while queue:
        i=queue.popleft()
        xs=indices[i]
        sets=[set(row[k] for row in domains[s]) for s,k in xs]
        supports=[set() for _ in xs]
        for combo in product(*sets):
            gains,counts=zip(*combo)
            if sum(gains)>1 or (len(xs)==4 and sum(gains)!=1):continue
            if require_contact and not rh[i][0] and len(xs)==4 and sum(counts)<1:continue
            for sup,v in zip(supports,combo):sup.add(v)
        for (s,k),sup,vs in zip(xs,supports,sets):
            if not sup:return 1
            if sup==vs:continue
            domains[s]=[row for row in domains[s] if row[k] in sup]
            queue.extend(j for j,_ in stars[s] if j!=i)
    s=min((s for s,d in enumerate(domains) if len(d)>1),key=lambda s:(-sum(i in relevant for i,j in stars[s]),len(domains[s])),default=None)
    assert s is not None, "counterexample to isolation"
    nodes=1
    for row in domains[s]:
        copy=domains[:]
        copy[s]=[row]
        nodes+=check(copy,deque(i for i,j in stars[s]),require_contact)
    return nodes
if __name__=='__main__':
    assert len(relevant)==30
    for i in relevant:
        assert tuple(len(stars[s]) for _,s in sorted((stars[s][k][1],s) for s,k in indices[i])) in ((5,3,5,4),(4,5,3,5))
        assert sorted(len(stars[s]) for s,k in indices[i])==[3,4,5,5]
        assert all(sum(rh[j][0]==0 for j,k in stars[s])==(2 if len(stars[s])==5 else 1) for s,k in indices[i])
    print("tree nodes",check([list(options(s)) for s in stars],deque(indices)))
    assert all(len(s)==5 for s in stars if all(rh[i][0] for i,j in s))
    unsplit=[list(options(s)) if any(not rh[i][0] for i,j in s) else [next(options(s))] for s in stars]
    print("unsplit thick stars, tree nodes",check(unsplit,deque(indices),False))
