"""One last batch at larger budgets for still running palette limits."""
import json
from multiprocessing import Pool
import sys
import obtuse_three_simplex as S
import obtuse_three_order as O

TARGET=S.TARGET.with_name("obtuse-three-extended.jsonl")
BUDGET={191:(350000,65536),263:(350000,65536),272:(1000000,8192),
        261:(1000000,8192),264:(1000000,8192),271:(1000000,8192),273:(1000000,8192)}


def read():
    return {r['index']:r for r in map(json.loads,TARGET.read_text().splitlines())}


def job(item):
    i,name=item
    S.NODES,S.CAP=BUDGET[i]
    O.NODES=S.NODES
    return (O if name[0]=='00000' else S).job(item)


if __name__=='__main__':
    O.verify_order()
    write='--write' in sys.argv
    prior=read() if TARGET.exists() else {}
    parent=S.read()|O.read()
    domain=[(i,parent[i]['words']) for i in BUDGET]
    jobs=[t for t in domain if not write or t[0] not in prior]
    with Pool(7) as pool:
        for r in pool.imap_unordered(job,jobs):
            if write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index']]==r
            print(r['index'],r['status'],r['counts'].get('visit',0),len(r['pending']),
                  len(r['quotients']),flush=True)
    records=read()
    assert sorted(records)==sorted(BUDGET)
