from multiprocessing import Pool
from collections import Counter
import json
from unit_census_run import target
from unit_census import generate
import sys

def job(i):
    s,r=generate(12,3,f'{i}/24')
    print(i,len(r),s,flush=True)
    return s,r

if __name__=='__main__':
    stats=Counter()
    rows=set()
    with Pool(3) as pool:
        for s,r in pool.imap_unordered(job,range(24)):
            stats.update(s)
            rows.update(r)
    print(12,3,len(rows),stats,flush=True)
    data=json.dumps([stats,sorted(rows)],sort_keys=True,separators=(',',':'))+'\n'
    path=target(12,3)
    if '--write' in sys.argv: path.write_text(data)
    assert data==path.read_text()
