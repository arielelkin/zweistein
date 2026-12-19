"""Find repeated-arm periodic maps with length formulas recovered from incidence."""
from cairo_repeated import *
from cairo_repeated_scout import tryglue
from sage.all import QQ
def domains():
    for index in range(3):
        for line in (root/f"cairo-repeated-{index}.jsonl").read_text().splitlines():
            p,k,c,s,L,q=json.loads(line)
            L=[vector(K,t) for t in L]
            if q is not None:
                yield p,k,c,L,vector(K,q);continue
            E=slots(L)
            ds={tuple(L[i]-L[j]) for i in range(8) for j in range(i) if L[i]!=L[j] and any(t in E[i] for t in E[j])}
            assert len(ds)==1
            d=vector(K,ds.pop())
            for cid,e in enumerate([d,-d]):
                T=Polyhedron(ieqs=[[-K(1)]+list(t) for t in L+[e]],base_ring=K,backend="field")
                if not T.is_empty():yield p,k,cid,L,T.representative_point()

def record(obj,data,B):
    F,A,N,P,M,labels=obj
    parity={}
    pos=0
    for v in data["variant_inventory"]:
        for h in (0,1):
            for _ in v["atoms"]:
                parity[pos]=h;pos+=1
    keys=[];state={}
    for s in sorted(set(y for x,y in B)):
        for f in F:
            if (f[0],s) not in B:continue
            while A[f[0]]==180:f=f[1:]+f[:1]
            for j,x in enumerate(f):state[x,s]=(len(keys),j)
            keys.append((f,s))
    reach=[0]
    for i in reach:
        f,s=keys[i]
        for x in f:
            j=state[B[x,s]][0]
            if j not in reach:reach.append(j)
    keys=[keys[i] for i in sorted(reach)]
    state={z:(sorted(reach).index(i),j) for z,(i,j) in state.items() if i in reach}
    return [dict(kind=data["variant_inventory"][labels[f[0]]]["species"],reflected=parity[f[0]],angles=[A[x] for x in f],mates=[state[B[x,s]] for x in f]) for f,s in keys]

def matrixpair(data):
    atoms=[];Y=[];ids={}
    for i,r in enumerate(data):
        slot=-1
        for j,a in enumerate(r["angles"]):
            if a!=180:
                slot+=1
                native=([3,2,1,0,4] if r["reflected"] else [0,1,2,3,4])[slot]
                Y.append(4*r["kind"]+native if native<4 else 8+r["kind"])
                atoms.append([])
            key=min((i,j),tuple(r["mates"][j]))
            ids.setdefault(key,len(ids));atoms[-1].append(ids[key])
    X=matrix(QQ,[[z.count(j) for j in range(len(ids))] for z in atoms])
    Y=matrix(QQ,[[int(i==j) for j in range(10)] for i in Y])
    assert X.rank()==X.ncols()
    U=(X.transpose()*X).inverse()*X.transpose()*Y
    return X*U-Y,U

def transforms(L):
    for x,y,z in product((0,1),repeat=3):
        ii=L[:4][::1-2*x];jj=L[4:8][::1-2*y]
        yield (x,y,z),matrix(K,jj+ii+L[8:][::-1] if z else ii+jj+L[8:])
def hit(L,q,maps):
    for i,(V,U) in enumerate(maps):
        for code,B in transforms(L):
            if V*B==0 and all(t>0 for t in U*B*q):return (i,code)
def make():
    maps=[];output=[];counts=Counter()
    for p,k,c,L,q in sorted(domains(),key=lambda z:-len(z[3][0])):
        where=hit(L,q,maps)
        if where:
            counts["hit"]+=1;continue
        data=data_for(L,q)
        n=len(data["variant_inventory"])
        with redirect_stdout(io.StringIO()):obj=run(data)
        if not obj[0]:counts["dead"]+=1;continue
        for copies in (1,2,3):
            B=tryglue(obj,copies)
            if B:break
        if not B:
            print("miss",p,k,c,n,len(obj[0]),flush=True)
            counts["miss"]+=1;continue
        rec=record(obj,data,B)
        V,U=matrixpair(rec)
        assert hit(L,q,[(V,U)])
        print("new",len(maps),p,k,c,len(L[0]),len(rec),flush=True)
        counts["new"]+=1
        maps.append((V,U));output.append([p,k,c,rec])
        (root/"cairo-repeated-maps.json").write_text(json.dumps(output,indent=2)+"\n")
    print(counts)
if __name__=="__main__":make()
