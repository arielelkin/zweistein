"""Refine the residual irrational side transfers on adjacent hexagon neighborhoods."""
import json
from pathlib import Path
from collections import defaultdict, Counter
from .irrational_hexagons import nxt,prev,corners,flat
from .pinwheel_closure import edges

def shape(p):
    hs={(5,0):0,(3,4):1,(3,-4):-1}
    vals={}
    for (x,y),h in hs.items():
        for _ in range(4):
            for m in range(1,7):
                vals[x*m,y*m]=(m,h)
            x,y=-y,x
    l,h=zip(*(vals[c-a,d-b] for (a,b),(c,d) in edges(p)))
    return p,l,h

def allrings(legal):
    out=[]
    by=defaultdict(list)
    for t in legal:
        for position,(a,b) in enumerate(t):
            c=t[(position+1)%3][1]
            by[a].append((b,prev(c)))
    for i in range(0,24,6):
        def walk(a,entry,current,used):
            if a==i+6:
                if current==entry:
                    out.append((i,tuple(used)))
            else:
                for b,d in by[a]:
                    if current==b:
                        walk(a+1,entry,d,used+[d])
        for b,d in by[i]:
            walk(i+1,b,d,[d])
    return out

def compatibility(states):
    links=defaultdict(list)
    for j,(b,t) in enumerate(states):
        for k,r in enumerate(t):
            links[b+k,r,t[k-1],t[(k+1)%6]].append(j)
    return [[links[d,a+i,nxt(s[(i+1)%6]),prev(s[i-1])] for i,d in enumerate(s)] for a,s in states]

def test(data):
    cr=sum([corners(shape(p)) for p in data['polygons']],[])
    states=allrings(data['remaining'])
    assert [sum(a==s for a,t in states) for s in range(0,24,6)]==data['rings']
    counts=[len(states)]
    while states:
        G=compatibility(states)
        keep=[s for s,g in zip(states,G) if all(g)]
        if len(keep)==len(states):
            break
        states=keep
        counts.append(len(states))
    if not states:
        return {'result':'unsupported','counts':counts}
    arc_counts=[]
    while True:
        total=sum(len(adj) for g in G for adj in g)
        arc_counts.append(total)
        def allowed(j,i,k):
            b=states[j][1][i]%6
            return all(set(G[j][(i+u)%6]).intersection(G[k][(b-u)%6]) for u in (-1,1))
        G=[[[k for k in adj if all(G[k]) and allowed(j,i,k)] for i,adj in enumerate(g)] for j,g in enumerate(G)]
        if sum(len(adj) for g in G for adj in g)==total:
            break
    remap={j:k for k,j in enumerate(j for j,g in enumerate(G) if all(g))}
    G=[[[remap[k] for k in adj] for adj in g] for g in G if all(g)]
    states=[states[j] for j in remap]
    if not states:
        return {'result':'unsupported','counts':counts,'arcs':arc_counts}
    delta=[[cr[a+i][5]-cr[b][5] for i,b in enumerate(t)] for a,t in states]
    for j,g in enumerate(G):
        for i,adj in enumerate(g):
            b=states[j][1][i]%6
            assert all(j in G[k][b] and delta[k][b]==-delta[j][i] for k in adj)
    heights={}
    flat=True
    for j in range(len(states)):
        if j in heights:
            continue
        heights[j]=0
        stack=[j]
        while stack:
            a=stack.pop()
            for i,adj in enumerate(G[a]):
                for b in adj:
                    v=heights[a]+delta[a][i]
                    if b in heights:
                        if heights[b]!=v:
                            flat=False
                    else:
                        heights[b]=v
                        stack.append(b)
    # Bellman lower bound for the maximum height attained in a ball.
    lower=[0]*len(states)
    history=[min(lower)]
    for _ in range(2*len(states)):
        up=[max([lower[a]]+[delta[a][i]+min(lower[b] for b in adj) for i,adj in enumerate(g)]) for a,g in enumerate(G)]
        history.append(min(up))
        if up==lower or min(up)>0:
            break
        lower=up
    return dict(result='flat' if flat else 'ascent' if history[-1]>0 else 'open',counts=counts,
                arcs=arc_counts,branches=dict(Counter(len(adj) for g in G for adj in g)),ascent=history,ceiling=max(lower))
if __name__=='__main__':
    data=json.loads(Path('research/certificates/irrational-hexagons.json').read_text())
    import sys
    out={r['id']:test(r) for r in data['examples']}
    Path(sys.argv[1]).write_text(json.dumps(out)+'\n')
