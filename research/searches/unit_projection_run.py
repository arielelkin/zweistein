"""Generate or replay the projection search through the interval test."""
import json
from hashlib import sha256
from multiprocessing import Pool
from pathlib import Path
import sys
from unit_projection_lift import systems
from unit_projection_metric import assess

TARGET=Path(__file__).resolve().parents[1]/'certificates'/'unit-projection.json'


def run():
    found=set()
    by_m={}
    with Pool(3) as pool:
        for m,(stats,rows) in zip(range(8,0,-1),pool.imap(systems,range(8,0,-1)),strict=True):
            found.update(rows)
            by_m[str(m)]=stats
        source=sorted(found)
        print('systems',len(source),flush=True)
        results=pool.map(assess,[source[j::3] for j in range(3)])
    digest=sha256(json.dumps(source).encode()).hexdigest()
    stats={}
    groups=[]
    for counts,part in results:
        for k,t in counts.items():
            stats[k]=stats.get(k,0)+t
        groups.extend(part)
    print(stats,flush=True)
    data={'sizes':by_m,'count':len(source),'sha256':digest,'shape':stats,'groups':sorted(groups)}
    text=json.dumps(data,sort_keys=True,indent=2)+'\n'
    if '--write' in sys.argv:
        TARGET.write_text(text)
    assert json.loads(text)==json.loads(TARGET.read_text())


if __name__=='__main__':
    run()
