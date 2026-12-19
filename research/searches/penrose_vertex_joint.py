"""Joint exact length labels and bounded integer angle feasibility."""
from penrose_vertex_angles import *
from penrose_spoke_geometry import seams

def solve(words):
    m=cp_model.CpModel()
    cap=10*5**2*7**8
    h=m.new_int_var(1,cap,"")
    native=[[m.new_int_var(1,cap-1,"") for _ in range(5)] for _ in words]
    for w in native:
        m.add(sum(w)==3*h)
        for a,b in zip(w,w[1:]+w[:1]):
            m.add(a<h)
            m.add(a+b!=h)
    sides={}
    for pair in seams.values():
        u=m.new_int_var(0,2,"")
        for x in pair:sides[x]=u
    g={}
    new={}
    slot={}
    for i in range(len(rhombs)):
        t=rh[i][0]
        w=words[t]
        new[i]=m.new_int_var(0,2,"")
        for j in range(4):
            g[i,j]=m.new_bool_var("")
            slot[i,j]=[m.new_int_var(0,cap-1,"") for _ in range(2)]
        code=[m.new_bool_var("") for _ in range(10)]
        m.add_exactly_one(code)
        m.add_exactly_one([g[i,j] for j in range(4)])
        rows=[]
        for k,f in enumerate(code):
            step=1 if k<5 else -1
            r=[int(w[(k+u*step)%5]) for u in range(5)]
            angles=[native[t][(k+u*step+(step<0))%5] for u in range(5)]
            for j in range(4):
                rows.append([r[0]]+[r[(u-j)%4+1] for u in range(4)]+
                           [int(j==u) for u in range(4)]+[int(u==k) for u in range(10)])
                for u in range(4):
                    m.add(slot[i,(j+u)%4][0]==angles[u+bool(u)]).only_enforce_if(f,g[i,j])
                m.add(slot[i,j][1]==angles[1]).only_enforce_if(f,g[i,j])
        m.add_allowed_assignments([new[i]]+[sides[i,j] for j in range(4)]+[g[i,j] for j in range(4)]+code,rows)
    for star in board():
        bs=[]
        dis=[d for d in cuts(len(star)) if len(set(sum((list(e) for e in d),[])))==2*len(d)]
        for chords,(p,groups) in zip(dis,regions(len(star)),strict=True):
            f=m.new_bool_var("")
            bs.append(f)
            for k,x in enumerate(star):m.add(g[x]==p[k]).only_enforce_if(f)
            for a,d in chords:m.add(new[star[a][0]]==new[star[d][0]]).only_enforce_if(f)
            for group in groups:
                m.add(sum(slot[star[k]][r] for k,r in group)==2*h).only_enforce_if(f)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.max_deterministic_time=90
    r=solver.solve(m)
    print(words,solver.status_name(r),solver.response_proto.deterministic_time,flush=True)
    if r==cp_model.OPTIMAL: print(solver.value(h),[[solver.value(x) for x in w] for w in native])
if __name__=="__main__":
    solve(("00012","00102"))
    solve(("00102","00012"))
