from penrose_vertex_expand import *
from penrose_spoke_geometry import seams
def solve():
    m=cp_model.CpModel()
    counts={}
    edges={}
    for pair in seams.values():
        u=m.new_bool_var('')
        for x in pair: edges[x]=u
    words=[]
    for t in range(2):
        words.append([m.new_bool_var('') for _ in range(4)])
        m.add(words[t][0]<=words[t][3])
        m.add(words[t][1]<=words[t][2]+words[t][3]-words[t][0])
    for i in range(len(rhombs)):
        slots=[m.new_bool_var('') for _ in range(4)]
        counts.update({(i,j):x for j,x in enumerate(slots)})
        m.add_exactly_one(slots)
        hand=m.new_bool_var('')
        for j in range(4):
            for k,x in enumerate(words[rh[i][0]]):
                m.add(edges[i,(j+k)%4]==x).only_enforce_if(slots[j],hand)
                m.add(edges[i,(j-k-1)%4]==x).only_enforce_if(slots[j],~hand)
    for star in board():
        options=[]
        for d in cuts(len(star)):
            deg=Counter(p for ab in d for p in ab)
            options.append([deg[p] for p in range(len(star))])
        m.add_allowed_assignments([counts[x] for x in star],options)
    s=cp_model.CpSolver()
    s.parameters.num_search_workers=1
    s.parameters.max_deterministic_time=10
    m.add(words[0][0]==0)
    while True:
        r=s.solve(m)
        if r!=cp_model.OPTIMAL:
            print(s.status_name(r))
            return
        row=[s.value(x) for x in sum(words,[])]
        print(row,flush=True)
        m.add_forbidden_assignments(sum(words,[]),[row])
if __name__=="__main__": solve()
