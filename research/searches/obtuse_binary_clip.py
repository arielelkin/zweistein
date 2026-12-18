"""Unverified pilot for two-length, strictly obtuse (5,7) pairs.

Cut positive-star systems on products of simplices. See the 18 December
pause note in discovery-log.md for row 7, outstanding checks and limits.
Use --write for first run or resume. The default compares with saved rows.
A budget stop, pending path or formal gluing cannot classify a pair.
"""
from collections import Counter
from functools import lru_cache
import sys
import json
import obtuse_binary_axis as A
import obtuse_four as F
import obtuse_three as T
import obtuse_three_simplex as S
from unit_census_places import cut

TARGET=A.TARGET.with_name("obtuse-binary-clip.jsonl")
LIMIT=10000

def simplex(w,h):
    if len(set(w[0]))==1:
        points=[(12,12,12,12,12),(0,20,10,10,20),(0,20,20,0,20),
                (0,30,0,0,30),(0,15,15,0,30)]
        indices=[[0,1,2,3,4],[0,1,3],[0,2,4]][h]
    else:
        v=next(v for v in range(5) if all(w[0][(v+j)%5]==w[0][(v-1-j)%5] for j in (0,1)))
        points=[(60,0,0,0,0),(0,30,0,0,30),(0,0,30,30,0),(0,0,30,0,30),(0,0,60,0,0)]
        points=[p[-v:]+p[:-v] for p in points]
        indices=list(range(5 if not h else 3))
    return [(points[i]+tuple(180*int(j==k) for k in range(5,12))+(60,),
             4095^(1<<i)^(1<<j)) for i in indices for j in range(5,12)]

class Clip(S.Simplex):
    def __init__(self,w):
        super().__init__(w)
        if self.equi:
            self.covers=self.covers[:13]+self.covers[16:]
            assert len(self.covers)==14
        mix=[i for word,j in zip(w,(0,5)) for i in range(j,j+len(word)) if word[i-j]!=word[i-j-1]]
        if len(mix)==8:
            self.alive &=~F.either(m for e,m in self.eq.items() if not set(mix).intersection(e))
        self.needed_masks={b:tuple(x for x in self.ends[b]) for b in self.keys}

    @lru_cache(32768)
    def signs(self,v):
        pos=neg=0
        for (i,j,k),m in self.eq.items():
            d=v[i]+v[j]+v[k]-v[-1]
            if d>0:pos|=m
            if d<0:neg|=m
        return pos,neg

    @lru_cache(32768)
    def possible(self,V):
        p=n=0
        for v,_ in V:
            a,b=self.signs(v)
            p|=a;n|=b
        return self.alive&~(p^n),self.alive&~(p|n)

    @lru_cache(32768)
    def child(self,V,d,e):
        i,j,k=e
        vals=[v[i]+v[j]+v[k]-v[-1] for v,_ in V]
        return tuple(sorted(cut(V,d,vals)))

    def step(self,V,d,avail,sel,needed,path):
        if self.counts['visit']>=LIMIT:raise S.Budget('nodes')
        self.counts['visit']+=1
        allowed,implied=self.possible(V)
        if any(m&implied==m for m in self.masks):
            self.counts['already']+=1
            return
        avail &= allowed
        if sel&~avail:return
        cand=None
        n=10000
        for mask in needed:
            cur=mask&avail
            if not cur:return
            if cur.bit_count()<n:
                n=cur.bit_count()
                cand=cur
        if cand is None or sel.bit_count()>=12:
            self.counts['covered']+=1
            space=F.ROOT
            for e in path:
                space=F.extend(space,F.substitute(space,e))
                assert space
            self.visit(space,avail,path)
            return
        if n>2:
            avail=self.reduce(avail)
            if sel&~avail or not avail: return
            cand=min((m&avail for m in needed),key=int.bit_count)
        for b in T.bits(cand):
            e=self.keys[b]
            more=tuple(i for i in needed+self.ends[b] if not i&(sel|b))
            if b&implied:self.step(V,d,avail,sel|b,more,path)
            else:
                W=self.child(V,d,e)
                assert W
                self.step(W,d-1,avail,sel|b,more,path+(e,))
            avail ^= b

    def run(self):
        for h in range(3 if self.equi else 2):
            V=tuple(simplex(self.words,h))
            self.step(V,10 if not h else 8,self.alive,0,tuple(self.covers),())

    def visit(self,*args):
        if self.counts['visit']>=LIMIT:raise S.Budget('nodes')
        self.angular+=1
        return T.Tri.visit(self,*args)

def job(pair):
    i,name=pair
    w=F.word_pair(*name)
    F.check_box=S.bound
    q=Clip(w)
    status='finished'
    try:q.run()
    except S.Budget as e:status=str(e)
    finally:
        q.signs.cache_clear()
        q.possible.cache_clear()
        q.child.cache_clear()
        T.Tri.crowns.cache_clear()
    return dict(index=i,words=name,status=status,counts=dict(q.counts),
                angular=q.angular,crowns=q.calls,largest=q.largest,
                pending=q.pending,quotients=list(q.known.values()))

if __name__=='__main__':
    domain=[x for x in A.domain()[7:] if x[0] not in (33,36,40,41,51)]
    A.sweep(TARGET,job,domain)
