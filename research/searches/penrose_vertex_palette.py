"""Variable gain and arbitrary thin word over the thick length alphabet."""
from penrose_vertex_angles import *
from penrose_spoke_geometry import seams
def solve(b,restricted=False):
    h=max(b)
    m=cp_model.CpModel()
    thin=[m.new_int_var(0,h,'') for _ in range(5)]
    for x in thin[1:]:m.add(thin[0]<=x)
    m.add(thin[1]<=thin[4])
    if restricted==2:
        for x,t in zip(thin,b):m.add(x==t)
    if restricted==1:
        m.add_allowed_assignments(thin,[row for row in product(range(3),repeat=5) if sorted(row)!=[0,0,0,1,2]])
    sides={}
    for pair in seams.values():
        u=m.new_int_var(0,h,'')
        for x in pair:sides[x]=u
    g={}
    new={}
    for i in range(len(rhombs)):
        new[i]=m.new_int_var(0,h,'')
        flags=[]
        for j in range(4):
            g[i,j]=m.new_bool_var('')
            flags.append(g[i,j])
        m.add_exactly_one(flags)
        vals=[new[i]]+[sides[i,j] for j in range(4)]
        if rh[i][0]:
            rows=[]
            for w in (b,b[::-1]):
                for k in range(5):
                    a,*r=w[k:]+w[:k]
                    for j in range(4):
                        rows.append([a]+r[-j:]+r[:-j]+[int(u==j) for u in range(4)])
            m.add_allowed_assignments(vals+flags,rows)
        else:
            rot=[m.new_bool_var('') for _ in range(5)]
            m.add_exactly_one(rot)
            hand=m.new_bool_var('')
            for k,f in enumerate(rot):
                m.add(new[i]==thin[k]).only_enforce_if(f)
                for j,u in enumerate(flags):
                    for step,d in ((1,hand),(-1,~hand)):
                        for t in range(4):m.add(sides[i,(j+t)%4]==thin[(k+(1+t)*step)%5]).only_enforce_if(f,u,d)
    for star in board():
        bs=[]
        for chords in cuts(len(star)):
            if len(set(sum((list(e) for e in chords),[])))!=2*len(chords):continue
            f=m.new_bool_var('')
            bs.append(f)
            for k,x in enumerate(star):m.add(g[x]==int(any(k in e for e in chords))).only_enforce_if(f)
            for a,d in chords:m.add(new[star[a][0]]==new[star[d][0]]).only_enforce_if(f)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.max_deterministic_time=120
    r=solver.solve(m)
    print(b,restricted,solver.status_name(r),solver.response_proto.deterministic_time,flush=True)
    if r==cp_model.OPTIMAL:print([solver.value(x) for x in thin])
if __name__=='__main__':
    for w in ("00121","01012","00112","00012","00102"):solve(tuple(map(int,w)))
    for mode in (1,2):
        for w in ("00012","00102"):solve(tuple(map(int,w)),mode)
