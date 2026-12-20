"""Exploratory pricing. Treat any returned weights as untrusted."""
from pentagon_project import *
from pentagon_dual import rev, functools, Fraction
from ortools.linear_solver import pywraplp
class PricerTwo:
    def __init__(self,w,links,anchors=True,strict=True):
        self.w=w
        self.s=pywraplp.Solver.CreateSolver("GLOP")
        var=lambda name:self.s.NumVar(-self.s.infinity(),self.s.infinity(),name)
        self.s.SetSolverSpecificParametersAsString("use_preprocessing: false use_dual_simplex: true")
        self.cols=defaultdict(list)
        self.allcols={}
        s=self.s
        self.u=sorted(set(map(amount,links)))
        # corner-end incidence and Euler inequality
        ys={(i,d):var('y%d_%d'%(i,d)) for i in range(10) for d in (-1,1)}
        y=var('curv')
        s.Add(y>=0)
        reserve=var('reserve');s.Add(reserve>=0)
        pop=[5*y-3*reserve-sum(ys[i,d] for i in range(b,b+5) for d in (-1,1)) for b in (0,5)]
        for p in pop:s.Add(p>=0)
        self.pop=pop
        # require nonisolated edge slots via a convex combination of charges
        goals=[]
        tax=defaultdict(list)
        if strict:
            for b in (0,5):
                for triple in combinations(range(b,b+5),3):
                    if any(w.count(w[i])>1 for i in triple):
                        c=var('claim%d'%len(goals));s.Add(c>=0)
                        goals.append(c)
                        for i in triple:tax[i].append(c)
        self.obj=sum(goals)+sum(pop)
        rays=sorted({e for t in links for e in arcs(t)})
        costs={}
        for k,e in enumerate(rays):
            ee=opposite(e,5)
            if ee==e:costs[e]=0
            elif ee>e:costs[e]=var('ray%d'%k)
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
        potentials=defaultdict(lambda:var('pot%d'%len(potentials)))
        @functools.cache
        def tr(i,x,y):
            if not anchors:return 0
            prev=shift(i,-1,5)
            cut=cuts[i]
            p=var('tr%d'%tr.cache_info().misses)
            for a in sorted(states[cut]):
                if cut==i and y!=None and y!=a:continue
                if cut==prev and x!=None and x!=a:continue
                ps=0 if x!=None and prev==cut else potentials[a,prev if x!=None else i,x]
                pt=0 if y!=None and i==cut else potentials[a,i,y]
                s.Add(p<=pt-ps)
            return p
        for e in rays:
            (i,d),(j,g)=e
            v=ys[i,d]+ys[j,-g]+costs[e]
            for (i,d),(j,g) in (e,rev(e)):
                if d==1:v+=tr(i,None,(j,g))
                if g==1:v+=tr(j,(shift(i,d,5),d),None)
            self.allcols[e]=v
        for t in sorted(links):
            v=sum(ys[i,-1]+ys[i,1] for i,d in t)+sum(costs[e] for e in arcs(t))-(10-2*len(t))*y+2*reserve
            for k,(i,d) in enumerate(t):
                p,q=t[k-1],t[(k+1)%len(t)]
                if d==-1:p,q=rev((p,q))
                j,g=p
                v+=tr(i,(shift(j,g,5),g),q)
            self.cols[amount(t)].append(v)
            self.allcols[t]=v
        self.c={}
        neg=[]
        for i,t in enumerate(self.u):
            c=self.c[t]=var('c%d'%i)
            n=s.NumVar(0,s.infinity(),'n%d'%i)
            neg.append(n);s.Add(c+n>=0)
            for e in self.cols[t]:s.Add(e>=c)
        for t,e in self.allcols.items():
            if len(t)==2:s.Add(e>=0)
        s.Minimize(sum(neg))
        self.criterion=s.RowConstraint(1,s.infinity(),'needed')
        self.objvar=var('strict')
        s.Add(self.obj==self.objvar)
        self.criterion.SetCoefficient(self.objvar,1)
    def split(self,sup,good):
        for t,c in self.c.items():
            self.criterion.SetCoefficient(c,float(sup.get(t,0)))
            c.SetLb(0 if t in good else -self.s.infinity())
        if self.s.Solve()!=pywraplp.Solver.OPTIMAL:
            for t,c in self.c.items():c.SetLb(0 if t in sup else -self.s.infinity())
            if self.s.Solve()!=pywraplp.Solver.OPTIMAL:
                for t,c in self.c.items():c.SetLb(-self.s.infinity())
                if self.s.Solve()!=pywraplp.Solver.OPTIMAL:return
        strict=self.objvar.solution_value()>1e-8
        scale=max([abs(v.solution_value()) for v in self.c.values()]+[self.objvar.solution_value()])
        v={t:Fraction(c.solution_value()/scale).limit_denominator(10000) for t,c in self.c.items()}
        den=math.lcm(*(x.denominator for x in v.values()))
        row=[[t,int(den*x)] for t,x in v.items() if x]
        assert sum(v[t]*n for t,n in sup.items())>0 or strict
        return ('v',row,strict)
