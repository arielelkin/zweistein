"""Generate or replay all remaining multiple-merge lifts for rank ten."""
from hashlib import sha256
import json
from multiprocessing import Pool
from pathlib import Path
import sys
from unit_projection import project
from unit_projection_metric import assess
from unit_projection_multiple import solve

TARGET = Path(__file__).resolve().parents[1]/'certificates'/'unit-projection-multiple.json'


def job(args):
    m,lo,hi = args
    _,data = project(m)
    stats = {}
    systems = {}
    for q in range(hi,lo-1,-1):
        stats[q],systems[q] = solve(m,q,data)
    return m,stats,systems


def digest(rows):
    return sha256(json.dumps(sorted(rows)).encode()).hexdigest()


def run():
    # The largest collision counts on the three signed labels -1,0,1
    # are separate jobs. The corresponding magnitude list is a singleton.
    work = [(1,9,9),(1,8,8),(8,2,3),(2,2,9),(7,2,4),
            (3,2,8),(1,2,7),(4,2,7),(5,2,6),(6,2,5)]
    stats = {}
    systems = {q:set() for q in range(2,10)}
    with Pool(4) as pool:
        for m,counts,rows in pool.imap_unordered(job,work):
            for q in counts:
                assert (m,q) not in stats
                stats[m,q] = counts[q]
                systems[q].update(rows[q])
        assert set(stats)=={(m,q) for m in range(1,9) for q in range(2,min(10,12-m))}
        summaries = {}
        terminal = []
        all_rows = set()
        for q,(shape,groups) in zip(systems,pool.map(assess,[sorted(s) for s in systems.values()]),strict=True):
            rows = systems[q]
            all_rows.update(rows)
            summaries[str(q)] = dict(systems=len(rows),sha256=digest(rows),shape=shape,
                                      by_m={str(m):stats[m,q] for m in range(1,9) if (m,q) in stats})
            terminal.extend(groups)
    data = dict(systems=len(all_rows),sha256=digest(all_rows),sizes=summaries,groups=sorted(terminal))
    print(len(all_rows),data['sha256'],sum(len(r[-1]) for r in terminal),flush=True)
    text = json.dumps(data,sort_keys=True,indent=2)+'\n'
    if '--write' in sys.argv:
        TARGET.write_text(text)
    assert json.loads(text)==json.loads(TARGET.read_text())


if __name__=='__main__':
    run()
