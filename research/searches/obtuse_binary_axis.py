"""Binary length words. Fixed side-label reflection in every pentagon."""
import json
from functools import lru_cache
from itertools import product
from multiprocessing import Pool
import sys

import obtuse_four as F
import obtuse_three as T
import obtuse_three_simplex as S
import obtuse_three_order as O
from unrestricted_obtuse import count, orbit, normalize

TARGET=F.TARGET.with_name("obtuse-binary-axis.jsonl")
S.NODES=24000


def domain():
    D=set()
    for labels in product(range(2),repeat=12):
        a,b=labels[:5],labels[5:]
        if len(set(labels))!=2 or set(a).isdisjoint(b):
            continue
        key=min(normalize(x+y) for x in orbit(a) for y in orbit(b))
        D.add((key[:5],key[5:]))
    words=sorted((count(w,0)*count(w,1),w) for w in D)
    assert len(words)==70 and words[6][0]<=105_000_000<words[7][0]
    return [(i,[''.join(map(str,x)) for x in w]) for i,(n,w) in enumerate(words)]


def bound(v):
    @lru_cache(maxsize=32768)
    def test(row):
        # Indices start at the reflection-fixed vertex v.
        a,b,c,d,e=row[v:5]+row[:v]
        p,q,r=2*a,b+e,c+d
        u,w=c+e,2*c
        lo,hi=min(p,q,r,u,w),max(p,q,r,u,w)
        y=sorted(row[5:12])
        left=2*(row[-1]-sum(y[-3:]))
        right=2*(row[-1]-sum(y[:3]))
        if lo<right and left<hi: return True
        return left==right==p==q==r and any(row[:12])
    return test


class Axis(S.Simplex):
    def __init__(self,w):
        super().__init__(w)
        blocked=F.either(m for e,m in self.eq.items()
                         if F.extend(F.ROOT,F.substitute(F.ROOT,e)) is None)
        self.alive &= ~blocked


def job(pair):
    i,name=pair
    w=F.word_pair(*name)
    if name[0]=='00000':
        F.check_box=O.bound
        kind=O.Order
    else:
        v=next(v for v in range(5) if all(w[0][(v+j)%5]==w[0][(v-1-j)%5] for j in (0,1)))
        F.check_box=bound(v)
        kind=Axis
    F.substitute=T.substitute=lru_cache(maxsize=32768)(F.substitute)
    q=kind(w)
    O.NODES=S.NODES
    status='finished'
    try:
        q.run()
    except S.Budget as e:
        status=str(e)
    finally:
        T.Tri.crowns.cache_clear()
        F.substitute=T.substitute=F.substitute.__wrapped__
    return dict(index=i,words=name,status=status,counts=dict(q.counts),
                angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))


def read(target):
    return {r['index']:r for r in map(json.loads,target.read_text().splitlines())}


def sweep(target,worker,items):
    write='--write' in sys.argv
    prior=read(target) if target.exists() else {}
    jobs=[t for t in items if not write or t[0] not in prior]
    with Pool(4) as pool:
        for r in pool.imap_unordered(worker,jobs):
            if write:
                with target.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index']]==r
            print(r['index'],r['status'],r['counts'].get('visit',0),r['angular'],
                  r['crowns'],len(r['pending']),len(r['quotients']),flush=True)
    records=read(target)
    assert sorted(records)==sorted(i for i,w in items)


if __name__=='__main__':
    O.verify_order()
    sweep(TARGET,job,domain()[7:])
