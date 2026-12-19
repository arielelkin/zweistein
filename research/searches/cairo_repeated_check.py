"""Verify repeated-arm map positivity on every remaining chamber."""
from cairo_repeated_maps import *
from cairo_ring_check import develop

def verify(data,L,q):
    V,U=matrixpair(data)
    for code,B in transforms(L):
        if V*B!=0 or not all(t>0 for t in U*B*q):continue
        # Every atom is a native length or arm difference.
        allowed=list(L)
        E=slots(L)
        for i,j in product(range(8),repeat=2):
            if len(q)<=2 or any(t in E[i] for t in E[j]):
                allowed.append(L[i]-L[j])
        assert all(t in allowed for t in U*B)
        ids={}
        for i,r in enumerate(data):
            r["lengths"]=[]
            for j,m in enumerate(r["mates"]):
                key=min((i,j),tuple(m))
                ids.setdefault(key,len(ids))
                r["lengths"].append(list(map(str,(U*B)[ids[key]])))
        return code,B

def checkall():
    maps=json.loads((root/"cairo-repeated-maps.json").read_text())
    out=[];table=[]
    for p,k,c,L,q in domains():
        assert all(t*q>0 for t in L)
        for i,(a,b,d,data) in enumerate(maps):
            result=verify(data,L,q)
            if result is None:continue
            code,B=result
            table.append([p,k,c,i,code])
            if (p,k,c)==(a,b,d):
                print("case",i,p,k,c,list(q))
                W=[list(B[4*j:4*j+4])+[B[8+j]] for j in (0,1)]
                draw=develop(f"repeat-{p}-{k}-{c}",data,W,q,[q])
                draw["id"]=f"cairo-repeat-{p}-{k}-{c}"
                out.append(draw)
            break
        else:
            data=data_for(L,q)
            with redirect_stdout(io.StringIO()):obj=run(data)
            assert not obj[0]
            table.append([p,k,c,"dead"])
    assert len(out)==len(maps)
    print(Counter(r[3] for r in table))
    (root/"cairo-repeated-drawings.json").write_text(json.dumps(out,indent=2)+"\n")
    (root/"cairo-repeated-coverage.json").write_text(json.dumps(table,indent=2)+"\n")
if __name__=="__main__":checkall()
