"""Cover every right-triangle star language by periodic maps or local impossibility."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path



def orbit(p):
    for q in (p,p[::-1]):
        for i in range(len(p)):yield q[i:]+q[:i]

def words(a):
    t=(a,F(1,2)-a,F(1,2))
    def go(p,angle):
        for j in range(p[0],3):
            if j==p[-1]:continue
            add=angle+t[3-p[-1]-j]
            if j==p[0] and add==2 and p==min(orbit(p)):yield p
            if add<2:yield from go(p+(j,),add)
    for i in (0,1):yield from go((i,),0)

def vec(p):
    return tuple(len(p)-2*p.count(i) for i in range(3))

def max_sets(W,killed):
    used={frozenset(W)}
    for t in sorted(killed,key=lambda x:(len(x),sorted(x))):
        nxt=set()
        for S in used:
            if t<=S:
                nxt.update(S-{i} for i in t)
            else:nxt.add(S)
        used={S for S in nxt if not any(S<T for T in nxt)}
    return sorted(used,key=lambda x:(len(x),sorted(x)))


def rev(p):
    return p[:1]+p[:0:-1]


def turns(W):
    out=[set() for i in range(3)]
    for p in W:
        for q in orbit(p):
            if q[0]==(q[1]-1)%3:out[q[1]].add(q)
    face=set()
    for ps in itertools.product(*out):
        marks=[]
        for i,p in enumerate(ps):
            q=ps[(i+1)%3]
            if p[2]==q[-1]:break
            marks.append(tuple(sorted((p[1:]+p[:1],rev(q)))))
        else:face.add(tuple(marks))
    return face

def flip(e):
    return tuple(sorted(map(rev,e)))

def prune(W):
    F=turns(W)
    while True:
        links={flip(e) for f in F for e in f}
        G={f for f in F if all(e in links for e in f)}
        if G==F:return F
        F=G


def verify(cell):
    label,mate=cell
    assert len(label)==len(mate)>0 and len(mate)%3==0
    assert all(sorted(label[i:i+3])==[0,1,2] for i in range(0,len(label),3))
    assert all(0<=j<len(label) and j!=i and mate[j]==i and label[j]==label[i] for i,j in enumerate(mate))
    out=set()
    used=set()
    for i in range(len(label)):
        if i in used:continue
        p=[];j=i
        while j not in used:
            used.add(j);p.append(label[j])
            k=mate[j];j=k-k%3+(k+1)%3
        assert j==i
        out.add(min(orbit(tuple(p))))
    return frozenset(out)



def symmetric():
    # Exactly x corners of each acute type and 4-x right corners.
    for n in range(4,9):
        for p in itertools.product(range(3),repeat=n):
            if any(i==j for i,j in zip(p,p[1:]+p[:1])):continue
            if vec(p)==(n-4,n-4,8-n) and p==min(orbit(p)):yield p


if __name__ == '__main__':
    assert __debug__
    cells=json.loads((Path(__file__).resolve().parents[1]/'certificates/triangle-right.json').read_text())
    cover={verify(cell) for cell in cells}
    assert len(cover)==len(cells)==35
    for a in (None,F(1,6),F(1,4)):
        W=sorted(symmetric() if a is None else words(a))
        maximal=max_sets(W,cover)
        print(a or 'equal acute counts','words',len(W),'maximal uncovered',len(maximal))
        for S in maximal:
            assert not prune(S)
    print('All covered by checked maps or empty triangle domains')
