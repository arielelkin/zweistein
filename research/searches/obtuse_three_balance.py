"""Tail sweep with corner incidence balance and hard limits per palette."""
from collections import Counter
import json
from multiprocessing import Pool
import sys


from obtuse_three_tail import Budget,PROBE,Prefix,Tri
from obtuse_three import word_pair

TARGET=PROBE.with_name('obtuse-three-balance.jsonl')
NODES=20000


class Balance(Prefix):
    def __init__(self,w):
        super().__init__(w)
        tests=set(self.constraints)
        for i in range(12):
            for j in range(i):
                a=b=0
                for e,m in self.eq.items():
                    delta=e.count(i)-e.count(j)
                    if delta>0: a|=m
                    if delta<0: b|=m
                tests.add(tuple(sorted((a,b))))
        self.constraints=sorted(tests)
        # Reindex an equilateral species to put corner zero at a mixed star.
        for h,word in enumerate(w):
            if len(set(word))==1:
                self.covers.append(self.cross&self.covers[5*h])

    def iterate(self,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        return Tri.iterate(self,*args)

    def visit(self,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        self.angular+=1
        return Tri.visit(self,*args)


def job(item):
    i,name=item
    q=Balance(word_pair(*name.split('/')))
    status='finished'
    try:
        q.run()
    except Budget as e:
        status=str(e)
    finally:
        Tri.crowns.cache_clear()
    return dict(index=i,words=name.split('/'),status=status,counts=dict(q.counts),
                angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))


def read():
    return {r['index']:r for r in map(json.loads,TARGET.read_text().splitlines())}


if __name__=='__main__':
    write='--write' in sys.argv
    prior=read() if TARGET.exists() else {}
    jobs=[(i,r['words']) for i,r in enumerate(json.loads(PROBE.read_text()))
          if not write or i not in prior]
    with Pool(3) as pool:
        for r in pool.imap_unordered(job,jobs):
            if write:
                with TARGET.open('a') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            else:
                assert prior[r['index']]==r
            print(r['index'],r['status'],r['counts'].get('visit',0),len(r['pending']),
                  len(r['quotients']),flush=True)
    records=read()
    assert sorted(records)==list(range(274))
    print(Counter((r['status'],bool(r['pending'])) for r in records.values()))
