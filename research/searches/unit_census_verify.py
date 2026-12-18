"""Verify retained incidence systems and extra terminal lattice records."""
from unit_census_terminal import check,decode,ROOT,records
from unit_census_shape import terminal
from unit_census_places import systems
from collections import Counter
import json,sys
from itertools import combinations_with_replacement
from sage.all import QQ,matrix,vector

def verify_basis(k,d,n,e,labels=None):
    assert all(len(t)==3 and tuple(sorted(t))==t for t in e)
    assert len(n)==k and sum(n)==12 and min(n)>0
    M=matrix(QQ,[[t.count(i) for i in range(k)] for t in e])
    K=M.right_kernel_matrix().transpose()
    assert K.ncols()==d and vector(QQ,n)*K==0
    w=list(K.rows())
    assert len(set(map(tuple,w)))==(labels or k)
    assert tuple((a,b,c) for a,b,c in combinations_with_replacement(range(k),3)
                 if not w[a]+w[b]+w[c])==e

def run():
    from unit_census_run import target
    from unit_census_contact import target as contact
    import zlib
    table=Counter()
    for k in range(5,13):
        for d in (3,4):
            rows=list(systems(k,d))
            graphs=json.loads(target(k,d).read_text())[0].get('graphs',0)
            for n,e in rows: verify_basis(k,d,n,e)
            ts=terminal(k,d)
            for word in ts:
                verify_basis(12,d,(1,)*12,decode(word),k)
            stats,lists=json.loads(zlib.decompress(contact(k,d).read_bytes()))
            signed=sum(map(len,lists))//12
            assert signed==stats.get('signed',0)
            counts=dict(graphs=graphs,systems=len(rows),ordered=stats.get('ordered',0),signed=signed,terminals=len(ts))
            table.update(counts)
            print(k,d,*counts.values(),flush=True)
    print(table)
    print('imported',Counter(len(w.split('.')[0]) for w in records() if check(w)))
    data=json.loads((ROOT/'unit-census-shape.json').read_text())
    rem=[t for s,r in data.values() for t in r]
    path=ROOT/'unit-census-extra.json'
    if '--generate' in sys.argv:
        from obtuse_four import Sweep,encode,either
        engine=Sweep(((0,)*5,(0,)*7))
        codes={}
        for t in rem:
            legal=decode(t)
            keep=engine.crowns(engine.reduce(either(engine.eq[v] for v in legal)))
            codes[t]=encode(*engine.solve(legal,keep))
        path.write_text(json.dumps(codes,sort_keys=True,indent=2)+'\n')
    codes=json.loads(path.read_text())
    assert set(codes)==set(rem)
    for t,w in codes.items(): assert check(w)<=set(decode(t))
    print('extra',Counter(len(w.split('.')[0]) for w in codes.values()))

if __name__=='__main__':
    run()
