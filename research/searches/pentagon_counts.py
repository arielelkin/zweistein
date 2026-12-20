"""Linear count projection onto corner multisets for two pentagons."""
from collections import Counter, defaultdict
from pentagon_five_short import linear_anchored
from pentagon_six_lengths import amount
import z3

def coefficients(expr):
    out=Counter()
    def visit(t,k):
        if z3.is_rational_value(t):
            out['']+=k*t.as_long()
        elif z3.is_const(t) and t.is_real():
            out[str(t)]+=k
        elif z3.is_add(t):
            for c in t.children():visit(c,k)
        elif z3.is_mul(t) and t.num_args()==2 and z3.is_rational_value(t.arg(0)):
            visit(t.arg(1),k*t.arg(0).as_long())
        else:raise ValueError(t)
    visit(z3.simplify(expr),1)
    return tuple(sorted((i,x) for i,x in out.items() if x))

def rows(w):
    s,x,_=linear_anchored(w)
    result=set()
    nonnegative=set()
    variables=set()
    for c in s.assertions():
        if z3.is_implies(c) or z3.is_true(c):continue
        rel=c.decl().kind()
        eq=rel==z3.Z3_OP_EQ
        strict=rel in (z3.Z3_OP_GT,z3.Z3_OP_LT)
        assert eq or strict or rel in (z3.Z3_OP_GE,z3.Z3_OP_LE)
        u,v=c.children()
        if rel in (z3.Z3_OP_LE,z3.Z3_OP_LT):u,v=v,u
        row=coefficients(u-v)
        if not row:
            assert not strict
            continue
        variables.update(i for i,k in row if i)
        if len(row)==1 and row[0][1]>0 and not eq:
            nonnegative.add(row[0][0])
            if not strict:continue
        result.add((eq,strict,row))
    assert variables<=nonnegative
    groups=defaultdict(list)
    for t,v in x.items():groups[amount(t)].append(str(v))
    return sorted(result),groups,sorted(variables)

def verify(rowset,groups,neg,pos,cert):
    """Terms of neg vanish. Terms of pos have positive total if pos is nonempty."""
    totals=Counter()
    strict=False
    for i,c in cert:
        assert 0<=i<len(rowset) and type(c)==int
        eq,open_row,row=rowset[i]
        assert c>=0 or eq
        if open_row and c:strict=True
        for var,k in row:totals[var]+=c*k
    zero={v for t in neg for v in groups[t]}
    assert all(v in zero or k<=0 for v,k in totals.items())
    assert strict or totals['']<0 or (pos and all(totals[v]<0 for t in pos for v in groups[t]))


def block(a,w,cell):
    from pentagon_six_lengths import check
    return z3.Or([sum(a[i] for i in t)!=2 for t in check(w,*cell)])


def conditional(w,required,K,seed,wide,cells):
    """Test a low support condition, resolving valence five through K."""
    from pentagon_five_short import Filter,extended,geometry
    from pentagon_six_lengths import ring_set
    assert 5<=K<=6
    s,a,x,high=extended(w,True)
    geom=geometry(w,a,1)
    for t in required:
        s.add(sum(v for u,v in x.items() if amount(u)==t)>0)
        geom.add(sum(a[i] for i in t)==2)
    for gl in cells:geom.add(block(a,w,gl))

    def possible(t):
        result=geom.check(sum(a[i] for i in t)==2)
        assert result!=z3.unknown
        return result==z3.sat

    available={t for t in sorted(set(map(amount,x))) if possible(t)} if wide else required
    low={t for t in x if amount(t) in available}
    s.add([v==0 for t,v in x.items() if t not in low])
    H=z3.Real('high')
    h=[z3.Real('h%d'%i) for i in range(10)]
    if seed:
        # If high corners are confined to seed, use the two-endpoint test.
        hi={e for e in high if all(i in seed for i,d in e)}
        accepted=Filter(low,hi).surviving(low|hi)
        outside=sum(h[i] for i in range(10) if i not in seed)
        for t in sorted((low|hi)-accepted):
            s.add(z3.Or(outside>0,(x if t in x else high)[t]==0))

    links=defaultdict(set)
    for k in range(5,K+1):
        for r in ring_set(w,k):links[amount(r)].add(r)
    count={t:z3.Real('extra%d'%i) for i,t in enumerate(sorted(links)) if possible(t)}
    for t,v in count.items():
        s.add(v>=0,z3.Implies(v>0,sum(a[i] for i in t)==2))
    for i in range(10):
        s.add(sum(t.count(i)*v for t,v in count.items())<=h[i])
    residual=H-sum(count.values())
    rest=sum(h)-sum(len(t)*v for t,v in count.items())
    s.add(residual>=0,rest>=(K+1)*residual,z3.Implies(residual==0,rest==0))
    s.add(geom.assertions())
    while True:
        status=s.check()
        if status==z3.unsat:return
        assert status==z3.sat
        m=s.model()
        assert m.eval(residual).as_fraction()==0
        # Resolve all high vertices by their actual links. Try every
        # cyclic realization of a positive unsigned multiset in count.
        occ={t for t,v in count.items() if m.eval(v).as_fraction()}
        use={t for t in low if m.eval(x[t]).as_fraction()}
        test=use.union(*(links[t] for t in occ))
        passed=Filter(test,[]).surviving(test)
        rejected=use-passed
        missing=occ-set(map(amount,passed))
        assert rejected or missing
        new=sum(x[t] for t in low-use)+sum(v for t,v in count.items() if t not in occ)
        for t in rejected:s.add(z3.Or(residual>0,new>0,x[t]==0))
        for t in missing:s.add(z3.Or(residual>0,new>0,count[t]==0))


def projection(name,data):
    """Replay the count exclusions before checking angular coverage."""
    from pentagon_five_short import extended,geometry
    w=tuple(map(int,name))
    base,a,x,_=extended(w)
    r,groups,_=rows(w)
    H=z3.Solver()
    for c in base.assertions():
        if not z3.is_implies(c) and any(('a%d'%i) in c.sexpr() for i in range(10)):
            H.add(c)
    active={t:z3.Bool('act%d'%j) for j,t in enumerate(sorted(groups))}
    req={t:sum(a[i] for i in t)==2 for t in active}
    for t,b in active.items():H.add(z3.Implies(b,req[t]))
    H.add(z3.Or([b for t,b in active.items() if len(t)==3]))
    if name=='0001200034':
        # Reverse either triple of equal sides independently and exchange tiles.
        H.add(a[0]<=a[3],a[5]<=a[8],a[4]<=a[9],
              z3.Implies(a[0]==a[3],a[1]<=a[2]),
              z3.Implies(a[5]==a[8],a[6]<=a[7]))
    for gl in data['maps']:H.add(block(a,w,gl))
    for cut in data['project']:
        kind,row,*rest=cut
        if kind=='cl':
            neg=set(map(tuple,row))
            pos=set(map(tuple,rest[0]))
            assert neg<=groups.keys() and pos<=groups.keys()
            if len(rest)==2:
                verify(r,groups,neg,pos,rest[1])
            else:
                lp,y,_=linear_anchored(w)
                lp.add([v==0 for t,v in y.items() if amount(t) in neg])
                if pos:lp.add(sum(v for t,v in y.items() if amount(t) in pos)>0)
                assert lp.check()==z3.unsat
            H.add(z3.Or(*[active[t] for t in sorted(neg)],
                        z3.Not(z3.Or([active[t] for t in sorted(pos)])) if pos else False))
        elif kind in ('g','gmap'):
            g=geometry(w,a,1)
            g.add([req[tuple(t)] for t in row])
            if kind=='gmap':
                for gl in data['maps']:g.add(block(a,w,gl))
            assert g.check()==z3.unsat
            H.add(z3.Or([z3.Not(req[tuple(t)]) for t in row]))
        elif kind=='sub':
            K,seed,wide=rest
            required=set(map(tuple,row))
            assert required<=active.keys()
            conditional(w,required,K,set(seed),wide,data['maps'])
            H.add(z3.Or([z3.Not(v) if t in required else v
                         for t,v in active.items() if not wide or t in required]))
        else:raise ValueError(kind)
    status=H.check()
    print(name,len(data['maps']),len(data['project']),status,flush=True)
    assert status==z3.unsat
