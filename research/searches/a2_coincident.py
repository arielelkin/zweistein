"""Exact angle search with simultaneous opposing cuts in open A2 arcs."""

import itertools as it
import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

from a2_junction import board, closed, shapes, sums


def dual(h, arc):
    """Match sends to receivers and match coincident sectors to complements."""
    return tuple((-kind, angle if kind else 2*h-angle)
                 for kind, angle in reversed(arc))


@lru_cache(None)
def routes(d,n,m):
    # A dot is a junction, a star is a junction hit by a chord.
    out=[]
    for a,b in it.combinations(range(2*d),2):
        hit={k//2 for k in (a,b) if k%2==0}
        send={k//2 for k in (a,b) if k%2}
        r=n+m-4-d+len(hit)
        if r>d or r<0:continue
        for recv in it.combinations(range(d),r):
            options=[('+-','-+') if i in recv and i in send else
                     ('+','c') if i in send else ('-',) if i in recv else ('',)
                     for i in range(d)]
            for arcs in it.product(*options):
                w=''.join(('*' if i in hit else '.')+u for i,u in enumerate(arcs))
                starts=[k for k,t in enumerate(w) if t in '*+c']
                for x,y in it.permutations(starts):
                    if (y-x)%len(w)!=n-1:continue
                    assert (x-y)%len(w)==m-1
                    order=tuple((j-x)%len(w) for j in range(len(w)))
                    out.append((w,order))
    return out

@lru_cache(None)
def indexed_routes(d,n,m):
    indexed = []
    for word, order in routes(d,n,m):
        junctions = []
        arcs = []
        for mark, index in zip(word,order):
            if mark in '.*':
                junctions.append(index)
                arcs.append([])
            else:
                arcs[-1].append((mark,index))
        indexed.append((junctions,arcs))
    return indexed


def local(h,p,q,cells,stats):
    S=set(p[1:-1]+q[1:-1])
    sums2=sums(S,2)
    sums3=sums(S,3)
    ends={p[0],p[-1],q[0],q[-1]}
    double={x+y for x in sums(ends,2) for y in S}
    coincident={2*h-x for x in sums(ends,2)}
    allgaps=S|sums2|sums3|double|coincident
    motifs=[]
    for a,b in it.combinations_with_replacement((p,q),2):
        for v in (b,b[::-1]):
            g=2*h-a[0]-v[0]
            t=2*h-a[-1]-v[-1]
            if g in allgaps and t in allgaps:
                motifs.append((a,v,g,t))
    if not motifs or not any(g in S or t in S for a,v,g,t in motifs):return
    if not all(any(x in (a,b,b[::-1]) for a,b,g,t in motifs) for x in (p,q)):return
    stats['motifs']+=1
    # Possible sector sums contributed by one face at each junction.
    J={3:set(),4:set()}
    for a,b,g,t in motifs:
        for x in (g,t):
            if x in sums2 or x in double:J[3].add(2*h-x)
            if x in sums3:J[4].add(2*h-x)
    gaps={x for a,b,g,t in motifs for x in (g,t) if x in S}
    total=S|J[3]|J[4]
    rem={3:sums(total,2),4:sums(total,3)}
    fit={d:{x for x in total if 2*h-x in rem[d]} for d in (3,4)}
    if not S<=fit[3]|fit[4]|gaps:return
    stats['sector']+=1
    tokens = {
        'c': {2*h-x: (0,2*h-x) for x in coincident},
        '+': {2*h-x: (1,x) for x in S},
        '-': {x: (-1,x) for x in gaps},
    }
    types = sorted({v for v, ns in cells.values()}, key=lambda v: (len(v), -v.count(4), v))
    tables = {}
    sequences = []
    for a,b,g,t in motifs:
        for aa,bb,x,y in ((a,b,g,t),(a[::-1],b[::-1],t,g)):
            seq = (2*h-x,) + aa[1:-1] + (2*h-y,) + bb[-2:0:-1]
            sequences.append((len(a),len(b),seq))

    for v in types:
        table = set()
        for n,m,seq in sequences:
            for junctions, arcs in indexed_routes(len(v),n,m):
                sectors = tuple(seq[j] for j in junctions)
                if any(angle not in fit[valence] for angle,valence in zip(sectors,v)):
                    continue
                try:
                    words = tuple(tuple(tokens[kind][seq[j]] for kind,j in arc) for arc in arcs)
                except KeyError:
                    continue
                table.add(tuple(zip(sectors,words)))
        if not table:
            return
        tables[v] = table
    stats['face']+=1
    live={i:tables[v] for i,(v,ns) in cells.items()}
    last={3:total,4:sums(total,2)}
    while True:
        changed=False
        for i,(v,ns) in cells.items():
            for k,j in enumerate(ns):
                if j not in live:continue
                l=cells[j][1].index(i)
                other={(w[(l+1)%len(w)][0],dual(h,w[l][1]),w[l][0]) for w in live[j]}
                ok={(x,u,y) for x,u,y in other}
                def valid(w):
                    x,u=w[k]
                    y=w[(k+1)%len(w)][0]
                    return any(u==t and 2*h-x-a in last[v[k]] and 2*h-y-b in last[v[(k+1)%len(w)]] for a,t,b in ok)
                new={w for w in live[i] if valid(w)}
                if not new:return
                if len(new)!=len(live[i]):
                    live[i]=new
                    changed=True
        if not changed:break
    stats['arc']+=1
    return live

def prune(h,depth,live,witness):
    live=live.copy()
    count=0
    cells=board(depth)
    while True:
        before=count
        for items in closed(depth):
            domains=[{w[k][0] for w in live[i]} for i,k in items]
            fits=[row for row in it.product(*domains) if sum(row)==2*h]
            if not fits:return [count]
            for (i,k),valid in zip(items,zip(*fits)):
                new={w for w in live[i] if w[k][0] in valid}
                count+=len(live[i])-len(new)
                live[i]=new
        for i,(v,ns) in cells.items():
            for k,j in enumerate(ns):
                if j not in live:continue
                l=cells[j][1].index(i)
                other={dual(h,w[l][1]) for w in live[j]}
                new={w for w in live[i] if w[k][1] in other}
                if not new:return [count]
                count+=len(live[i])-len(new)
                live[i]=new
        if before==count:break
    candidates=[(len(s),i,k,a,sorted(s)) for i,r in live.items()
                for k in range(len(cells[i][0])) for a in range(2)
                if len(s:={w[k][a] for w in r})>1 and
                (a==0 or cells[i][1][k] in live)]
    if not candidates:
        witness.update({i:min(domain) for i,domain in live.items()})
        return None
    _,i,k,a,s=min(candidates)
    children=[]
    for val in s:
        sub=prune(h,depth,dict(live|{i:{w for w in live[i] if w[k][a]==val}}),witness)
        if sub is None:return None
        children.append(sub)
    return [count,i,k,a,s,children]

def scan(h,n,depth,supp=False):
    c=Counter()
    traces=[]
    for p,q in shapes(h,n,h//3+1,supp):
        c['pairs']+=1
        if live:=local(h,p,q,board(depth),c):
            witness = {}
            proof=prune(h,depth,live,witness)
            traces.append([p,q,proof if proof is not None else {'witness':witness}])
            if proof is None:
                print('survivor',h,n,p,q,flush=True)
                c['survive']+=1
    print(h,n,c,len(str(traces)),flush=True)
    return [h,n,dict(c),traces]

if __name__=='__main__':
    data=[scan(h,6,9,True) for h in (6,7)]
    path=Path(__file__).resolve().parents[1]/'certificates'/'a2-coincident.json'
    raw=json.dumps(data,sort_keys=True)+'\n'
    if sys.argv[1:]==['--write']:path.write_text(raw)
    else:
        assert not sys.argv[1:]
        assert raw==path.read_text()
