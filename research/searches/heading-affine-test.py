import runpy
globals().update(runpy.run_path("research/searches/heading-affine-recon.py"))
allm=masks()
E,O=[{recurrent(m,t) for m in allm} for t in (0,1)]
print(len(E),len(O))
cases=list(product(E,O))
for n in (2,4,6,8):
 a,b=[{m:transitions(m,t,0,n,True)+transitions(m,t,1,n,True) for m in {c[t]for c in cases}} for t in (0,1)]
 cases=[(M,N) for M,N in cases if not cyc2(M,N,a,b)]
 print(n,len(cases),*(len({c[t]for c in cases})for t in (0,1)),flush=True)
def openedges(m,opp,n):
 out=[]
 for d in (0,1):
  for h in (0,1):
   for a,b in transitions(m,opp,d,n-2*h,False):
    for bits in product(range(2),repeat=4*h):
     u=bits[:h]+a+bits[h:2*h]
     v=bits[2*h:3*h]+b+bits[3*h:]
     out.append(((u,d,h),(v,d^opp,1-h)))
 return out
for n in (5,7,9):
 a,b=[{m:openedges(m,t,n)for m in {c[t]for c in cases}}for t in (0,1)]
 cases=[(M,N) for M,N in cases if cyc2(M,N,a,b)]
 print(n,len(cases),*(len({c[t]for c in cases})for t in (0,1)),flush=True)
 if not cases:break
print(cases[:5])
for n in (10,12):
 a,b=[{m:transitions(m,t,0,n,True)+transitions(m,t,1,n,True) for m in {c[t]for c in cases}}for t in (0,1)]
 cases=[(M,N) for M,N in cases if not cyc2(M,N,a,b)]
 print(n,len(cases),*(len({c[t]for c in cases})for t in (0,1)),flush=True)
 if not cases:break
