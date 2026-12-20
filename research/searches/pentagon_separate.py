"""Exploratory lazy separation for spurious pentagon supports."""
from pentagon_triangles import *
def init(w,anch=True):
    s,a,x,hh,rays,high=setup(w,False)
    plus(s,w,a,x,hh,rays,False)
    g=geometry(w,a,1)
    g.set(timeout=4000)
    h=z3.Solver()
    for c in s.assertions():
        if not any(('a%d'%i) in c.sexpr() for i in range(10)):h.add(c)
    if anch:anchored(h,w,x,high)
    groups=defaultdict(list)
    for t,v in x.items():groups[amount(t)].append(v)
    allreq={u:sum(a[i] for i in u)==2 for u in sorted(groups)}
    alts={u:z3.Bool('use%d'%j) for j,u in enumerate(sorted(groups))}
    corr={z3.Not(v):u for u,v in alts.items()}
    for u in alts:h.add(z3.Implies(z3.Not(alts[u]),sum(groups[u])==0))
    return s,a,x,hh,g,h,allreq,corr

def run2(name,cells,anch=1,timeout=60000,arith=6):
    w=tuple(map(int,name))
    s,a,x,hh,g,h,allreq,corr=init(w,anch)
    s.set(timeout=timeout);s.set('smt.arith.solver',arith)
    h.set(timeout=timeout)
    def block(gl):s.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    cuts=[]
    start=time.monotonic()
    for j in range(150):
        if time.monotonic()-start>160:return 'cap',cuts
        result=s.check()
        if result!=z3.sat:return str(result),cuts
        mm=s.model()
        av=[mm.eval(i).as_fraction() for i in a]
        sup={amount(t) for t,v in x.items() if mm.eval(v).as_fraction()}
        good={u for u in allreq if sum(av[i] for i in u)==2}
        gl=search(w,sup,4,500) or search(w,sup,8,4000) or search(w,good,8,4000)
        if gl:
            cells.append(gl);block(gl);continue
        req={allreq[u]:u for u in sorted(sup)}
        rt=g.check(*req)
        if rt==z3.unsat:
            cut=[req[b] for b in g.unsat_core()]
            s.add(z3.Or([z3.Not(allreq[u]) for u in cut]))
            cuts.append(('g',cut))
            print('gcut',name,len(cut),len(cuts),flush=True)
            continue
        ht=h.check(*[b for b,u in corr.items() if u not in good])
        if ht==z3.unsat:
            cut=[corr[b] for b in h.unsat_core()]
            s.add(z3.Or([allreq[u] for u in cut]))
            cuts.append(('c',cut))
            print('ccut',name,len(cut),len(cuts),flush=True)
            continue
        if ht!=z3.sat:return 'ht?',cuts
        # report alternative basic support
        lm=h.model()
        print('LP',name,sorted({amount(t) for t,v in x.items() if lm.eval(v).as_fraction()}),[str(lm.eval(v)) for v in hh])
        gl=searchex(w,mm,a,x,hh)
        if not gl:return 'bad',cuts
        cells.append(gl);block(gl)
    return 'cap',cuts

def data0():
    data=json.load(open('/tmp/z5wait.json'))
    for pat in ['/tmp/z5sp?.log','/tmp/z5tr?.log']:
        for f in glob.glob(pat):
            for line in open(f):
                if line.startswith('result '):
                    _,name,typ,m,gl,*rest=line.split()
                    if typ=='unsat':data.pop(name,None)
                    elif name in data:data[name]=json.loads(gl)
    return data

if __name__=='__main__':
    data=json.load(open('/tmp/z5lazy.json'))
    for name,cells in list(data.items())[::-1][int(sys.argv[1])::int(sys.argv[2])]:
        print('visit',name,len(cells),flush=True)
        start=time.monotonic()
        typ,cuts=run2(name,cells,*map(int,sys.argv[3:]))
        print('time',name,round(time.monotonic()-start,1),flush=True)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),json.dumps(cuts,separators=(',',':')),flush=True)
