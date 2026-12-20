"""Exploratory dual inequalities for angular incidence counts."""
from pentagon_triangles import *
import functools
from fractions import Fraction

class Dual:
    def __init__(self,w,links,anchors=True,strict=True):
        self.w=w
        self.s=z3.Solver()
        self.cols=defaultdict(list)
        self.allcols={}
        s=self.s
        self.u=sorted(set(map(amount,links)))
        # corner-end incidence and Euler inequality
        ys={(i,d):z3.Real('y%d_%d'%(i,d)) for i in range(10) for d in (-1,1)}
        y=z3.Real('curv')
        s.add(y>=0)
        pop=[5*y-sum(ys[i,d] for i in range(b,b+5) for d in (-1,1)) for b in (0,5)]
        for p in pop:s.add(p>=0)
        self.pop=pop
        # require nonisolated edge slots via a convex combination of charges
        goals=[]
        tax=defaultdict(list)
        if strict:
            for b in (0,5):
                for triple in combinations(range(b,b+5),3):
                    if any(w.count(w[i])>1 for i in triple):
                        c=z3.Real('claim%d'%len(goals));s.add(c>=0)
                        goals.append(c)
                        for i in triple:tax[i].append(c)
        self.obj=sum(goals)+sum(pop)
        self.varobj=z3.Bool("obj")
        s.add(z3.Implies(self.varobj,self.obj==1))
        rays=sorted({e for t in links for e in arcs(t)})
        costs={}
        for k,e in enumerate(rays):
            ee=opposite(e,5)
            if ee==e:costs[e]=z3.RealVal(0)
            elif ee>e:costs[e]=z3.Real('ray%d'%k)
            else:costs[e]=-costs[ee]
        for e in rays:
            (i,d),(j,g)=e
            p=shift(i,-1 if d==-1 else 0,5);q=shift(j,-1 if g==1 else 0,5)
            if p!=q:costs[e]=costs[e]-sum(tax[p])-sum(tax[q])
        # conditional transition costs telescoping on each five-cycle
        cuts={}
        states=defaultdict(set)
        for b in (0,5):
            item=min(range(b,b+5),key=lambda i:w.count(w[i]))
            for i in range(b,b+5):cuts[i]=item
        for e in rays:
            for (i,d),(j,g) in (e,rev(e)):
                if d==1:states[i].add((j,g))
        potentials=defaultdict(lambda:z3.Real('pot%d'%len(potentials)))
        @functools.cache
        def tr(i,x,y):
            if not anchors:return 0
            prev=shift(i,-1,5)
            cut=cuts[i]
            p=z3.Real('tr%d'%tr.cache_info().misses)
            for a in sorted(states[cut]):
                if cut==i and y!=None and y!=a:continue
                if cut==prev and x!=None and x!=a:continue
                ps=0 if x!=None and prev==cut else potentials[a,prev if x!=None else i,x]
                pt=0 if y!=None and i==cut else potentials[a,i,y]
                s.add(p<=pt-ps)
            return p
        for e in rays:
            (i,d),(j,g)=e
            v=ys[i,d]+ys[j,-g]+costs[e]
            for (i,d),(j,g) in (e,rev(e)):
                if d==1:v+=tr(i,None,(j,g))
                if g==1:v+=tr(j,(shift(i,d,5),d),None)
            self.allcols[e]=v
        for t in sorted(links):
            v=sum(ys[i,-1]+ys[i,1] for i,d in t)+sum(costs[e] for e in arcs(t))-(10-2*len(t))*y
            for k,(i,d) in enumerate(t):
                p,q=t[k-1],t[(k+1)%len(t)]
                if d==-1:p,q=rev((p,q))
                j,g=p
                v+=tr(i,(shift(j,g,5),g),q)
            self.cols[amount(t)].append(v)
            self.allcols[t]=v
        self.sw={t:z3.Bool('sel%d'%j) for j,t in enumerate(self.allcols)}
        for t,v in self.allcols.items():s.add(z3.Implies(self.sw[t],v>=0))
    def probe(self,good,targets=None):
        valid=[self.sw[t] for t in self.allcols if t in good]
        if targets is None:valid.append(self.varobj)
        else:valid.append(sum([self.allcols[t] for t in sorted(targets)])>=1)
        rt=self.s.check(*valid)
        if rt!=z3.sat:return str(rt),None
        m=self.s.model()
        coef={t:m.eval(e,model_completion=True).as_fraction() for t,e in self.allcols.items()}
        use={t for t,v in coef.items() if v<0}
        assert not good.intersection(use)
        return 'sat',(use,{t for t,v in coef.items() if v>0})
    def separate(self,good,seed):
        # close a set containing seed by throwing out terms forced to zero
        removed=set()
        negative=set()
        while True:
            rt,cut=self.probe(good)
            if rt=='sat':return True,negative|cut[0]
            if rt!='unsat':return None,None
            rt,cut=self.probe(good,seed)
            if rt!='sat':return None,None
            remove=cut[1]&good
            if not remove:return None,None
            negative.update(cut[0]-removed)
            removed.update(remove)
            return False,(negative,removed)
def subsets():
    yield ('0011200314','0055 166 278 399 4488 5577')
    yield ('0001203044','0066 0088 155 177 258 267 3366 3388 4444 999')
    yield ('0012313134','0099 027 111 346 348')
    yield ('0011203144','0055 0066 155 166 258 333 377 999')
    yield ('0001201324','002 059 1111 133 136 222 4477')

if __name__=='__main__':
    for name,row in subsets():
        w=tuple(map(int,name));links=ring_set(w,3)|ring_set(w,4)
        good={tuple(map(int,k)) for k in row.split()}
        d=Dual(w,links)
        st=time.monotonic();rt,cut=d.probe(good)
        print(name,rt,round(time.monotonic()-st,3),len(cut or []))
