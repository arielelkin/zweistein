from pentagon_five_short import *
from pentagon_high_stars import *
from time import monotonic
def coarse(w):
    s,a,x,high=extended(w,False)
    r=z3.Solver()
    for c in s.assertions():
        if not z3.is_implies(c) and any(('a%d'%i) in c.sexpr() for i in range(10)):r.add(c)
    gs=sorted(set(map(amount,x)))
    q=z3.Real('q');H=z3.Real('high');hh=z3.Reals(' '.join('h%d'%i for i in range(10)))
    u={t:z3.Real('x%d'%j) for j,t in enumerate(gs)}
    for t,v in u.items():r.add(v>=0,z3.Implies(v>0,sum(a[i] for i in t)==2))
    r.add(q>0,H>=0,2*(sum(u.values())+H)==3*(1+q))
    for i in range(10):
        r.add(hh[i]>=0,hh[i]+sum(t.count(i)*v for t,v in u.items() if i in t)==(1 if i<5 else q))
    r.add(sum(hh)>=5*H,z3.Implies(H==0,sum(hh)==0))
    return r,a,u,hh,s,x,high
from pentagon_dual import Dual
import math
class Project:
    def __init__(self,w,x,anchors=True):
        self.d=d=Dual(w,set(x),anchors)
        self.s=s=d.s
        self.c=c={u:z3.Real('d%d'%j) for j,u in enumerate(d.u)}
        for t in d.allcols:
            if len(t)==2:s.add(d.allcols[t]>=0)
            else:s.add(d.allcols[t]>=c[amount(t)])
        self.pos={u:c[u]>=0 for u in c}
        s.set(timeout=7000)
    def split(self,sup,good):
        c=self.c;s=self.s;d=self.d
        obj=sum(c[t] for t in sup)+d.obj
        if s.check(*[self.pos[t] for t in sorted(good)],obj>=1)!=z3.sat:
            if s.check(*[self.pos[t] for t in sorted(sup)],obj>=1)!=z3.sat:
                den=math.lcm(*(x.denominator for x in sup.values()))
                if s.check(sum(c[t]*int(n*den) for t,n in sup.items())>=1)!=z3.sat:return
        m=s.model()
        # Tighten each coefficient.
        v={t:min(m.eval(e,model_completion=True).as_fraction() for e in cols) for t,cols in d.cols.items()}
        strict=bool(m.eval(d.obj,model_completion=True).as_fraction())
        den=math.lcm(*(x.denominator for x in v.values()))
        row=[[t,int(den*x)] for t,x in v.items() if x]
        assert sum(v[t]*n for t,n in sup.items())>0 or strict
        return ('v',row,strict)

def project(name,cells,anchors=True):
    w=tuple(map(int,name));st=monotonic()
    r,a,u,hh,s,x,high=coarse(w)
    r.set(timeout=150000)
    g=geometry(w,a,1);g.set(timeout=5000)
    d=Project(w,x,anchors)
    def block(gl):r.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    cuts=[]
    for j in range(1200):
        if j%10==0:
            print('step',name,j,len(cells),round(monotonic()-st,2),flush=True)
            Path('/tmp/zpr'+name+'.json').write_text(json.dumps((cells,cuts)))
        if monotonic()-st>1700:return 'cap',cuts
        rt=r.check()
        if rt!=z3.sat:return str(rt),cuts
        mm=r.model();av=[mm.eval(i).as_fraction() for i in a]
        sup={t:mm.eval(v).as_fraction() for t,v in u.items() if mm.eval(v).as_fraction()}
        good={t for t in u if sum(av[i] for i in t)==2}
        gl=search(w,sup,4,500) or search(w,sup,8,4000) or search(w,good,8,4000)
        if gl:
            cells.append(gl);block(gl);continue
        cut=d.split(sup,good)
        if cut:
            _,row,strict=cut
            test=sum(k*u[t] for t,k in row)
            r.add(test<0 if strict else test<=0)
            cuts.append(cut)
            continue
        req={sum(a[i] for i in t)==2:t for t in sup}
        if g.check(*req)==z3.unsat:
            row=[req[b] for b in g.unsat_core()]
            cuts.append(('g',row))
            r.add(z3.Or([sum(a[i] for i in t)!=2 for t in row]));continue
        print('bad',name,';'.join(map(str,av)),{t:str(m) for t,m in sup.items()},[str(mm.eval(i)) for i in hh],flush=True)
        return 'bad',cuts
    return 'cap',cuts
if __name__=='__main__':
    name=sys.argv[1]
    cells=json.load(open('/tmp/zwck'+name+'.json'))[0] if not name.endswith('1034') else json.load(open('/tmp/z5v.json'))[name]['maps']
    rt,cuts=project(name,cells,len(sys.argv)<3)
    print('result',name,rt,len(cells),json.dumps(cells,separators=(',',':')),json.dumps(cuts,separators=(',',':')),flush=True)
