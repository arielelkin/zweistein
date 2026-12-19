from cairo_dense_test import *
import sys
from sage.all import Polyhedron

def rep_patterns():
    seen=set()
    for r in R:
        if r["internal_types"]==["D","D"] or r["status"]!="generic-beta-obstruction":continue
        L=r["arm_forms"]
        def canon(w):return tuple(w.index(i) for i in w)
        pat=min(canon((L[:4][::x]+L[4:][::y])[::z]) for x,y,z in product((1,-1),repeat=3))
        if pat in seen or pat[:4]==pat[4:]:continue
        seen.add(pat)
        yield r

def flats(r):
    L=[vector(K,t) for t in r["arm_forms"]+r["e_forms"]]
    n=len(L[0])
    assert tuple(L[0])==(1,)+(0,)*(n-1)
    count=len(set(map(tuple,L[:8])))
    if n<=3:
        for B in arrangements(r):
            assert not B[0] or B[0][0]==1
            if len(set(map(tuple,B[:8])))==count and positive(B) and stars(B):yield B
        return
    seen=set()
    def descend(B):
        if len(set(map(tuple,B[:8])))!=count:return
        key=tuple(matrix(K,B).transpose().echelon_form().list())
        if key in seen:return
        seen.add(key)
        dim=len(B[0])
        assert not B[0] or B[0][0]==1
        if dim<=2 and not positive(B):return
        if dim>=3 and Polyhedron(ieqs=[[-K(1)]+list(z) for z in B],base_ring=K,backend="field").is_empty():return
        if stars(B):
            yield B
        if dim==1:return
        events=set(tuple(t) for v in slots(B) for t in v)
        hp=set()
        for x,y in combinations(sorted(events),2):
            f=vector(K,x)-vector(K,y)
            hp.add(tuple(f/next(z for z in f if z)))
        for f in sorted(hp):
            T=matrix(K,[f]).right_kernel().basis_matrix().transpose()
            yield from descend([x*T for x in B])
    yield from descend(L)

def mono(L):
    for i,j in [(0,8),(4,9)]:
        a,b,c,d=L[i:i+4]
        if (a in (b,d) and 2*a==L[j]) or (c==d and 2*d==L[j]):return True
    return False

def batch(index):
    counts=Counter()
    path=root/f"cairo-repeated-{index}.jsonl"
    with path.open("w") as file:
        for r in rep_patterns():
            p=r["pattern_id"]
            if (r["dimension"]>=4 and index==0) or (r["dimension"]<4 and index!=0) or (index>0 and p%2!=index-1):continue
            for k,L in enumerate(flats(r)):
                if mono(L):counts["mono"]+=1;continue
                if match(L):counts["match"]+=1;continue
                for cid,q in enumerate(chambers(L) if len(L[0])<=2 else [None]):
                    status="higher"
                    if q is not None:
                        data=data_for(L,q)
                        n=len(data["variant_inventory"])
                        status="large"
                        if n<=120:
                            with redirect_stdout(io.StringIO()):obj=run(data)
                            status="live" if obj[0] else "dead"
                    counts[status]+=1
                    if status!="dead":
                        file.write(json.dumps([p,k,cid,status,[list(map(str,t)) for t in L],list(map(str,q)) if q is not None else None])+"\n")
                        file.flush()
            print(p,counts,flush=True)
if __name__=="__main__":batch(int(sys.argv[1]))
