from penrose_vertex_angles import *

def solve_rank(c,p,h):
    m=cp_model.CpModel()
    b=(p[0],c[0],p[1],c[1],c[2])
    slots={}
    domain=sorted({2*h-sum(xs) for k in (2,3) for xs in product(b,repeat=k)})
    choices=[m.new_int_var_from_domain(cp_model.Domain.from_values(domain),'') for _ in range(5)]
    m.add(sum(choices)==3*h)
    pair=sorted({2*h-sum(xs) for xs in product(b,repeat=2)})
    triple=sorted({2*h-sum(xs) for xs in product(b,repeat=3)})
    for k in (0,2,3):
        m.add_allowed_assignments([choices[k]],[(x,) for x in pair])
    m.add_allowed_assignments([choices[1]],[(x,) for x in triple])
    for i in range(len(rhombs)):
        vals=[]
        flags=[]
        for j in range(4):
            a,d=[m.new_int_var(min(domain+[0,*b]),max(domain+[0,*b]),'') for _ in range(2)]
            x=m.new_bool_var('')
            slots[i,j]=(a,d,x)
            flags.append(x)
            vals.extend((a,d,x))
        m.add_exactly_one(flags)
        word=b if rh[i][0] else choices
        if rh[i][0]:
            rows=[]
            for t in (b,b[::-1]):
                for k in range(5):
                    a,d,e,f,g=t[k:]+t[:k]
                    seq=(a,d,1,e,0,0,f,0,0,g,0,0)
                    for j in range(0,12,3):rows.append(seq[j:]+seq[:j])
            m.add_allowed_assignments(vals,rows)
        else:
            hand=m.new_bool_var('')
            shift=[m.new_bool_var('') for _ in range(5)]
            m.add_exactly_one(shift)
            for j in range(4):
                a,d,x=slots[i,j]
                m.add(d==0).only_enforce_if(~x)
                for k in range(5):
                    for step,flag in ((1,hand),(-1,~hand)):
                        m.add(d==choices[(k+step)%5]).only_enforce_if(x,shift[k],flag)
                        for u in range(4):
                            m.add(slots[i,(j+u)%4][0]==choices[(k+(u+bool(u))*step)%5]).only_enforce_if(x,shift[k],flag)
    for star in board():
        ss=[slots[x] for x in star]
        bs=[]
        for pattern,groups in regions(len(ss)):
            if all(rh[i][0] for i,j in star) and not sum(pattern):continue
            flag=m.new_bool_var('')
            bs.append(flag)
            for x,v in zip(ss,pattern):m.add(x[2]==v).only_enforce_if(flag)
            for group in groups:
                m.add(sum(ss[i][j] for i,j in group)==2*h).only_enforce_if(flag)
        m.add_exactly_one(bs)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.max_deterministic_time=40
    r=solver.solve(m)
    print(b,h,solver.status_name(r),solver.response_proto.deterministic_time,flush=True)
if __name__=='__main__':
    solve_rank((4,4,4),(3,3),6)
