"""Exploratory dual and matching cuts."""
from pentagon_dual import *
spars=runpy.run_path(str(Path(__file__).with_name('sparse-tori.py')))
import random
def collect(pats):
    trial=json.load(open('/tmp/z5wait.json'))
    done={}
    info={}
    for pat in pats:
        for f in glob.glob('/tmp/'+pat+'?.log'):
            for line in open(f):
                if not line.startswith('result '):continue
                _,name,typ,m,gl,*more=line.split()
                if name in done:continue
                cells=json.loads(gl)
                if typ=='unsat':done[name]=cells;trial.pop(name,None)
                else:trial[name]=cells
                if more:info.setdefault(name,[]).extend(json.loads(more[0]))
    return trial,done,info

def test(name,cells,arith=6,tout=100000):
    w=tuple(map(int,name));s,a,x,hh,rays,high=setup(w,False)
    plus(s,w,a,x,hh,rays,False)
    g=geometry(w,a,1);g.set(timeout=6000)
    s.set(timeout=tout);s.set('smt.arith.solver',arith)
    d=Dual(w,set(x));d.s.set(timeout=8500)
    filt=None
    allv={**x,**high}
    def block(gl):s.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    cuts=[]
    start=time.monotonic()
    for j in range(150):
        if time.monotonic()-start>450:return 'cap',cuts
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
        whole,cert=d.separate(seed,seed)
        if whole!=None:
            ng,rem=(cert,set()) if whole else cert
            s.add(z3.Or(sum(allv[t] for t in sorted(ng))>0,False if whole else sum(allv[t] for t in sorted(rem))==0))
            cuts.append(('p',sorted(ng),sorted(rem)))
            print('pcut',name,len(ng),len(rem),len(cuts),flush=True)
            continue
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
    data=collect(['z5sp','z5tr','z5lz'])[0]
    for name,cells in list(data.items())[::-1][int(sys.argv[1])::int(sys.argv[2])]:
        print('visit',name,len(cells),flush=True)
        start=time.monotonic()
        typ,cuts=test(name,cells,*map(int,sys.argv[3:]))
        print('time',name,round(time.monotonic()-start,1),flush=True)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),json.dumps(cuts,separators=(',',':')),flush=True)
