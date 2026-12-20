"""Exploratory relaxations of high-valence vertices."""
from pentagon_six_lengths import *
from pentagon_high_partner import shift,rev

def model(w,k=4,classes=True,anchor=False,with_rays=False):
    stars=set().union(*(ring_set(w,j) for j in range(3,k+1)))
    s=z3.Solver()
    m=z3.Real('q')
    s.add(m>0)
    a=z3.Reals(' '.join('a%d'%i for i in range(10)))
    for i,v in enumerate(a):
        s.add(0<v,v<1,v+a[i-i%5+(i-1)%5]!=1)
    s.add(sum(a[:5])==3,sum(a[5:])==3)
    for b in (0,5):
        for i in range(5):
            j,t,l,r,h=[b+(i+x)%5 for x in range(5)]
            if w[j]==w[h] and w[t]!=w[r]:
                s.add(z3.Or(a[t]!=a[h],a[l]!=a[r]))
            if w[j]==w[h] and w[t]==w[l]:
                s.add(z3.Or(a[j]+a[l]!=1,z3.And(2*a[j]!=1,3*a[j]!=2,3*a[l]!=2)))
            if w[j]==w[l]:
                s.add(a[j]+a[l]!=1,a[t]+a[r]!=1)
    d=defaultdict(list);b=defaultdict(list)
    var={}
    wt={}
    for j,wc in enumerate(sorted(stars)):
        v=z3.Real('w%d'%j)
        var[wc]=v
        u=amount(wc)
        wt.setdefault(u,[]).append(v)
        s.add(v>=0)
        for i,h in wc:d[i].append(v)
        for e in arcs(wc):b[e].append(v)
    for u,vs in wt.items():s.add(z3.Implies(sum(vs)>0,sum(a[i] for i in u)==2))
    hv=z3.Real('high');s.add(hv>=0,2*(hv+sum(var.values()))==3*(1+m))
    hh=z3.Reals(' '.join('h%d'%i for i in range(10)))
    for i in range(10):s.add(hh[i]>=0,sum(d[i])+hh[i]==(1 if i<5 else m))
    s.add(sum(hh)>=(k+1)*hv,z3.Implies(hv==0,sum(hh)==0))
    hf=defaultdict(list)
    high={}
    for j,e in enumerate(sorted(b)):
        v=z3.Real('b%d'%j)
        s.add(v>=0);b[e].append(v);high[e]=v
        for (i,h),r in zip(e,(1,-1)):hf[i,h*r].append(v)
    for e in b:s.add(sum(b[e])==sum(b[opposite(e,5)]))
    for i,h in hf:s.add(sum(hf[i,h])==hh[i])
    if classes:
        for j in range(3,6):
            s.add(sum(z3.If(j*a[i]>2,hh[i],0) for i in range(10))<=(j-1)*hv)
    if anchor:anchored(s,w,var,high)
    if with_rays:return s,a,var,hh,b,high
    return s,a,var,hh

def anchored(s,w,var,high):
    # Neighbour transitions at low stars. A neighbour state at a side
    # is the indexed corner and hand of that neighbour at the side start.
    pairs=defaultdict(list)
    for t,v in var.items():
        for k,(i,h) in enumerate(t):
            prev,nxt=t[k-1],t[(k+1)%len(t)]
            if h<0:prev,nxt=rev((prev,nxt))
            j,d=prev
            pairs[i,(shift(j,d,5),d),nxt].append(v)
    # Use a separate intermediate node for each high corner.
    for e,v in high.items():
        for (i,h),(j,g) in (e,rev(e)):
            if h==1:pairs[i,None,(j,g)].append(v)
            if g==1:pairs[j,(shift(i,h,5),h),None].append(v)
    cnt=0
    for b in (0,5):
        cut=min(range(b,b+5),key=lambda i:w.count(w[i]))
        states=sorted({y for i,x,y in pairs if i==cut and y is not None})
        flow=defaultdict(list)
        for (i,x,y),terms in pairs.items():
            if not b<=i<b+5:continue
            row=[]
            for h in states:
                if i==cut and y is not None and h!=y:continue
                if shift(i,-1,5)==cut and x is not None and h!=x:continue
                z=z3.Real('co%d'%cnt);cnt+=1
                row.append(z);s.add(z>=0)
                flow[h,i if x==None else shift(i,-1,5),x].append(z)
                flow[h,i,y].append(-z)
            s.add(sum(row)==sum(terms))
        for terms in flow.values():s.add(sum(terms)==0)
