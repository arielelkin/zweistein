from penrose_vertex_angles import *
stars=list(board())
def attempt(faces):
    m=cp_model.CpModel()
    slots={}
    from penrose_spoke_geometry import seams
    forced=set()
    for pair in seams.values():
        if len(pair)==1 or all(rh[i][0]==0 for i,j in pair):forced.update(i for i,j in pair)
    for i in sorted(faces):
        flags=[]
        vals=[]
        for j in range(4):
            a,b,x=[m.new_bool_var('') for _ in range(3)]
            slots[i,j]=(a,b,x)
            m.add(b<=x)
            flags.append(x)
            vals.extend([a,b])
        m.add_exactly_one(flags)
        if rh[i][0]:m.add(sum(vals)==0)
        elif i not in forced:m.add(sum(vals)>=1)
    for star in stars:
        if not all(i in faces for i,j in star):continue
        ss=[slots[x] for x in star]
        bs=[]
        for pattern,groups in regions(len(ss)):
            flag=m.new_bool_var('')
            bs.append(flag)
            for x,v in zip(ss,pattern):m.add(x[2]==v).only_enforce_if(flag)
            for group in groups:
                m.add(sum(ss[i][j] for i,j in group)!=1).only_enforce_if(flag)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    r=solver.solve(m)
    return r==cp_model.INFEASIBLE
if __name__=='__main__':
    assert attempt(set(range(430)))
    print("Every expansion isolates all five corners of some thin face.")
