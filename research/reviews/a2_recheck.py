"""Independent checks for A2 order patches, mobile assignment and old chord metrics."""
from sage.all import QuadraticField, matrix, vector, NumberField, PolynomialRing, QQ, AA
from collections import Counter, defaultdict
from pathlib import Path
import json
import itertools as it

root=Path(__file__).resolve().parents[1]/'certificates'
chord=json.loads((root/'a2-chord-metrics.json').read_text())
seam=json.loads((root/'a2-seam-exchange.json').read_text())

def source():
    x=PolynomialRing(QQ,'x').gen()
    K=NumberField(x**4-x**2-1,'g',embedding=AA((1+AA(5).sqrt())/2).sqrt())
    g=K.gen()
    assert g>1
    shapes=(((0,g**4),(0,2),(0,1),(0,0),(g,0),(g**3,0),(g**3,1),(g**3,g**2),(g,g**2),(g,g**4)),
            ((0,g**3),(0,1/g),(0,0),(1,0),(g**2,0),(g**2,g),(1,g),(1,g**3)))
    def faces(d,t):
        if not d:
            yield t,shapes[t]
        elif t==1:
            yield from faces(d-1,0)
        else:
            for i,f in faces(d-1,0):
                yield i,[(g**(d+3)-y,x) for x,y in f]
            for i,f in faces(d-1,1):
                yield i,[(x,g**(d+4)-y) for x,y in f]
    def interior(depth):
        stars=defaultdict(list)
        patch=list(faces(depth,0))
        def bd(p):
            x,y=p
            return (x in (0,g**(3+depth)) or y in (0,g**(4+depth))
                    or (x>=g**(1+depth) and y>=g**(2+depth)))
        for i,(t,f) in enumerate(patch):
            for j,p in enumerate(f):
                if not bd(p):
                    stars[p].append((i,j))
        return patch,stars
    patch,stars=interior(6)
    assert (len(patch),len(stars))==(21,56)
    rank=seam['rank']
    for (t,f),(s,d,m) in zip(patch,rank['poses'],strict=True):
        assert t==s
        for p,(x,y) in zip(f,shapes[t],strict=True):
            for c,b,v in zip(p,d,m):
                assert c==K(b)+(1 if v>0 else -1)*(x,y)[abs(v)-1]
    atlas=sorted(set(tuple(sorted(10*patch[i][0]+j for i,j in st)) for st in stars.values()))
    assert len(atlas)==20
    M=matrix(QQ,[[st.count(j) for j in range(18)] for st in atlas])
    assert M.matrix_from_rows(list(range(15))+[16,17,18]).det()==256
    assert list(M.solve_right(vector(QQ,[4]*20)))==rank['right_angle_counts']
    for i,j in [(9,8),(19,18)]:
        for h in (6,7):
            assert [(j,h+1),(i,h)] in stars.values()
    assert [(9,1),(19,1)] in stars.values()
    for i,sig in seam['signatures'].items():
        f=patch[int(i)][1]
        assert all(p in stars for p in f)
        vals=[len(stars[p]) for p in f if len(stars[p])>2]
        assert vals==sig or vals[:1]+vals[:0:-1]==sig
    f=patch[8][1]
    assert {p for p in f if len(stars[p])==4}==set(f)&set(patch[18][1])&{p for p in f if len(stars[p])>2}
    patch,stars=interior(11)
    S={int(k):v for k,v in seam['assignment']['states'].items()}
    assert len(S)==169
    assert set(S)=={i for i,(t,f) in enumerate(patch) if all(p in stars for p in f)}
    traces={}
    for i,row in S.items():
        f=patch[i][1]
        if sum(x*v-y*u for (x,y),(u,v) in zip(f,f[1:]+f[:1]))<0:
            f=f[:1]+f[:0:-1]
        chain=[p for p in f if len(stars[p])>2]
        assert len(row)==len(chain)
        word=''.join('o'+w for w in row)
        assert word.count('+')==word.count('-')==2
        n=word.rindex('+')-word.index('+')
        assert {n,len(word)-n}<={4,5}
        for p,q,w in zip(chain,chain[1:]+chain[:1],row):
            assert w in ('','+','-','+-','-+')
            if (q,p) in traces:
                assert traces[q,p]==''.join('-' if s=='+' else '+' for s in w[::-1])
            assert (p,q) not in traces
            traces[p,q]=w
    print('6,11 geometry and mobile states OK')

K=QuadraticField(3,'r')
r=K.gen()

def local():
    cv=lambda w:[K(s) for s in w]
    A,B=[list(map(cv,p)) for p in chord['local']['prototypes']]
    def sub(v,w):
        return [a-b for a,b in zip(v,w)]
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    def det(v,w):
        return v[0]*w[1]-v[1]*w[0]
    def dist(p,q):
        return dot(sub(p,q),sub(p,q))
    def sides(p):
        return zip(p,p[1:]+p[:1])
    def isolated(p,q):
        return any(all(det(sub(b,a),sub(c,a))<=0 for c in r)
                   for t,r in ((p,q),(q,p)) for a,b in sides(t))
    lengths=cv(chord['local']['lengths'])
    assert len(set(lengths))==6 and len({a+b for a in lengths for b in lengths})==21
    for p,w,angles in ((A,lengths[:4]+[1],[120,90,120,90,120]),(B,lengths[4:],[120,90,120,120,120,150])):
        assert p[0]==[1,0] and p[-1]==[0,0]
        for j,(a,b) in enumerate(sides(p)):
            assert dist(a,b)==w[j]**2 and 1<=w[j]<2
            assert dot(sub(p[j-1],a),sub(b,a))==w[j-1]*w[j]*{120:-K(1)/2,150:-r/2,90:0}[angles[j]]
            assert all(det(sub(b,a),sub(c,a))>0 for c in p if c!=a and c!=b)
    for patch in chord['local']['patches']:
        f=[list(map(cv,p)) for p in patch['faces']]
        assert len(f)==4 and all(isolated(p,q) for p,q in it.combinations(f,2))
        for t,p in zip(patch['kinds'],f,strict=True):
            orig=(A,B)[t]
            assert len(orig)==len(p)
            assert any(all(dist(a,b)==dist(h[i],h[j]) for i,a in enumerate(p) for j,b in enumerate(p))
                       for q in (orig,orig[::-1]) for k in range(len(p)) for h in [q[k:]+q[:k]])
        for i,j in ((0,-1),(-1,0)):
            p=f[0][i]
            assert p==f[1][j]
            flanks=(f[0][1 if i==0 else -2],f[1][1 if j==0 else -2])
            assert any(all((p,s) in sides(t) or (s,p) in sides(t) for s in flanks) for t in f[2:])
    print('three exact four-face packings OK')

def metrics():
    # Project closure to the independent length classes before solving.
    rows=[[2,0,-r,-1,0,0,0,0,0,1],[0,2,1,-r,0,0,0,0,0,-r],
          [0,0,0,0,2,0,-r,-r,0,1],[0,0,0,0,0,2,1,-1,-2,-r]]
    P=[(i,i+s) for i in range(4) for s in (1,-1) if i//2==(i+s)//2]
    Q=[(i,j) for i,j in it.permutations(range(5,9),2) if abs(i-j)==1]
    counts=Counter()
    got=[]
    for ab,cd,k,ef,hl in it.product(Q,P,(0,3),Q,P):
        b=list(range(10))
        for edge,c in zip(((0,3),(4,8),(k,4),(3-k,8)),(ab,cd,ef,hl)):
            for i,j in zip(edge,c):
                b=[b[i] if t==b[j] else t for t in b]
        M=matrix(K,[[int(i==j) for i in sorted(set(b))] for j in b])
        N=M*(matrix(K,rows)*M).right_kernel().basis_matrix().transpose()
        d=N.ncols()
        counts[d]+=1
        if not any(N[9]):continue
        if d==1:
            assert any(not 1<x/N[9,0]<2 for x in N.column(0)[:9])
            continue
        assert d==2
        i=next(i for i in range(9) if N.matrix_from_rows([9,i]).det())
        a,m=(N*N.matrix_from_rows([9,i]).inverse()).columns()
        if any(not 1<x<2 and not y for x,y in zip(a[:9],m[:9])):continue
        intervals=[sorted(((1-x)/y,(2-x)/y)) for x,y in zip(a,m) if y]
        low,high=max(t[0] for t in intervals),min(t[1] for t in intervals)
        if low>=high:continue
        a,m=(N*N.matrix_from_rows([9,1]).inverse()).columns()
        sols=[t for t in chord['families'] if list(a)==[K(s) for s in t['intercept']] and list(m)==[K(s) for s in t['slope']]]
        assert len(sols)==1
        sol=sols[0]
        got.append(sol)
        intervals=[sorted(((1-x)/y,(2-x)/y)) for x,y in zip(a,m) if y]
        lo,hi=max(t[0] for t in intervals),min(t[1] for t in intervals)
        assert (lo,hi)==(K(sol['low']),K(sol['high']))
        sums=set((a[i]+a[j],m[i]+m[j]) for i in range(10) for j in range(10))
        hits=sorted(set((x-z)/(w-y) for (x,y),(z,w) in it.combinations(sums,2) if w!=y and lo<(x-z)/(w-y)<hi))
        assert len(hits)==16 and hits==[K(t['sample']) for t in sol['runs'] if t['type']=='event']
        for t in [lo+(hi-lo)/2,*hits]:
            v=list(a+m*t)
            if ab==(6,5):v[:4]=v[3::-1]
            assert (v[4],v[5],v[6],v[8])==(v[0],v[0],v[3],v[1])
            assert len(set(v))==6 or (len(set(v))==5 and (v[0]==v[2] or v[7]==v[1]))
    assert counts=={0:896,1:236,2:20} and got==chord['families']
    print('1152 metrics, both intervals and collision types OK')

if __name__=='__main__':
    source()
    local()
    metrics()
