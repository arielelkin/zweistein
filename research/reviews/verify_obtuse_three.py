"""Cross-check the three-length domain without the producer's palette generator.

Angular branches are replayed by the producer. This checks all quotient records
and the exact cost and multiplicity cutoff on every source palette.
"""
from collections import Counter
from itertools import product
import json
from pathlib import Path
from verify_obtuse_four import transitions,check_quotient

TARGET=Path(__file__).resolve().parents[1]/'certificates'/'obtuse-three.jsonl'


def dihedral(w):
    return [v[i:]+v[:i] for v in (w,w[::-1]) for i in range(len(w))]


def normalize(w):
    d={}
    return ''.join(d.setdefault(k,str(len(d))) for k in w)


def domain():
    seen=set()
    for tail in product('012',repeat=11):
        s='0'+''.join(tail)
        if '2' not in s or '1' not in s or s.index('1')>s.index('2'):
            continue
        if s in seen or not set(s[:5])&set(s[5:]):
            continue
        a,b=s[:5],s[5:]
        images={normalize(u+v) for u,v in product(dihedral(a),dihedral(b))}
        assert min(images)==s and seen.isdisjoint(images)
        seen.update(images)
        yield a,b


def crowns(words,h):
    # Trace the product of transition matrices for all neighbors, then
    # subtract the same product limited to neighbors of the host species.
    def trace(species):
        m=[[int(i==j) for j in range(3)] for i in range(3)]
        for label in words[h]:
            new=[[0]*3 for _ in range(3)]
            for t in species:
                w=words[t]
                for i,c in enumerate(w):
                    if c!=label:
                        continue
                    a,b=int(w[i-1]),int(w[(i+1)%len(w)])
                    for k in range(3):
                        new[k][a]+=m[k][b]
                        new[k][b]+=m[k][a]
            m=new
        return sum(m[i][i] for i in range(3))
    return trace([0,1])-trace([h])


if __name__=='__main__':
    print(transitions(),'distinct signed triples')
    rows=TARGET.read_text().splitlines()
    data={tuple(x['words']):x for x in map(json.loads,rows)}
    assert len(rows)==len(data)==965
    raw=mixed=source=included=periodic=0
    tally=Counter()
    stats=Counter()
    multiplicities=Counter()
    for w in domain():
        n=crowns(w,0)*crowns(w,1)
        raw+=n
        mixed+=int(n>0)
        source+=1
        f=tuple(sorted(Counter(''.join(w)).values()))
        if n>5_000_000 and f!=(2,4,6):
            assert f[0]==1 or f[2]>=7
            continue
        multiplicities[f]+=1
        included+=n
        row=data.pop(w)
        assert not row['pending']
        stats.update(row['counts'])
        periodic+=int(bool(row['quotients']))
        face_counts=Counter(str(check_quotient(*w,q)) for q in row['quotients'])
        assert face_counts==Counter({k:v for k,v in row['counts'].items() if k.isdecimal()})
        tally.update(face_counts)
    assert (source,mixed,raw)==(1239,1005,1866614427011)
    assert not data
    print('Covered',sum(multiplicities.values()),'palettes with',included,'raw pairs')
    print(multiplicities)
    print('Positive palettes',periodic,'quotients',sum(tally.values()),tally)
    print(stats)
