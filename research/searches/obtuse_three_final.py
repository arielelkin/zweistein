"""The last three palettes, split by a compulsory corner for restart."""
import argparse
from base64 import b64decode
from collections import Counter
from functools import lru_cache
import json
from multiprocessing import Pool

import obtuse_three_simplex as S
import obtuse_three_order as O
import obtuse_three as T
import obtuse_four as F
from obtuse_three_tail import Budget,PROBE

TARGET=S.TARGET.with_name("obtuse-three-final.jsonl")
VISITS=6_000_000
RINGS=65_536


@lru_cache(maxsize=32768)
def bound272(row):
    # A = (s+u+v,t,r,t+u,s), s,t,r positive and u,v nonnegative.
    a,b,c,d,e=row[:5]
    p=(a+e,b+d,2*c,a+d,2*a)
    q=sorted(row[5:12])
    lo=2*(row[-1]-sum(q[-3:]))
    hi=2*(row[-1]-sum(q[:3]))
    return min(p)<hi and max(p)>lo or lo==hi==p[0]==p[1]==p[2] and any(row[:12])


def seed(q,codes):
    # Decode valid stored codes, using the same links checked separately.
    for code in codes:
        hands,mates=code.split('.')
        succ=[]
        corner=[]
        for f,sign in enumerate(hands):
            h=int(f*2>=len(hands))
            n=len(q.words[h])
            base=len(succ)
            for j in range(n):
                succ.append(base+(j+1)%n)
                corner.append(5*h+(j if sign=='+' else -j%n))
        step=[succ[j] for j in b64decode(mates)]
        stars=frozenset(tuple(sorted((corner[i],corner[j],corner[step[j]])))
                        for i,j in enumerate(step))
        assert stars<=q.eq.keys()
        q.known[stars]=code
        q.masks.append(F.either(q.eq[z] for z in stars))


def setup(i):
    S.NODES=O.NODES=VISITS
    S.CAP=RINGS
    F.check_box={270:S.bound,271:O.bound,272:bound272}[i]
    names=json.loads(PROBE.read_text())[i]['words'].split('/')
    w=F.word_pair(*names)
    q=(O.Order if i==271 else S.Simplex)(w)
    if i==270:
        assert names==['00102','0000000'] and len(q.covers)==17
        q.covers=q.covers[:13]+q.covers[16:]
        required=F.either(q.eq[a,b,5] for a,b in [(2,2),(2,3),(3,3)])
        q.covers.append(required)
    if i==272:
        assert names==['00001','0000002']
        seed(q,json.loads(TARGET.with_name('obtuse-three-additional.json').read_text())['272'])
    q.alive &= ~F.either(m for e,m in q.eq.items() if F.extend(F.ROOT,F.substitute(F.ROOT,e)) is None)
    a=q.reduce(q.alive)
    first={270:-1,271:5,272:0}[i]
    return q,a,list(T.bits(q.covers[first]&a)),names


def job(pair):
    i,j=pair
    F.substitute=T.substitute=lru_cache(maxsize=32768)(F.substitute)
    q,a,options,names=setup(i)
    b=options[j]
    a &= ~sum(options[:j])
    e=q.keys[b]
    start=F.extend(F.ROOT,F.substitute(F.ROOT,e))
    status='finished'
    try:
        q.iterate(start,a,b,tuple(u for u in tuple(q.covers)+q.ends[b] if not b&u),
                  q.eq[e],(e,))
    except Budget as err:
        status=str(err)
    finally:
        T.Tri.crowns.cache_clear()
        F.substitute=T.substitute=F.substitute.__wrapped__
    return dict(index=i,part=j,first=b.bit_length()-1,triple=e,words=names,status=status,
                counts=dict(q.counts),angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))


def read():
    return {(r['index'],r['part']):r for r in map(json.loads,TARGET.read_text().splitlines())}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--workers',type=int,default=5)
    args=parser.parse_args()
    O.verify_order()
    prior=read() if TARGET.exists() else {}
    domain=[(i,j) for i in [270,271,272] for j in range(len(setup(i)[2]))]
    jobs=[t for t in domain if not args.write or t not in prior]
    print('domain',Counter(i for i,j in domain),'jobs',len(jobs),flush=True)
    with Pool(args.workers) as pool:
        for r in pool.imap_unordered(job,jobs):
            if args.write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index'],r['part']]==json.loads(json.dumps(r))
            print(r['index'],r['part'],r['status'],r['counts'].get('visit',0),
                  len(r['pending']),len(r['quotients']),flush=True)
    records=read()
    assert sorted(records)==sorted(domain)
    for i in [270,271,272]:
        group=[r for (idx,j),r in records.items() if idx==i]
        print(i,Counter(r['status'] for r in group),
              sum(r['counts'].get('visit',0) for r in group),sum(len(r['pending']) for r in group))
