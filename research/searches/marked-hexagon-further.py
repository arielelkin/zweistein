"""Refine unresolved spacing benchmark cases by exact edge propagation."""
import importlib,sys
from itertools import product
from collections import Counter
m=importlib.import_module("marked-hexagon-spacing")
r=m.r
def search(q,u,v,h=None):
    adj=[[] for _ in range(u*v)]
    for y,x in product(range(v),range(u)):
        for d,(dx,dy) in enumerate(((1,0),(0,1),(-1,1))):
            i=y*u+x
            if h is None and (x+dx<0 or x+dx>=u or y+dy>=v): continue
            j=((y+dy)%v)*u+(x+dx+(h or 0)*((y+dy)//v))%u
            adj[i].append((d,j))
            adj[j].append((d+3,i))
    def visit(w,stack):
        while stack:
            i=stack.pop()
            for d,j in adj[i]:
                t=0
                for a in r.bits(w[i]):
                    t|=q[d][a]
                t&=w[j]
                if not t: return False
                if t!=w[j]:
                    w[j]=t
                    stack.append(j)
        k=min((j for j in range(len(w)) if w[j].bit_count()>1),
              key=lambda j:w[j].bit_count(),default=None)
        if k is None: return True
        for a in r.bits(w[k]):
            v=w.copy()
            v[k]=1<<a
            if visit(v,[k]):return True
        return False
    w=[(1<<24)-1]*(u*v)
    if h is not None: w[0]=1+(1<<12)
    return visit(w,list(range(u*v)))

def refine(edges,b):
    q=tuple(tuple(r.mask(j^1 for j in m.S if edges.get((d,i,j),0)&b) for i in m.S) for d in range(3))
    q+=tuple(tuple(r.mask(j for j in m.S if q[d][j]>>i&1) for i in m.S) for d in range(3))
    for area in range(9,21):
        for u in range(1,area+1):
            if area%u: continue
            for h in range(u):
                if search(q,u,area//u,h): return area
    if not search(q,6,6):return 'empty'
    return 'unknown'
