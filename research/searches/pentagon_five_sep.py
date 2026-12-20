from pentagon_high_stars import *
from itertools import combinations_with_replacement
from collections import Counter
import glob,sys,json,time

def read():
    out={}
    for f in glob.glob('/tmp/zweinew5?.log'):
        for line in open(f):
            if line.startswith('result '):
                _,name,typ,n,gl=line.split()
                w=tuple(map(int,name))
                if max(sum(w.count(x)==1 for x in l) for l in (w[:5],w[5:]))<3:out[w]=typ,json.loads(gl)
    return out

def solve(w,cells,anchor=False,sep=True,timeout=90):
    h,a,x,hh=model(w,4,False,anchor)
    h.set(timeout=70000)
    gs=defaultdict(list)
    for t,v in x.items():gs[amount(t)].append(v)
    s=z3.Solver()
    for c in h.assertions():
        if not z3.is_implies(c) and any((' a%d'%i) in c.sexpr() for i in range(10)):s.add(c)
    s.set(timeout=55000)
    req={u:sum(a[i] for i in u)==2 for u in sorted(gs)}
    active={u:z3.Bool('ap%d'%j) for j,u in enumerate(sorted(gs))}
    for u,b in active.items():s.add(b==req[u])
    lp=z3.Solver()
    for c in h.assertions():
        if not z3.is_implies(c) or not any((' a%d'%i) in c.sexpr() for i in range(10)):lp.add(c)
    for u in active:lp.add(z3.Implies(z3.Not(active[u]),sum(gs[u])==0))
    def block(gl):
        key=check(w,*gl)
        c=z3.Or([sum(a[i] for i in k)!=2 for k in key])
        s.add(c);h.add(c)
    for gl in cells:block(gl)
    s.add(z3.Or([req[u] for u in req if len(u)==3]))
    start=time.monotonic()
    for k in range(1200):
        if time.monotonic()>start+timeout:return 'stop'
        if sep:
            result=s.check()
            if result!=z3.sat:return str(result)
            m=s.model()
            av=[m.eval(i).as_fraction() for i in a]
            good={u for u in req if sum(av[i] for i in u)==2}
            status=lp.check(*[z3.Not(y) for u,y in active.items() if u not in good])
            if status==z3.unsat:
                s.add(z3.Or([z3.Not(t) for t in lp.unsat_core()]))
                if k%100==0:print('step',k,len(good),len(lp.unsat_core()))
                continue
            assert status==z3.sat
            mm=lp.model()
        else:
            result=h.check()
            if result!=z3.sat:return str(result)
            mm=h.model()
            av=[mm.eval(i).as_fraction() for i in a]
            good={u for u in req if sum(av[i] for i in u)==2}
        support={amount(t) for t,v in x.items() if mm.eval(v).as_fraction()}
        high=[i for i in range(10) if mm.eval(hh[i]).as_fraction()]
        extra={p for n in range(5,9) for p in combinations_with_replacement(high,n) if sum(av[i] for i in p)==2}
        gl=search(w,support|extra,4,500) or search(w,support|extra,8,4000) or search(w,good|extra,8,4000)
        if not gl:gl=search(w,support|extra,16,22000)
        if not gl:
            print('details',w,sorted(support),*[str(v) for v in av], [str(mm.eval(v)) for v in hh],str(mm.eval(z3.Real('q'))))
            return 'bad'
        assert set(check(w,*gl))<=good|extra
        cells.append(gl);block(gl)
    return 'cap'

if __name__=='__main__':
    opts=sorted((w,typ,cells) for w,(typ,cells) in read().items() if typ!='ok')
    print(len(opts))
    mode=int(sys.argv[1])
    for w,typ,cells in opts[int(sys.argv[2])::int(sys.argv[3])]:
        name=''.join(map(str,w))
        print('visit',name,len(cells),flush=True)
        typ=solve(w,cells,mode>1,bool(mode%2),45)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),flush=True)
