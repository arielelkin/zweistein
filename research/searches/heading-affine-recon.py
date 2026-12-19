from itertools import product,combinations
from math import gcd
from functools import cache
def norm(v):
 g=gcd(*v)
 if not g:return (0,0,0)
 if v<(0,0,0):g=-g
 return tuple(x//g for x in v)
def cross(u,v):return norm(tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)))
def dot(u,v):return sum(x*y for x,y in zip(u,v))
cube=list(product(range(2),repeat=3))
full=(1<<64)-1
def masks():
 m=set()
 for s in (1,-1):
  grid=range(-2,3) if s==1 else range(-1,2)
  N={cross(a,b) for a,b in combinations(product(grid,repeat=3),2)}
  print(len(N))
  for n in N:
   eq={}
   for t,(a,b) in enumerate(product(cube,repeat=2)):
    v=dot(n,a)+s*dot(n,b)
    if s==1 or v==0:eq[v]=eq.get(v,0)|1<<t
   m.update(eq.values())
 print("hyper",len(m))
 done={full}
 for e in sorted(m, key=int.bit_count,reverse=True):
  done.update([x&e for x in done])
 return done
def bit(a,b,d,opp):
 if not opp:b=b[::-1]
 if d:a,b=a[::-1],b[::-1]
 return 1<<(8*cube.index(a)+cube.index(b))
def rowedges(width,d,opp,wrap):
 states=list(product(range(2),repeat=width))
 edges=[]
 for a,b in product(states,repeat=2):
  mask=0
  for i in range(0,width if wrap else width-2,2):
   def tri(t):return tuple(t[(i+r)%width] for r in range(3))
   mask|=bit(tri(a),tri(b),d,opp)
  edges.append((a,b[1:]+b[:1],mask))
 return edges
@cache
def graph(n,opp):
 return [(a,b,m,d) for d in range(opp+1) for a,b,m in rowedges(n,d,opp,True)]
def cycle(M,n,opp):
 edges=[((a,d),(b,d^opp)) for a,b,m,d in graph(n,opp) if not m&~M]
 live={a for a,b in edges}
 while live:
  keep={a for a,b in edges if b in live}
  if keep==live:return True
  live=keep
 return False
if __name__=="__main__":
 allm=masks()
 print(len(allm))
 for opp in (0,1):
  ms=allm
  for n in (2,4,6):
   ms=[m for m in ms if not cycle(m,n,opp)]
   print(opp,n,len(ms),max(map(int.bit_count,ms)))
def recurrent(m,opp):
 edges=[]
 for a,b in product(cube,repeat=2):
  bitval=bit(a,b,0,opp)
  if m&bitval:edges.append(((a[0],b[0]),(a[-1],b[-1]),bitval))
 paths={(a,b) for a,b,c in edges}
 for _ in range(2):
  paths|={(a,d)for a,b in paths for c,d in paths if b==c}
 return sum(c for a,b,c in edges if (b,a) in paths)
def transitions(m,opp,d,n,wrap):
 V=[(a,b)for a,b in product(cube,repeat=2) if bit(a,b,d,opp)&m]
 start=V
 for i in range(1,(n//2 if wrap else (n-1)//2)):
  V=[(a+c[1:],b+e[1:]) for a,b in V for c,e in start if a[-1]==c[0] and b[-1]==e[0]]
 if wrap:
  return [((a[:-1],d),(b[1:],d^opp)) for a,b in V if a[0]==a[-1] and b[0]==b[-1]]
 return V
def cyc2(M,N,a,b):
 edges=a[M]+b[N]
 live={u for u,v in edges}
 while live:
  new={u for u,v in edges if v in live}
  if new==live:return True
  live=new
 return False
