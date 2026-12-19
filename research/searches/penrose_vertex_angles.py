"""Variable-side tree expansion, straight angle h."""
from penrose_vertex_expand import *
from functools import cache

@cache
def regions(n):
    rows=[]
    for d in cuts(n):
        ends=sum(([i,j] for i,j in d),[])
        if len(set(ends))!=len(ends):continue
        regs=[list(range(n))]
        for a,b in d:
            r=next(r for r in regs if a in r and b in r)
            regs.remove(r)
            i,j=r.index(a),r.index(b)
            regs.extend([r[i:j+1],r[:i+1]+r[j:]])
        # CCW link order. Corner near next face in link lies on
        # incoming side of the CCW tile, first of the two new angles.
        groups=[]
        for r in regs:
            groups.append(tuple((p,int((p+1)%n not in r and p in ends)) for p in r))
        rows.append((tuple(int(p in ends) for p in range(n)),groups))
    return rows

def necklaces(h):
    for p in product(range(1,h),repeat=5):
        if sum(p)!=3*h or any(a+b==h for a,b in zip(p,p[1:]+p[:1])): continue
        if p==min(t[i:]+t[:i] for t in (p,p[::-1]) for i in range(5)):yield p

def solve(h,limit=20,fixed=None):
    m=cp_model.CpModel()
    ns=list(necklaces(h))
    choice=[m.new_int_var(0,len(ns)-1,'') for _ in range(2)]
    if fixed:
        for x,y in zip(choice,fixed):
            if y>=0:m.add(x==y)
    slots={}
    for i in range(len(rhombs)):
        vals=[]
        flags=[]
        for j in range(4):
            a=m.new_int_var(1,h-1,'')
            b=m.new_int_var(0,h-1,'')
            x=m.new_bool_var('')
            slots[i,j]=(a,b,x)
            flags.append(x)
            m.add(b==0).only_enforce_if(~x)
            m.add(b>=1).only_enforce_if(x)
            vals.extend((a,b))
        m.add_exactly_one(flags)
        rows=set()
        for idx,p in enumerate(ns):
            if fixed and fixed[rh[i][0]] not in (-1,idx):continue
            for t in (p,p[::-1]):
                for k in range(5):
                    a,b,c,d,e=t[k:]+t[:k]
                    seq=(a,b,c,0,d,0,e,0)
                    for j in range(0,8,2):rows.add((idx,)+seq[j:]+seq[:j])
        m.add_allowed_assignments([choice[rh[i][0]],*vals],sorted(rows))
    for star in board():
        ss=[slots[x] for x in star]
        bs=[]
        for pattern,groups in regions(len(ss)):
            flag=m.new_bool_var('')
            bs.append(flag)
            for x,v in zip(ss,pattern):m.add(x[2]==v).only_enforce_if(flag)
            for group in groups:
                m.add(sum(ss[i][j] for i,j in group)==2*h).only_enforce_if(flag)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.max_deterministic_time=limit
    r=solver.solve(m)
    print(h,len(ns),solver.status_name(r),solver.response_proto.deterministic_time,flush=True)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        print([ns[solver.value(x)] for x in choice])
if __name__=='__main__':
    solve(5)
    solve(6,140)
