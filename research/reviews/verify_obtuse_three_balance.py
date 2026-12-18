"""Recompute the deferred domain and read both passes without the sweep classes."""
from base64 import b64decode
from collections import Counter
import json
from pathlib import Path
from verify_obtuse_three import domain,crowns

CERT=Path(__file__).resolve().parents[1]/'certificates'


def quotient(words,code,complete):
    hands,encoded=code.split('.')
    n=len(hands)
    assert n in (4,6,8,12,16,24) and set(hands)<={'+','-'}
    mate=b64decode(encoded,validate=True)
    label=[]
    corner=[]
    succ=[]
    for i,hand in enumerate(hands):
        h=int(2*i>=n)
        w=words[h]
        k=len(label)
        for j in range(len(w)):
            label.append(w[j if hand=='+' else -1-j])
            corner.append(5*h+(j if hand=='+' else -j%len(w)))
            succ.append(k+(j+1)%len(w))
    assert len(label)==len(mate)
    todo=[0]
    seen=set()
    triples=set()
    while todo:
        i=todo.pop()
        if i in seen: continue
        seen.add(i)
        j=mate[i]
        assert i!=j and mate[j]==i and label[i]==label[j]
        todo.extend((j,succ[i]))
        p=succ[j]
        q=succ[mate[p]]
        assert len({i,p,q})==3 and succ[mate[q]]==i
        triples.add(tuple(sorted((corner[i],corner[p],corner[q]))))
    assert len(seen)==len(label)
    if n==24 and complete:
        # An impossible premise is not evidence that a 24-face cell is needed.
        assert (1,2,3) in triples
    return n


def check(name,eligible,limit):
    entries=list(map(json.loads,(CERT/f'obtuse-three-{name}.jsonl').read_text().splitlines()))
    assert sorted(e['index'] for e in entries)==sorted(eligible)
    tally=Counter()
    status=Counter()
    failed=[]
    total=0
    for r in entries:
        i=r['index']
        w=tail[i][1]
        assert w==tuple(r['words'])
        counts=r['counts']
        node=counts.get('visit',0)
        assert node<=limit and r['status'] in {'crowns','nodes','finished'}
        assert (r['status']=='crowns')==(r['largest']>4096)
        assert r['status']!='nodes' or node==limit
        assert counts.get('pending',0)==len(r['pending'])
        complete=(r['status']=='finished' and (not r['pending'] or name=='chain' and i in {17,110,113,143,150}))
        sizes=Counter(quotient(w,q,complete) for q in r['quotients'])
        assert sizes=={int(k):v for k,v in counts.items() if k.isdecimal()}
        s=r['status']
        if complete:
            tally.update(sizes)
        else:
            failed.append(i)
        status[s,bool(r['pending'])]+=1
        total+=node
    print(name,total,'nodes',status,'fully covered',len(entries)-len(failed),tally)
    return sorted(failed)


if __name__=='__main__':
    tail=sorted((n,w) for w in domain() if (n:=crowns(w,0)*crowns(w,1))>5_000_000
                and sorted(Counter(''.join(w)).values())!=[2,4,6])
    assert len(tail)==274 and sum(n for n,w in tail)==1865922283920
    remainder=check('balance',range(274),20000)
    remainder=check('chain',remainder,75000)
    print('Open indices',remainder)
