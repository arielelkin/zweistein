"""Measure and resume the 274 deferred three-length palettes.

Without --resume, replay a deterministic 1,500-node diagnostic prefix. It
measures pre-pruning crown counts by cyclic DP and stops before generating
any ring collection with more than 4,096 members. Do not infer exclusion
from a stopped prefix. Full continuation writes a separate JSONL file.
"""
import argparse
from collections import Counter
import json
from multiprocessing import Pool
from pathlib import Path
from obtuse_three import Tri,cases,job
from obtuse_three_run import TARGET,label
from unrestricted_obtuse import ANGLES,count

PROBE=TARGET.with_name('obtuse-three-tail.json')
RESUME=TARGET.with_name('obtuse-three-continuation.jsonl')


class Budget(Exception):
    pass


class Prefix(Tri):
    def __init__(self,w):
        super().__init__(w)
        self.calls=0
        self.largest=0
        self.angular=0

    def iterate(self,*args):
        if self.counts['visit']>=1500: raise Budget('nodes')
        return super().iterate(*args)

    def visit(self,*args):
        if self.counts['visit']>=1500: raise Budget('nodes')
        self.angular+=1
        return super().visit(*args)

    def crowns(self,allowed):
        self.calls+=1
        total=0
        for indices in ANGLES:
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
        if total>4096: raise Budget('crowns')
        return super().crowns(allowed)


def probe(w):
    q=Prefix(w)
    active=q.reduce(q.alive)
    status='finished'
    try:
        q.run()
    except Budget as e:
        status=str(e)
    return dict(words='/'.join(label(w)),raw=[count(w,h) for h in (0,1)],
                signed=active.bit_count(),angles=sum(bool(active&m) for m in q.eq.values()),
                status=status,nodes=q.counts['visit'],angular=q.angular,crowns=q.calls,
                largest=q.largest,pending=len(q.pending),quotients=len(q.known))


def tail():
    return [w for n,w in sorted(cases())
            if n>5_000_000 and sorted(Counter(sum(w,())).values())!=[2,4,6]]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='write diagnostic prefix records')
    parser.add_argument('--resume',action='store_true',help='perform uncapped continuation')
    parser.add_argument('--begin',type=int,default=0,help='first index in raw-pair sorted order')
    parser.add_argument('--end',type=int,default=274,help='exclusive upper index')
    parser.add_argument('--output',type=Path,default=RESUME)
    args=parser.parse_args()
    if args.resume:
        assert not args.write and 0<=args.begin<args.end<=274
        assert args.output.resolve() not in (PROBE,TARGET)
        done=set()
        if args.output.exists():
            done={tuple(json.loads(line)['words']) for line in args.output.read_text().splitlines()}
        for i,row in enumerate(json.loads(PROBE.read_text())):
            if args.begin<=i<args.end:
                names=tuple(row['words'].split('/'))
                if names in done: continue
                print('starting',i,names,flush=True)
                result=job(tuple(tuple(map(int,w)) for w in names))
                with args.output.open('a') as f:
                    f.write(json.dumps(result,separators=(',',':'))+'\n')
                print('checkpoint',i,result['counts'],flush=True)
    else:
        entries=tail()
        assert len(entries)==274
        with Pool(2) as p:
            rows=list(p.imap(probe,entries))
        if args.write:
            PROBE.write_text('[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in rows)+'\n]\n')
        assert rows==json.loads(PROBE.read_text())
        print(Counter(r['status'] for r in rows))
        print({k:sum(r[k] for r in rows) for k in ('nodes','angular','crowns','pending','quotients')})
        print('maxima',{k:max(r[k] for r in rows) for k in ('signed','angles','largest')})
        print('no crown tests',sum(not r['crowns'] for r in rows))
