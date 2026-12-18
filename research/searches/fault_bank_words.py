"""Enumerate all ordered pairs of equal-content banks, retaining one exact drawing."""
from collections import Counter
import itertools
from pathlib import Path
import json
import sys
from sage.all import AA

def sweep(n):
    words=list(itertools.product((0,1), repeat=n))
    hist=Counter()
    for u in words:
        for v in words:
            if sum(u)!=sum(v): continue
            drift=peak=0
            for i,(a,b) in enumerate(zip(u,v)):
                drift+=a-b
                peak=max(peak,abs(drift))
                if drift==0 and i+1<n: break
            else:
                hist[peak]+=1
    return dict(sorted(hist.items()))

def drawing(n):
    r=lambda i: AA(i).sqrt()
    w=(11+r(5))/10
    x=AA(1)
    y=3-r(3)*w
    t=2*r(3)-2*w
    k,l,m=r(7),r(29),r(11)
    c=(r(6)+r(2))/4
    s=(r(6)-r(2))/4
    L=m/2+k/r(2)+c*l
    h=r(3)*m/2+s*l-k/r(2)
    assert 0<y<x and h>0 and t>0 and 2*x+y+w+t<L
    A=[(AA(0),AA(0)),(x,0),(3*x/2,r(3)/2),((3-y)/2,r(3)*(1+y)/2),(0,t)]
    B=[(AA(0),AA(0)),(L,0),(L,h),(L-k/r(2),h+k/r(2)),(m/2,r(3)*m/2)]
    # Rotate the reversed y edge to the positive x-axis and reflect to the upper bank.
    Ay=[((a-A[3][0])/2-r(3)*(b-A[3][1])/2,
         -r(3)*(a-A[3][0])/2-(b-A[3][1])/2) for a,b in A]
    assert Ay[2]==(y,0) and Ay[3]==(0,0)
    tiles=[]
    lengths=[x,y,L]
    def scalar(p):
        return sum(a*b for a,b in zip(lengths,p) if b)
    def place(poly,p,d):
        tiles.append((tuple(p),[(a,d*b) for a,b in poly]))
    starts=[]
    for d in (1,-1):
        p=[0,0,0]
        for i in range(n):
            long=(i<n//2)==(d>0)
            place(A if long else Ay,p,d)
            p[0 if long else 1]+=1
            place(B,p,d)
            p[2]+=1
        starts.append(p)
    assert starts[0]==starts[1]
    def separated(P,Q):
        for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
            side=lambda u,v: (c-a)*(v-b)-(d-b)*(u-a)
            if all(side(*q)>=0 for q in P) and all(side(*q)<=0 for q in Q): return True
            if all(side(*q)<=0 for q in P) and all(side(*q)>=0 for q in Q): return True
        return False
    for (p,P),(q,Q) in itertools.combinations(tiles,2):
        if all(a[1]>=0 for a in P) and all(b[1]<=0 for b in Q): continue
        offset=scalar([b-a for a,b in zip(p,q)])
        Q=[(u+offset,v) for u,v in Q]
        if max(u for u,v in P)<=min(u for u,v in Q): continue
        assert separated(P,Q) or separated(Q,P)
    return dict(n=n,description="Diagnostic coordinates rounded to 8 decimals. See fault-bank-words.md for exact geometry.",
                polygons=[[[round(float(scalar(p)+a),8),round(float(b),8)] for a,b in T] for p,T in tiles])

if __name__=="__main__":
    data=dict(ordered_excursions={str(n):sweep(n) for n in range(2,11)},drawing=drawing(8))
    path=Path(__file__).resolve().parents[1]/'certificates'/'fault-bank-words.json'
    if sys.argv[1:]==['--write']: path.write_text(json.dumps(data,indent=2)+'\n')
    assert json.loads(path.read_text())==json.loads(json.dumps(data))
    print(data['ordered_excursions'])
