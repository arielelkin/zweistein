"""Re-run three high-crown limits and one visit limit of the simplex pass."""
import json
from multiprocessing import Pool
import sys
import obtuse_three_simplex as S

TARGET=S.TARGET.with_name("obtuse-three-rings.jsonl")
S.CAP=24576
S.NODES=750000


def read():
    return {r['index']:r for r in map(json.loads,TARGET.read_text().splitlines())}


if __name__=='__main__':
    write='--write' in sys.argv
    prior=read() if TARGET.exists() else {}
    domain=[(i,r['words']) for i,r in sorted(S.read().items())
            if i in (191,212,263,270)]
    jobs=[t for t in domain if not write or t[0] not in prior]
    with Pool(4) as pool:
        for r in pool.imap_unordered(S.job,jobs):
            if write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index']]==r
            print(r['index'],r['status'],r['counts'].get('visit',0),len(r['pending']),
                  len(r['quotients']),flush=True)
    records=read()
    assert sorted(records)==[191,212,263,270]
