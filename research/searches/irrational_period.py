"""Small quotient attack on the three surviving transport models."""
from fractions import Fraction as F
import json
from pathlib import Path
from .irrational_transport import allrings
from research.discovery.smith_period import witness_for

E=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def solve(data,bound):
    rings=allrings(data['remaining'])
    def options(a):
        if a is None:
            return [(0,t) for i,t in rings if i==0]
        return [(a,t[a%6:]+t[:a%6]) for i,t in rings if i==a//6*6]
    for size in range(2,bound+1):
        for m in range(1,size+1):
            if size%m:
                continue
            n=size//m
            for r in range(m):
                def index(x,y):
                    return (x+r*(y//n))%m+m*(y%n)
                def choose(known):
                    if len(known)==size:
                        return known
                    idx=min(i for i in range(size) if i not in known)
                    for a,t in options(labels.get(idx)):
                        patch={}
                        for k,(dx,dy) in enumerate(E):
                            j=index(idx%m+dx,idx//m+dy)
                            b=t[k]//6*6+(t[k]-k-3)%6
                            if j==idx and b!=a or j in labels and b!=labels[j] or j in patch and b!=patch[j]:
                                break
                            patch[j]=b
                        else:
                            prior=set(labels)
                            labels.update(patch)
                            sol=choose(known|{idx:a})
                            if sol:
                                return sol
                            for j in patch.keys()-prior:
                                del labels[j]
                labels={0:0}
                sol=choose({})
                if sol:
                    return m,n,r,sol

def develop(data,model):
    m,n,r,sol=model
    def state(x,y):
        return sol[(x+r*(y//n))%m+m*(y%n)]
    def shape(a):
        p=data['polygons'][a//12]
        if a%12>=6:
            p=[(x,-y) for x,y in p[::-1]]
        return p[a%6:]+p[:a%6]
    def walk(x,y):
        p=shape(0)
        def step(p,k,b):
            A,B=p[(k+1)%6],p[k]
            q=shape(b)
            c,d=q[(k+3)%6],q[(k+4)%6]
            u,v=d[0]-c[0],d[1]-c[1]
            x,y=B[0]-A[0],B[1]-A[1]
            s,t=F(x*u+y*v,u*u+v*v),F(y*u-x*v,u*u+v*v)
            assert s*s+t*t==1
            return [(A[0]+s*(i-c[0])-t*(j-c[1]),A[1]+t*(i-c[0])+s*(j-c[1])) for i,j in q]
        for j in range(1,abs(x)+1):
            p=step(p,0 if x>0 else 3,state(j if x>0 else -j,0))
        for j in range(1,y+1):
            p=step(p,1,state(x,j))
        return p
    def period(x,y):
        q=walk(x,y)
        d=q[0]
        assert all((u-d[0],v-d[1])==(a,b) for (a,b),(u,v) in zip(shape(0),q))
        return d
    tiles=[(state(i,j)//12,walk(i,j)) for j in range(n) for i in range(m)]
    return witness_for(data,tiles,[period(m,0),period(-r,n)],'trivalent lattice quotient')

if __name__=='__main__':
    data=json.loads(Path('research/certificates/irrational-hexagons.json').read_text())
    out=[]
    for r in data['examples'][-3:]:
        sol=solve(r,12)
        print(r['id'],sol,flush=True)
        if sol:
            witness=develop(r,sol)
            print(witness,flush=True)
            out.append(dict(id=r['id'],polygons=r['polygons'],model=sol,**witness))
    import sys
    Path(sys.argv[1]).write_text(json.dumps(out)+'\n')
