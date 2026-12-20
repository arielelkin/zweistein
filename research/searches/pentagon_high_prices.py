"""Exploratory high-valence constraints."""
from pentagon_iter import *
import math
def forest(w,t):
    # All named transitions lie in one Eulerian component.
    seen=0;parity=0;comps=[]
    for i in t:
        p=1<<w[i];q=1<<w[shift(i,-1,5)]
        parity ^= p^q
        m=p|q
        if m&seen:
            merged=[]
            for c in comps:
                if c&m:m|=c
                else:merged.append(c)
            comps=merged
        comps.append(m)
        seen|=m
    return not parity and len(comps)==1

@functools.cache
def cycles(w,k):
    return [t for t in combinations_with_replacement(range(10),k) if forest(w,t)]

def separate(w,av,h,H,cap=11):
    if H==0 or sum(h)>=cap*H:return
    DEN=math.lcm(*(x.denominator for x in av))
    A=[int(x*DEN) for x in av]
    D=math.lcm(H.denominator,*(x.denominator for x in h))
    req=[]
    for k in range(5,cap):
        C=cycles(w,k)
        req.extend(t for t in C if sum(A[i] for i in t)==2*DEN)
        if sum(h)>=(k+1)*H:continue
        s=z3.Solver()
        p=z3.Reals(' '.join('p%d'%i for i in range(10)))
        s.add(sum(int(x*D)*y for x,y in zip(h,p))<int(H*D)*(k+1))
        for y in p:s.add(y>=1,y<=k+1)
        for t in req:s.add(sum(p[i] for i in t)>=k+1)
        if s.check()!=z3.sat:continue
        # Maximize the number of labels automatically covered by a single hit.
        for i in sorted(range(10),key=lambda j:h[j]):
            if s.check(p[i]>=k+1)==z3.sat:s.add(p[i]>=k+1)
        opt=z3.Optimize()
        opt.add(s.assertions())
        opt.minimize(sum(int(x*D)*y for x,y in zip(h,p)))
        opt.minimize(sum(p))
        assert opt.check()==z3.sat
        m=opt.model()
        pp=[m.eval(y).as_fraction() for y in p]
        fac=math.lcm(*(x.denominator for x in pp))
        prices=[int(y*fac) for y in pp]
        M=(k+1)*fac
        light=[t for j in range(5,k+1) for t in cycles(w,j) if sum(prices[i] for i in t)<M]
        assert not any(sum(A[i] for i in t)==2*DEN for t in light)
        return prices,M,light

def post(s,a,hh,ans):
    prices,M,light=ans
    s.add(z3.Or(sum(h*c for h,c in zip(hh,prices))>=z3.Real('high')*M,*[sum(a[i] for i in t)==2 for t in light]))

def testp(name,cells,tout=150000):
    w=tuple(map(int,name));s,a,x,hh,rays,high=setup(w,False)
    plus(s,w,a,x,hh,rays,False)
    g=geometry(w,a,1);g.set(timeout=7000)
    s.set(timeout=tout)
    d=Dual(w,set(x));d.s.set(timeout=9000)
    filt=None
    allv={**x,**high}
    def block(gl):s.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    cuts=[]
    start=time.monotonic()
    for j in range(200):
        if time.monotonic()-start>500:return 'cap',cuts
        result=s.check()
        if result!=z3.sat:return str(result),cuts
        mm=s.model();av=[mm.eval(i).as_fraction() for i in a]
        seed={t for t,v in allv.items() if mm.eval(v).as_fraction()}
        sup={amount(t) for t in seed if len(t)>2}
        good={amount(t) for t in x if sum(av[i] for i,d in t)==2}
        gl=search(w,sup,4,500) or search(w,sup,8,4000) or search(w,good,8,4000)
        if gl:
            cells.append(gl);block(gl);continue
        req={sum(a[i] for i in u)==2:u for u in sorted(sup)}
        rt=g.check(*req)
        if rt==z3.unsat:
            cut=[req[b] for b in g.unsat_core()]
            s.add(z3.Or([sum(a[i] for i in u)!=2 for u in cut]))
            cuts.append(('g',cut))
            print('gcut',name,len(cut),len(cuts),flush=True)
            continue
        gg={t for t in x if amount(t) in good}|set(high)
        whole,cert=d.separate(gg,seed)
        if whole:
            ang=sorted(set(map(amount,cert)))
            s.add(z3.Or([sum(a[i] for i in u)==2 for u in ang]))
            cuts.append(('ang',ang))
            print('acut',name,len(ang),len(cuts),flush=True)
            continue
        if whole==False:
            ng,rem=cert
            ang=sorted(set(map(amount,ng)))
            s.add(z3.Or(sum(allv[t] for t in sorted(rem))==0,*[sum(a[i] for i in u)==2 for u in ang]))
            cuts.append(('i',ang,sorted(rem)))
            print('icut',name,len(ang),len(rem),len(cuts),flush=True)
            continue
        h=[mm.eval(i).as_fraction() for i in hh];H=mm.eval(z3.Real('high')).as_fraction()
        ans=separate(w,av,h,H)
        if ans and len(ans[2])<180:
            post(s,a,hh,ans)
            cuts.append(('h',*ans))
            print('hcut',name,len(ans[2]),len(cuts),flush=True)
            continue
        # direct ray endpoint list check
        if filt==None:filt=spars['Filter'](set(x),set(high))
        failed=seed-filt.surviving(seed)
        if failed:
            target=min(failed)
            ng=filt.cut(seed,target)
            s.add(z3.Or(sum(allv[t] for t in sorted(ng))>0,allv[target]==0))
            cuts.append(('f',sorted(ng),target))
            print('fcut',name,len(ng),len(cuts),flush=True)
            continue
        gl=searchex(w,mm,a,x,hh)
        if not gl:
            print('seed',name,sorted(seed))
            return 'bad',cuts
        cells.append(gl);block(gl)
    return 'cap',cuts
if __name__=='__main__':
    data=collect(['z5sp','z5tr','z5lz','z5it'])[0]
    for name in sys.argv[1:]:
        if name not in data:continue
        cells=data[name]
        print('visit',name,len(cells),flush=True)
        start=time.monotonic()
        typ,cuts=testp(name,cells)
        print('time',name,round(time.monotonic()-start,1),flush=True)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),json.dumps(cuts,separators=(',',':')),flush=True)
