from penrose_vertex_expand import cuts,cp_model
from penrose_spoke_geometry import sun,sub
from collections import defaultdict, Counter

def patch(n):
    tris=sun()
    for _ in range(n): tris=sub(tris)
    paired=defaultdict(list)
    for c,A,B,C in tris:
        paired[c,B,C].append(A)
    links=defaultdict(list)
    faces=[]
    for (c,B,C),apices in paired.items():
        if len(apices)==1: continue
        A,D=apices
        i=len(faces)
        p=[A,B,D,C]
        faces.append(c)
        for j,v in enumerate(p):
            links[v].append((i,p[j-1],p[(j+1)%4]))
    stars=[]
    for star in links.values():
        d=defaultdict(list)
        for i,a,b in star:
            d[a].append((i,b))
            d[b].append((i,a))
        if min(map(len,d.values()))==1: continue
        a=next(iter(d))
        s=[]
        for _ in star:
            i,a=next((i,b) for i,b in d[a] if i not in s)
            s.append(i)
        stars.append(s)
    return faces,stars

def run(n):
    faces,stars=patch(n)
    print(n,len(faces),Counter(map(len,stars)),flush=True)
    m=cp_model.CpModel()
    inc=defaultdict(list)
    for s in stars:
        xs=[m.new_bool_var('') for _ in s]
        for x,i in zip(xs,s):inc[i].append(x)
        rows=[]
        for d in cuts(len(s)):
            deg=Counter(p for ab in d for p in ab)
            if max(deg.values(),default=0)<=1:rows.append([deg[p] for p in range(len(s))])
        m.add_allowed_assignments(xs,rows)
    for xs in inc.values():
        if len(xs)==4:m.add_exactly_one(xs)
        else:m.add_at_most_one(xs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    print(solver.status_name(solver.solve(m)),flush=True)
if __name__=='__main__':
    for n in (6,7,8):run(n)
