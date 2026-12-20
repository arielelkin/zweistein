"""Exploratory filtering of five-letter pentagon systems."""
from pentagon_high_stars import *
from itertools import combinations,combinations_with_replacement
from pentagon_high_partner import edge
from collections import Counter
import glob,sys,time

def setup(w,anchor=False,classes=False):
    return model(w,4,classes,anchor,True)

def plus(s,w,a,x,hh,rays,extra=True):
    mates=defaultdict(list)
    for ((i,d),(j,g)),lst in rays.items():
        p=shift(i,-1 if d==-1 else 0,5)
        q=shift(j,-1 if g==1 else 0,5)
        assert w[p]==w[q]
        if p!=q:
            mates[p]+=lst;mates[q]+=lst
    for b in (0,5):
        row=range(b,b+5)
        for t in combinations(row,3):
            s.add(sum(v for i in t for v in mates[i])>0)
        for j in row:
            m,l,r,h=[shift(j,i,5) for i in (-2,-1,1,2)]
            if w[l]==w[j]:s.add(a[j]+2*a[l]>1,a[j]+2*a[r]>1)
            if extra and w[l]==w[j] and w[l]==w[r]:
                # remove the two middle adjacent equal sides, compare directions
                pass
            if extra and all(w[i] not in w[5-b:10-b] and w[i]!=w[j] for i in row if i!=j):
                inner={shift(j,i,5) for i in (2,3,4)}
                s.add(z3.Or([sum(a[i] for i,d in t)==2 for t in x if len(t)==3 and set(amount(t))<=inner]))
    return mates

def searchex(w,mm,a,x,hh):
    sup={amount(t) for t,v in x.items() if mm.eval(v).as_fraction()}
    av=[mm.eval(i).as_fraction() for i in a]
    high=[i for i in range(10) if mm.eval(hh[i]).as_fraction()]
    good={amount(t) for t in x if sum(av[i] for i,d in t)==2}
    extra={p for n in range(5,9) for p in combinations_with_replacement(high,n) if sum(av[i] for i in p)==2}
    gl=search(w,sup,4,500) or search(w,sup|extra,8,4000) or search(w,good|extra,8,4000)
    if not gl:gl=search(w,sup|extra,16,22000)
    if not gl:print('details',''.join(map(str,w)),sorted(sup),*[str(v) for v in av], [str(mm.eval(v)) for v in hh],str(mm.eval(z3.Real('q'))))
    else:assert set(check(w,*gl))<=good|extra
    return gl

def tryit(w,cells,anchor=False,classes=False,timeout=40000):
    s,a,x,hh,rays,high=setup(w,anchor,classes)
    plus(s,w,a,x,hh,rays)
    def block(gl):s.add(z3.Or([sum(a[i] for i in k)!=2 for k in check(w,*gl)]))
    for gl in cells:block(gl)
    s.set(timeout=timeout)
    for j in range(30):
        result=s.check()
        if result!=z3.sat:return str(result)
        gl=searchex(w,s.model(),a,x,hh)
        if not gl:return 'bad'
        cells.append(gl);block(gl)
    return 'cap'

if __name__=='__main__':
    data=json.load(open('/tmp/z5wait.json'))
    for name,cells in list(data.items())[::-1][int(sys.argv[1])::int(sys.argv[2])]:
        print('visit',name,len(cells),flush=True)
        start=time.monotonic()
        typ=tryit(tuple(map(int,name)),cells,*map(int,sys.argv[3:]))
        print('time',name,round(time.monotonic()-start,1),flush=True)
        print('result',name,typ,len(cells),json.dumps(cells,separators=(',',':')),flush=True)
