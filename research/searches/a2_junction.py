"""Both ends may hit junctions. Exact local model on the A2 scaffold."""
import itertools as it
import a2_seam_exchange as source
from functools import lru_cache
from collections import Counter
import json
from pathlib import Path
import sys

@lru_cache(None)
def board(depth):
    patch,cells,stars=source.scaffold(depth)
    return {i:(tuple(len(stars[source.corners(patch[i])[j]]) for j in js),tuple(ns))
            for i,(js,ns) in cells.items()}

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
                     ('+',) if i in send else ('-',) if i in recv else ('',)
                     for i in range(d)]
            for arcs in it.product(*options):
                w=''.join(('*' if i in hit else '.')+u for i,u in enumerate(arcs))
                starts=[k for k,t in enumerate(w) if t in '*+']
                for x,y in it.permutations(starts):
                    if (y-x)%len(w)!=n-1:continue
                    assert (x-y)%len(w)==m-1
                    order=tuple((j-x)%len(w) for j in range(len(w)))
                    out.append((w,order))
    return out

@lru_cache(None)
def words(h,n,lo,supp=False):
    res=[]
    for u in it.product(range(lo,h),repeat=n-1):
        x=h*(n-2)-sum(u)
        if lo<=x<h:
            w=u+(x,)
            if w<=w[::-1] and (supp or not any(h-k in w for k in w)):res.append(w)
    return res

def sums(S,j):
    return {sum(t) for t in it.combinations_with_replacement(S,j)}

def shapes(h,n,lo,supp=False):
    for p in words(h,5,lo,supp):
        if supp and any(p[i]+p[i-1]==h for i in range(5)):continue
        bad={h-x for x in p}
        for q in words(h,n,lo,supp):
            if supp and n==5 and any(q[i]+q[i-1]==h for i in range(5)):continue
            if (n>5 or p<q) and (supp or bad.isdisjoint(q)):yield p,q

def local(h,p,q,cells,stats):
    S=set(p[1:-1]+q[1:-1])
    sums2=sums(S,2)
    sums3=sums(S,3)
    ends={p[0],p[-1],q[0],q[-1]}
    double={x+y for x in sums(ends,2) for y in S}
    allgaps=S|sums2|sums3|double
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
    types=set(v for v,ns in cells.values())
    tables={v:set() for v in types}
    for a,b,g,t in motifs:
        for aa,bb,x,y in ((a,b,g,t),(a[::-1],b[::-1],t,g)):
            seq=(2*h-x,)+aa[1:-1]+(2*h-y,)+bb[-2:0:-1]
            for d in (4,5,6):
                for w,order in routes(d,len(a),len(b)):
                    vals=tuple(map(seq.__getitem__,order))
                    junctions=[]
                    arcs=[]
                    for u,z in zip(w,vals):
                        if u in '.*':
                            junctions.append(z)
                            arcs.append(())
                        elif u=='+':
                            if 2*h-z not in S:break
                            arcs[-1]+=(2*h-z,)
                        else:
                            if z not in gaps:break
                            arcs[-1]+=(-z,)
                    else:
                        state=tuple(zip(junctions,arcs))
                        for v in types:
                            if len(v)==d and all(z in fit[k] for k,z in zip(v,junctions)):
                                tables[v].add(state)
    if not all(tables.values()):return
    stats['face']+=1
    live={i:tables[v] for i,(v,ns) in cells.items()}
    last={3:total,4:sums(total,2)}
    while True:
        changed=False
        for i,(v,ns) in cells.items():
            for k,j in enumerate(ns):
                if j not in live:continue
                l=cells[j][1].index(i)
                other={(w[(l+1)%len(w)][0],tuple(-x for x in w[l][1][::-1]),w[l][0]) for w in live[j]}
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

@lru_cache(None)
def closed(depth):
    patch,cells,stars=source.scaffold(depth)
    return [[(i,cells[i][0].index(k)) for i,k in entries] for entries in stars.values()
            if len(entries)>=3 and all(i in cells for i,k in entries)]

def prune(h,depth,live):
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
                other={tuple(-x for x in w[l][1][::-1]) for w in live[j]}
                new={w for w in live[i] if w[k][1] in other}
                if not new:return [count]
                count+=len(live[i])-len(new)
                live[i]=new
        if before==count:break
    candidates=[(len(s),i,k,a,sorted(s)) for i,r in live.items()
                for k in range(len(cells[i][0])) for a in range(2)
                if len(s:={w[k][a] for w in r})>1 and
                (a==0 or cells[i][1][k] in live)]
    if not candidates:return None
    _,i,k,a,s=min(candidates)
    children=[]
    for val in s:
        sub=prune(h,depth,dict(live|{i:{w for w in live[i] if w[k][a]==val}}))
        if sub is None:return None
        children.append(sub)
    return [count,i,k,a,s,children]

def scan(h,n,depth,supp=False):
    c=Counter()
    traces=[]
    for p,q in shapes(h,n,h//3+1,supp):
        c['pairs']+=1
        if live:=local(h,p,q,board(depth),c):
            proof=prune(h,depth,live)
            traces.append([p,q,proof])
            if proof is None:
                print('survivor',h,n,p,q,flush=True)
                c['survive']+=1
    print(h,n,c,len(str(traces)),flush=True)
    return [h,n,dict(c),traces]

if __name__=='__main__':
    data=[scan(h,n,9) for n in (5,6) for h in range(5,11)]
    data.extend(scan(h,n,9,True) for h,n in [(6,5),(6,6),(7,5)])
    path=Path(__file__).resolve().parents[1]/'certificates'/'a2-junction.json'
    raw=json.dumps(data,sort_keys=True)+'\n'
    if sys.argv[1:]==['--write']:path.write_text(raw)
    else:
        assert not sys.argv[1:]
        assert raw==path.read_text()
