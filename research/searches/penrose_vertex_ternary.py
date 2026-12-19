"""Opposite arrangements on a level-six board, length labels only."""
from penrose_vertex_angles import *
from penrose_spoke_geometry import sun,sub,phi,norm,cross,sign
from functools import lru_cache

def patch(n):
    tris=sun()
    for _ in range(n):tris=sub(tris)
    paired=defaultdict(list)
    for c,A,B,C in tris:
        paired[frozenset((B,C))].append((c,A,B,C))
    seams=defaultdict(list)
    links=defaultdict(dict)
    faces=[]
    orient=lru_cache(None)(sign)
    for items in paired.values():
        if len(items)==1:continue
        (c,A,B,C),(d,D,E,F)=items
        assert (c,B,C)==(d,E,F)
        p=[A,B,D,C]
        if orient(cross(B-A,D-B))<0:p.reverse()
        i=len(faces)
        faces.append(c)
        for j,v in enumerate(p):
            x,y=p[(j+1)%4],p[j-1]
            assert orient(cross(x-v,y-v))>0 and norm(x-v)*phi**(2*n)==1
            seams[frozenset((v,x))].append((i,j))
            assert x not in links[v]
            links[v][x]=i,j,y
    stars=[]
    for link in links.values():
        if set(link)!={x for i,j,x in link.values()}:continue
        v=next(iter(link))
        s=[]
        for _ in link:
            i,j,v=link[v]
            s.append((i,j))
        assert len(set(s))==len(link)
        stars.append(s)
    return faces,seams,stars

def solve(data,words):
    faces,seams,stars=data
    m=cp_model.CpModel()
    edges={}
    for pair in seams.values():
        var=m.new_int_var(0,2,"")
        for x in pair:edges[x]=var
    g={}
    new={}
    for i,t in enumerate(faces):
        new[i]=m.new_int_var(0,2,"")
        for j in range(4):g[i,j]=m.new_bool_var("")
        rows=[]
        for w in (words[t],words[t][::-1]):
            for k in range(5):
                a,*r=list(map(int,w[k:]+w[:k]))
                for j in range(4):rows.append([a]+r[-j:]+r[:-j]+[int(u==j) for u in range(4)])
        m.add_allowed_assignments([new[i]]+[edges[i,j] for j in range(4)]+[g[i,j] for j in range(4)],rows)
    for star in stars:
        bs=[]
        for chords in cuts(len(star)):
            if len(set(sum((list(e) for e in chords),[])))!=2*len(chords):continue
            f=m.new_bool_var("")
            bs.append(f)
            for k,x in enumerate(star):m.add(g[x]==int(any(k in e for e in chords))).only_enforce_if(f)
            for a,d in chords:m.add(new[star[a][0]]==new[star[d][0]]).only_enforce_if(f)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.max_deterministic_time=90
    r=solver.solve(m)
    print(len(faces),words,solver.status_name(r),solver.response_proto.deterministic_time,flush=True)
if __name__=="__main__":
    data=patch(6)
    solve(data,("00012","00102"))
    solve(data,("00102","00012"))
