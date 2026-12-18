"""Recompute rank, angle and reciprocal crown tests after the endpoint search."""
from collections import Counter, defaultdict
import sys
import json
from unit_planes import TARGET, parse, fmt
from unit_seven import quotient
from unit_seven_shape import check_shape
from obtuse_four_oriented import NEXT, Vertices, union, peel
from obtuse_four import Sweep, encode
from unit_star_rank import WORDS, span, closure
from sage.all import Polyhedron, QQ, matrix


def records():
    data=defaultdict(set)
    for m in (4,5,6):
        path=TARGET/f'unit-planes-{m}.json'
        entries=json.loads(path.read_text())['survivors']
        for key,needs in entries.items():
            data[parse(key)].update(parse(t) for t in needs)
    return data


def angle(legal):
    E=[[-1]+[t.count(i) for i in range(12)] for t in legal]+[[-1]+[1]*5+[0]*7]
    I=[[0]+list(row) for row in matrix.identity(QQ,12)]
    B=Polyhedron(eqns=E,ieqs=I)
    return bool(B.vertices()) and all(any(v[i]>0 for v in B.vertices()) for i in range(12))


def rank(rows):
    if not rows:
        return 0
    return matrix(QQ,[[t.count(i) for i in range(12)] for t in rows]).rank()


def count(data):
    V=Vertices('0'*12)
    status=Counter()
    for legal,needs in sorted(data.items()):
        s=span(legal)
        assert rank(legal)==7 and closure(s)==legal
        assert all(set(r)<=set(legal) for r in needs)
        if not angle(legal):
            status['angle']+=1
            continue
        m=V.prune(union(V.eq[t] for t in legal))
        rings=list(peel(V.crowns(m)))[-1]
        present={tuple(sorted(x%12 for x in (a,b,NEXT[d])))
                 for r in rings for a,b,d,e in r}
        if rank(present)<7:
            status['rank']+=1
            continue
        if not any(set(raw)<=present for raw in needs):
            status['need']+=1
            continue
        status['alive']+=1
        yield legal
    print(status,flush=True)


def solve(data):
    pending=[]
    certificates=[]
    engine=Sweep(WORDS)
    for legal in count(data):
        if any(quotient(w)<=set(legal) for w in certificates):
            continue
        keep=engine.crowns(engine.reduce(union(engine.eq[t] for t in legal)))
        result=engine.solve(legal,keep) if keep else None
        if result:
            w=encode(*result)
            assert quotient(w)<=set(legal)
            certificates.append(w)
        else:
            pending.append(fmt(legal))
            print('pending',fmt(legal),flush=True)
    print(Counter(len(w.split('.')[0]) for w in certificates),len(pending),flush=True)
    # The exceptional system forces equal pentagon turns 0 and 2.
    strong=closure(span(EXCEPTION+((0,8,11),)))
    keep=engine.crowns(engine.reduce(union(engine.eq[t] for t in strong)))
    extra=encode(*engine.solve(strong,keep))
    assert len(extra.split('.')[0])==4 and quotient(extra)<=set(strong)
    return dict(records=certificates,pending=pending,extra=extra)


EXCEPTION=parse('015 037 0ab 156 247 28b 367 389 49a 6ab')


def verify(data,recs):
    assert not recs['pending']
    witnesses=[(len(w.split('.')[0]),quotient(w)) for w in recs['records']]
    tally=Counter()
    for legal in count(data):
        best=min(n for n,stars in witnesses if stars<=set(legal))
        if best<=8:
            tally[best]+=1
        elif legal==EXCEPTION:
            strong=legal+((0,8,11),)
            extra=recs['extra']
            assert len(extra.split('.')[0])==4
            assert rank(strong)==rank(strong+tuple(quotient(extra)))
            tally['extra']+=1
        else:
            print(fmt(legal),flush=True)
            assert check_shape(legal)
            tally['shape']+=1
    print(tally)
    assert tally=={4:424,6:4,8:231,'extra':1,'shape':11}


if __name__=='__main__':
    data=records()
    assert len(data)==828
    path=TARGET/'unit-planes-records.json'
    if '--write' in sys.argv:
        path.write_text(json.dumps(solve(data),indent=2)+'\n')
    recs=json.loads(path.read_text())
    if '--regenerate' in sys.argv:
        assert recs==solve(data)
    verify(data,recs)
