"""Palette-wise checkpoint and deterministic replay for obtuse_three."""
import json
from pathlib import Path
from collections import Counter
import multiprocessing as mp
import sys
from obtuse_three import cases,job

TARGET=Path(__file__).resolve().parents[1]/'certificates'/'obtuse-three.jsonl'


def key(data):
    return tuple(data['words'])


def label(words):
    return tuple(''.join(map(str,w)) for w in words)


if __name__=='__main__':
    write='--write' in sys.argv
    existing={key(d):d for d in map(json.loads,TARGET.read_text().splitlines())} if TARGET.exists() else {}
    domain=[w for n,w in sorted(cases()) if n<=5_000_000 or sorted(Counter(sum(w,())).values())==[2,4,6]]
    assert len(domain)==965
    todo=[w for w in domain if not write or label(w) not in existing]
    if not write:
        assert set(existing)==set(map(label,domain))
    print('Jobs',len(todo), flush=True)
    stats=Counter()
    with mp.Pool(3) as pool:
        for i,data in enumerate(pool.imap_unordered(job,todo)):
            if write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(data,separators=(',',':'))+'\n')
            else:
                assert existing[key(data)]==data and not data['pending']
            stats.update(data['counts'])
            if i%50==0 or data['pending'] or i+1==len(todo):
                print(i+1,data['words'],stats,data['pending'][:1],flush=True)
