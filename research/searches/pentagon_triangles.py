"""Exploratory angular inequalities on all ten triangles in a convex pentagon."""
from pentagon_spurious import *

def geometry(w,a,mode=0):
    s=z3.Solver()
    for i in range(10):
        s.add(a[i]>0,a[i]<1,a[i]+a[shift(i,1,5)]!=1)
    lengths=z3.Reals(' '.join('side%d'%i for i in range(max(w)+1)))
    s.add(z3.Distinct(lengths))
    for l in lengths:s.add(l>0)
    diag=z3.Reals(' '.join('diag%d'%i for i in range(10)))
    for l in diag:s.add(l>0)
    def side(i,j):
        if shift(i,1,5)==j:return lengths[w[i]]
        if shift(j,1,5)==i:return lengths[w[j]]
        if shift(i,2,5)==j:return diag[i]
        assert shift(j,2,5)==i
        return diag[j]
    d={}
    for i in range(10):
        x,y=z3.Reals('sub%da sub%db'%(i,i))
        d[i,1]=z3.RealVal(0);d[i,2]=x;d[i,3]=y;d[i,4]=a[i]
        s.add(x>0,x<y,y<a[i])
    sas=defaultdict(list)
    for b in (0,5):
        s.add(sum(a[b:b+5])==3)
        for t in combinations(range(b,b+5),3):
            r=[d[i,(t[j-1]-i)%5]-d[i,(t[(j+1)%3]-i)%5] for j,i in enumerate(t)]
            l=[side(t[j-1],t[(j+1)%3]) for j in range(3)]
            s.add(sum(r)==1)
            for i,j in combinations(range(3),2):
                s.add((r[i]<r[j])==(l[i]<l[j]),(r[i]>r[j])==(l[i]>l[j]))
                k=3-i-j
                sas[tuple(sorted([str(l[i]),str(l[j])]))].append((r[k],l[k]))
                if mode:s.add(l[i]+l[j]>l[k])
    for pairs in sas.values():
        for (u,p),(v,q) in combinations(pairs,2):
            s.add((p<q)==(u<v),(p>q)==(u>v))
    return s

def run(name,cells,anch=1,cl=0,tout=30000):
    w=tuple(map(int,name))
    s,a,x,hh,rays,high=setup(w,anch,cl)
    plus(s,w,a,x,hh,rays)
    g=geometry(w,a,1)
    g.set(timeout=8000)
    s.set(timeout=tout)
    def block(gl):s.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    cuts=[]
    start=time.monotonic()
    for j in range(150):
        if time.monotonic()-start>100:return 'cap',cuts
        result=s.check()
        if result!=z3.sat:return str(result),cuts
        mm=s.model()
        av=[mm.eval(i).as_fraction() for i in a]
        sup={amount(t) for t,v in x.items() if mm.eval(v).as_fraction()}
        good={amount(t) for t in x if sum(av[i] for i,d in t)==2}
        gl=search(w,sup,4,500) or search(w,sup,8,4000) or search(w,good,8,4000)
        if gl:
            cells.append(gl);block(gl);continue
        req={sum(a[i] for i in u)==2:u for u in sorted(sup)}
        rt=g.check(*req)
        if rt==z3.unsat:
            cut=[req[b] for b in g.unsat_core()]
            s.add(z3.Or([sum(a[i] for i in u)!=2 for u in cut]))
            cuts.append(cut)
            print('cut',name,len(cut),len(cuts),flush=True)
            continue
        if rt==z3.unknown:return 'geo?',cuts
        gl=searchex(w,mm,a,x,hh)
        if not gl:return 'bad',cuts
        cells.append(gl);block(gl)
    return 'cap',cuts

if __name__=='__main__':
    data=json.load(open('/tmp/z5wait.json'))
    for f in glob.glob('/tmp/z5sp?.log'):
        for line in open(f):
            if line.startswith('result '):
                _,name,typ,m,gl=line.split()
                if typ=='unsat':del data[name]
                else:data[name]=json.loads(gl)
    for name,cells in list(data.items())[::-1][int(sys.argv[1])::int(sys.argv[2])]:
        print('visit',name,len(cells),flush=True)
        start=time.monotonic()
        typ,cuts=run(name,cells,*map(int,sys.argv[3:]))
        print('time',name,round(time.monotonic()-start,1),flush=True)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),json.dumps(cuts,separators=(',',':')),flush=True)
