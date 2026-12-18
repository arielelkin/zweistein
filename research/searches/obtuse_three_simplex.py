"""Refine the unfinished three-length palettes using polygon angle sums."""
from collections import Counter
import json
from multiprocessing import Pool
from functools import lru_cache
import sys

import obtuse_four as F
import obtuse_three as T
import obtuse_three_chain as C
from obtuse_three_tail import Budget

TARGET=C.TARGET.with_name("obtuse-three-simplex.jsonl")
NODES=350000
CAP=8192

@lru_cache(maxsize=32768)
def bound(row):
    # Every corner is in (0,1). A has unit sum. B has sum three.
    a=row[:5]
    b=sorted(row[5:12])
    lo=min(a)+sum(b[:3])
    hi=max(a)+sum(b[-3:])
    return lo<row[-1]<hi or lo==hi==row[-1] and any(row[:12])


class Simplex(C.Chain):
    def __init__(self,w):
        super().__init__(w)
        self.equi=len(set(w[0]))==1
        self.covers.append(F.either(m for e,m in self.eq.items() if e[1]<5))

    def iterate(self,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        return T.Tri.iterate(self,*args)

    def visit(self,space,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        self.angular+=1
        return T.Tri.visit(self,space,*args)

    def crowns(self,allowed):
        self.calls+=1
        total=0
        for indices in F.ANGLES:
            dp=Counter()
            for i in indices:
                nxt=Counter()
                for (a,b),m in self.wedges[i].items():
                    if m&allowed:
                        if i==indices[0]:
                            nxt[a,b]+=1
                        else:
                            for (start,t),v in dp.items():
                                if a==t:
                                    nxt[start,b]+=v
                dp=nxt
            total+=sum(v for (a,b),v in dp.items() if a==b)
        self.largest=max(self.largest,total)
        if total>CAP: raise Budget('crowns')
        return T.Tri.crowns(self,allowed)


def job(item):
    i,name=item
    F.check_box=bound
    F.substitute=T.substitute=lru_cache(maxsize=32768)(F.substitute)
    q=Simplex(F.word_pair(*name))
    status='finished'
    try:
        q.run()
    except Budget as e:
        status=str(e)
    finally:
        T.Tri.crowns.cache_clear()
        F.substitute=T.substitute=F.substitute.__wrapped__
    return dict(index=i,words=name,status=status,counts=dict(q.counts),
                angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))


def read():
    return {r['index']:r for r in map(json.loads,TARGET.read_text().splitlines())}


if __name__=='__main__':
    write='--write' in sys.argv
    prior=read() if TARGET.exists() else {}
    domain=[(i,r['words']) for i,r in sorted(C.read().items())
            if r['status']!='finished' and r['words'][0]!='00000']
    jobs=[t for t in domain if not write or t[0] not in prior]
    with Pool(5) as pool:
        for r in pool.imap_unordered(job,jobs):
            if write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index']]==r
            print(r['index'],r['status'],r['counts'].get('visit',0),len(r['pending']),
                  len(r['quotients']),flush=True)
    records=read()
    assert sorted(records)==[i for i,w in domain]
    print(Counter((r['status'],bool(r['pending'])) for r in records.values()))
