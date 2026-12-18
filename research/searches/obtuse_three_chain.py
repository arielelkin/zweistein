"""Refine unresolved rows of the corner-balance pass by symmetric chains."""
from collections import Counter
import json
from multiprocessing import Pool
import sys

from obtuse_four import either,extend
from obtuse_three_tail import Budget,Tri
from obtuse_three import word_pair,residual
import obtuse_three_balance as first

TARGET=first.TARGET.with_name('obtuse-three-chain.jsonl')
NODES=75000


class Chain(first.Balance):
    def __init__(self,w):
        super().__init__(w)
        self.axes=[]
        for h,word in enumerate(w):
            n=len(word)
            if len(set(word))==1:
                self.covers.append(either(m for (a,b),m in self.wedges[5*h].items() if b[0]!=h))
                self.covers.append(either(m for (a,b),m in self.wedges[5*h+1].items() if a[0]!=h))
            for v in range(n):
                if all(word[(v+k)%n]==word[(v-1-k)%n] for k in range(n//2)):
                    self.axes.append([(5*h+(v-k)%n,5*h+(v+k)%n) for k in range(1,n//2+1)])
        self.alive &= ~either(m for (a,b,c),m in self.eq.items() if a<b<c<5)

    def settle(self,space,path,keep):
        for pairs in self.axes:
            mismatches=[u for i,j in pairs if (u:=residual(space,{i:1,j:-1}))]
            if len(mismatches)==1:
                self.counts['chain']+=1
                space=extend(space,mismatches[0])
                if space is None: return True
        return super().settle(space,path,keep)

    def iterate(self,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        return Tri.iterate(self,*args)

    def visit(self,*args):
        if self.counts['visit']>=NODES: raise Budget('nodes')
        self.angular+=1
        return Tri.visit(self,*args)


def job(item):
    i,name=item
    q=Chain(word_pair(*name))
    status='finished'
    try:
        q.run()
    except Budget as e:
        status=str(e)
    finally:
        Tri.crowns.cache_clear()
    return dict(index=i,words=name,status=status,counts=dict(q.counts),
                angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))


def read():
    return {r['index']:r for r in map(json.loads,TARGET.read_text().splitlines())}


if __name__=='__main__':
    write='--write' in sys.argv
    prior=read() if TARGET.exists() else {}
    domain=[(i,r['words']) for i,r in sorted(first.read().items())
            if r['status']!='finished' or r['pending']]
    assert len(domain)==82
    jobs=[t for t in domain if not write or t[0] not in prior]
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
    assert sorted(records)==[i for i,w in domain]
    print(Counter((r['status'],bool(r['pending'])) for r in records.values()))
