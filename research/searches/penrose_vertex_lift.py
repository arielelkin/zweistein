from penrose_vertex_expand import *
def solve(scale):
    m=cp_model.CpModel()
    counts={}
    edges={(i,j):m.new_int_var(0,3,'') for i in range(len(rhombs)) for j in range(4)}
    words=[]
    for t in range(2):
        words.append([m.new_int_var(0,3,'') for _ in range(4)])
        m.add_modulo_equality(2*scale%4,sum(words[t]),4)
        m.add(words[t][1]<=words[t][3])
    for i in range(len(rhombs)):
        slots=[m.new_bool_var('') for _ in range(4)]
        counts.update({(i,j):x for j,x in enumerate(slots)})
        m.add_exactly_one(slots)
        hand=m.new_bool_var('')
        for j in range(4):
            for k,x in enumerate(words[rh[i][0]]):
                m.add(edges[i,(j+k)%4]==x).only_enforce_if(slots[j],hand)
                m.add(edges[i,(j-k)%4]==x).only_enforce_if(slots[j],~hand)
    for star in board():
        m.add_modulo_equality(2*scale%4,sum(edges[x] for x in star),4)
        options=[]
        for d in cuts(len(star)):
            deg=Counter(p for ab in d for p in ab)
            options.append([deg[p] for p in range(len(star))])
        m.add_allowed_assignments([counts[x] for x in star],options)
    s=cp_model.CpSolver()
    s.parameters.num_search_workers=1
    s.parameters.max_deterministic_time=20
    parities=[]
    for x in sum(words,[]):
        y=m.new_bool_var('')
        m.add_modulo_equality(y,x,2)
        parities.append(y)
    if not scale: m.add_bool_or(parities)
    for _ in range(20):
        r=s.solve(m)
        if r!=cp_model.OPTIMAL:
            print(scale,s.status_name(r),flush=True)
            return
        row=[s.value(x) for x in sum(words,[])]
        print(scale,row,flush=True)
        m.add_forbidden_assignments(sum(words,[]),[row])
if __name__=="__main__":
    for t in [1,0]: solve(t)
