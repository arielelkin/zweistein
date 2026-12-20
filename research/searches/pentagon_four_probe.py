from pentagon_marks import candidates
from pentagon_high_stars import *
from pentagon_mark_words import gen
import sys,json

def run(w,timeout=5000,k=4):
    s,a,var,hh=model(w,k,False,True)
    s.set(timeout=timeout)
    cells=[]
    while True:
        status=s.check()
        if status==z3.unsat:return ('ok',cells)
        if status==z3.unknown:return ('timeout',cells)
        m=s.model()
        av=[m.eval(v).as_fraction() for v in a]
        support={amount(t) for t,v in var.items() if m.eval(v).as_fraction()}
        use={amount(t) for t in var if sum(av[i] for i,d in t)==2}
        gl=search(w,support,4,500) or search(w,support,8,4000) or search(w,use,8,4000)
        if not gl:
            gl=search(w,support,14,23000) or search(w,use,14,23000)
        if not gl:
            print('details',w,sorted(support),*[str(v) for v in av], [str(m.eval(v)) for v in hh],str(m.eval(z3.Real('q'))))
            return ('bad',cells)
        used=check(w,*gl)
        cells.append(gl)
        assert set(used)<=use
        s.add(z3.Or([sum(a[i] for i in u)!=2 for u in used]))
        if len(cells)>=80:return ('stop',cells)

if __name__=='__main__':
    for w in gen():
        if max(w)+1!=int(sys.argv[1]) or min(len(set(w[:5])),len(set(w[5:])))<4:continue
        if palette['test'](w[:5],w[5:])!='open' or candidates(w)!=None:continue
        name=''.join(map(str,w))
        print('visit',name,flush=True)
        typ,cells=run(w)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),flush=True)
