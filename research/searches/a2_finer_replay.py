"""Generate and independently validate the local four-tile poses, plus test domains."""
from a2_finer_geo import *
from a2_flex_acute import test
from pathlib import Path
import json
import sys
def fixture():
    grid(18)
    p=(12,7,15,8,12)
    q=(12,12,8,16,7,17)
    b=(0,1,2,3,0,3,0,2,1)
    v,x=old.affine(p,q,b)
    lengths=[e.dot_product(x) for e in v]
    assert old.simplify(tuple(lengths))==b and analyze(p,q,b,18)[0]==[]
    protos=[old.positive(old.polygon(w,l)) for w,l in ((p,lengths[:4]),(q,lengths[4:]))]
    patches=[]
    for i,j in ((0,0),(0,1),(1,1)):
        f=[protos[i],old.positive(old.pose(protos[j],0,(0,0),1,old.dirs[18]))]
        ends=[]
        for k,r in ((0,-1),(-1,0)):
            dest=f[0][k]
            assert dest==f[1][r]
            flanks={f[0][1 if k==0 else -2],f[1][1 if r==0 else -2]}
            choices=[]
            for t,poly in enumerate(protos):
                for anchor,hand,turn in it.product(range(len(poly)),(-1,1),range(36)):
                    g=old.pose(poly,anchor,dest,hand,old.dirs[turn])
                    if {g[anchor-1],g[(anchor+1)%len(g)]}!=flanks:continue
                    choices.append((t,anchor,hand,turn,old.positive(g[::hand])))
            ends.append(choices)
        assert list(map(len,ends))==[1,1]
        l,r=ends[0][0],ends[1][0]
        faces=f+[l[-1],r[-1]]
        assert all(old.separated(a,b) for a,b in it.combinations(faces,2))
        patches.append(dict(cores=[i,j],caps=[l[:-1],r[:-1]],faces=[[[str(x),str(y)] for x,y in g] for g in faces]))
    return dict(p=p,q=q,lengths=list(map(str,lengths)),patches=patches)

def record():
    data={'geometry':fixture()}
    for h in (13,14,15,16,18):
        c=Counter()
        for p,q in scan(h,c):
            r=test(p+q,9,True,h)
            c[r]+=1
            assert r!='survive'
        print(c,flush=True)
        data['angles'+str(h)]=c
    for h in (12,14,16,18):
        c=Counter()
        cases=[]
        for p,q,b,f in refine(h,c):
            if not f:
                n,r=endpoint(p,q,b,h)
                c['round '+str(n)]+=1
                cases.append([p,q,b,n,r])
        print(c,flush=True)
        data['metrics'+str(h)]=dict(counts=c,stars=cases)
    return data
if __name__=='__main__':
    dest=Path(__file__).resolve().parents[1]/'certificates'/'a2-finer.json'
    body=json.dumps(record(),sort_keys=True,indent=1)+'\n'
    if sys.argv[1:]==['--check']:assert body==dest.read_text()
    else:
        assert not sys.argv[1:]
        dest.write_text(body)
