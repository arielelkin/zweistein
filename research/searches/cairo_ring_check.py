"""Verify and develop the Cairo ring certificates independently of search."""
from pathlib import Path
import json
from itertools import permutations
from sage.all import QuadraticField,AA,vector,matrix,ZZ
K=QuadraticField(3,'w',embedding=AA(3).sqrt())
w=K.gen()
D=[vector(K,[1,0])]
for i in range(11):
    x,y=D[-1]
    D.append(vector(K,[(w*x-y)/2,(x+w*y)/2]))
root=Path('research/certificates')
records=json.loads((root/'partial-contact-cairo-remaining-eighteen-residual-colors.json').read_text())['records']
def native(fid):
    r=next(r for r in records if r['flat_id']==fid)
    return [[vector(K,t) for t in r['arm_forms'][4*i:4*i+4]+[r['e_forms'][i]]] for i in range(2)]
def check(original):
    fid=239 if original==906 else original
    data=json.loads((root/f'cairo-ring-{fid}.json').read_text())
    W=native(fid)
    samples=[[1]]
    if fid==239:
        samples=[[1,w/4],[1,w/3]]
        assert [[(p[0]+p[1]*(21*w+16)/97) for p in t] for t in W]==[[p[0] for p in t] for t in native(906)]
    point=vector(K,[1,K(1)/2] if fid==239 else [1])
    if fid in (46,49):
        samples=[[1,w/3 if fid==46 else 0],[1,w]]
        point=vector(K,[1,K(3)/4 if fid==46 else K(1)/4])
        for p,q in zip(native(46),native(49)[::-1]):
            for x,y in zip(p,q):
                assert x==vector(K,[y[0]+3*w*y[1],-2*y[1]])
    if original==906:point=vector(K,[1,(21*w+16)/97])
    return develop(original,data,W,point,samples)

def develop(original,data,W,point,samples):
    A={};L={};M={};H={};N={};F=[]
    for i,r in enumerate(data):
        f=[(i,j) for j in range(len(r['angles']))]
        F.append(f)
        assert len(f)==len(r['mates'])==len(r['lengths'])
        for d in f:
            j=d[1]
            A[d]=r['angles'][j]
            N[d]=f[(j+1)%len(f)]
            L[d]=vector(K,r['lengths'][j])
            assert all(L[d]*vector(K,z)>=0 for z in samples) and L[d]*point>0
            M[d]=tuple(r['mates'][j])
            H[d]=sum((180-a)//30 for a in r['angles'][1:j+1])
        lengths=[];angles=[]
        for d in f:
            if A[d]!=180:
                angles.append(A[d])
                t=L[d];s=N[d]
                while A[s]==180:
                    t=t+L[s];s=N[s]
                lengths.append(t)
        assert angles==[120,90,120,90,120]
        a,b,c,d,e=W[r['kind']]
        assert b-c==w*(d-a) and e==w*c+d-2*a
        assert lengths==([d,c,b,a,e] if r['reflected'] else [a,b,c,d,e])
    for d in M:
        assert M[M[d]]==d and L[d]==L[M[d]]
        x=d;total=0
        while total<360:
            total+=A[x]
            x=N[M[x]]
        assert total==360 and x==d
    # Visit directed frames. Vertex sums above are checked again on lifted darts.
    queue=[(0,0)]
    origin={queue[0]:vector(K,[0,0])}
    periods=set();polys=[];kinds=[]
    def offsets(i,h):
        p=vector(K,[0,0]);V={}
        for d in F[i]:
            V[d]=p
            p=p+(L[d]*point)*D[(h+H[d])%12]
        assert p==0
        return V
    lifted={}
    for i,h in queue:
        V=offsets(i,h)
        polys.append([origin[i,h]+V[d] for d in F[i] if A[d]!=180])
        kinds.append(data[i]['kind'])
        for d in F[i]:
            m=M[d];j=m[0];k=(h+H[d]+6-H[m])%12
            lifted[d,h]=m,k
            U=offsets(j,k)
            q=origin[i,h]+V[N[d]]-U[m]
            assert q+U[N[m]]==origin[i,h]+V[d]
            if (j,k) not in origin:
                origin[j,k]=q;queue.append((j,k))
            else:periods.add(tuple(q-origin[j,k]))
    assert len(set(i for i,h in queue))==len(F)
    for x,y in lifted.items():
        assert x!=y and lifted[y]==x
        total=0;z=x
        while total<360:
            total+=A[z[0]]
            m,k=lifted[z]
            z=N[m],k
        assert z==x and total==360
    area=sum(matrix(K,[p,q]).det() for poly in polys for p,q in zip(poly,poly[1:]+poly[:1]))/2
    for a,b in permutations(sorted(periods),2):
        T=matrix(K,[a,b])
        if T.det()==area and all(all(x in ZZ for x in vector(K,p)*T.inverse()) for p in periods):
            break
    else: raise ValueError(periods)
    while True:
        u,v=T.rows()
        if u*u>v*v:
            T=matrix(K,[v,-u]);continue
        if 2*abs(u*v)<=u*u:break
        T=matrix(K,[u,v-u if u*v>0 else v+u])
    assert T.det()==area and all(all(x in ZZ for x in vector(K,p)*T.inverse()) for p in periods)
    print(original,len(polys),kinds.count(0),T.rows())
    def numbers(v):return list(map(float,v))
    return dict(id=f'cairo-ring-{original}',basis=[numbers(v) for v in T.rows()],faces=[[numbers(v) for v in poly] for poly in polys],kinds=kinds)
if __name__=='__main__':
    out=[check(i) for i in (239,575,759,906,46,49)]
    (root/'cairo-ring-drawings.json').write_text(json.dumps(out,indent=2)+'\n')
