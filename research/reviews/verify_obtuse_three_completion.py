"""Independently verify links, affine and metric reductions for the later tail batches."""
from collections import Counter
from itertools import combinations_with_replacement
from sage.all import CyclotomicField
from obtuse_three_last_metrics import (
    CERT,CELLS,QQ,matrix,e,equations,json,one,read,relation,triples,check_path,
)


def symmetry(words,span):
    for start,w in zip((0,5),words,strict=True):
        n=len(w)
        for k in range(n):
            if any(w[i]!=w[(k-i-1)%n] for i in range(n)): continue
            tests=[e[start+i]-e[start+(k-i)%n] for i in range(n) if i<(k-i)%n]
            missing=[v for v in tests if v not in span]
            if len(missing)==1:
                span=matrix(QQ,list(span.basis())+missing).row_space()
    return span


def fixed_case(span):
    # All twelve excesses are fixed in degrees.
    assert span.dimension()==12
    a=span.basis_matrix()
    assert a[:,:12].is_one()
    x=[-q for q in a.column(12)]
    assert all(0<q<90 for q in x)
    if x[5] in (QQ(300)/7,QQ(180)/7):
        # The weights of types 5 and a (or b and 6) cannot cover 1,2.
        special=(5,10) if x[5]==QQ(300)/7 else (11,6)
        for t in combinations_with_replacement(range(12),3):
            if sum(x[j] for j in t)==90:
                assert t.count(special[0])+2*t.count(special[1])>=2*(t.count(1)+t.count(2))
        return 'capacity'
    # Six copies of length zero on B cannot close against its last edge.
    assert all(q.denominator()==1 for q in x)
    z=CyclotomicField(360).gen()
    dirs=[z**0]
    for q in x[6:]: dirs.append(dirs[-1]*z**(90-q))
    v=sum(dirs[:6])/dirs[6]
    assert v!=v.conjugate()
    return 'direction'


def pentagon_197(span):
    def forms(a,b,c,d,f):
        t=d+30*one
        return all(v in span for v in [a+c-t,b-30*one,f+2*t-90*one])
    assert forms(*e[:5]) or forms(*e[:4][::-1],e[4])
    return matrix(QQ,list(span.basis())+[e[j]-30*one for j in (1,2)]).row_space()


def verify_pending(i,r,additional):
    words=r['words']
    cells=[list(map(relation,triples(words,code))) for code in additional[str(i)]]
    freq=Counter()
    for path in r['pending']:
        key=tuple(tuple(row) for row in equations(path).echelon_form() if any(row))
        freq[key]+=1
    counts=Counter()
    for k,m in freq.items():
        span=symmetry(words,matrix(QQ,k).row_space())
        if i==197:
            assert words==['00011','0000121']
            span=pentagon_197(span)
        if any(all(v in span for v in cell) for cell in cells):
            counts['cell']+=m
        else:
            assert i==267 and words==['00011','0000002']
            counts[fixed_case(span)]+=m
    print(i,'paths',sum(counts.values()),'spaces',len(freq),counts)


def run():
    initial=read('chain')
    base={i:r for i,r in initial.items() if r['status']!='finished'}
    assert len(base)==28
    batches={t:read(t) for t in ('simplex','order','rings','extended')}
    assert sorted(batches['simplex'])==sorted(i for i,r in base.items() if r['words'][0]!='00000')
    assert sorted(batches['order'])==sorted(i for i,r in base.items() if r['words'][0]=='00000')
    assert sorted(batches['rings'])==[191,212,263,270]
    assert set(batches['extended'])=={191,263,272,261,264,271,273}
    rows={i:initial[i] for i in (140,141,144,198)}
    for t,batch in batches.items():
        print(t,'visits',sum(r['counts'].get('visit',0) for r in batch.values()))
        for i,r in batch.items():
            assert base[i]['words']==r['words']
            cap=24576 if t=='rings' else 65536 if t=='extended' and i in (191,263) else 8192
            n=750000 if t=='rings' else 1000000 if t=='extended' and i not in (191,263) else 350000
            counts=r['counts']
            assert r['status'] in {'crowns','nodes','finished'}
            assert (r['status']=='crowns')==(r['largest']>cap)
            assert counts['visit']<=n and (r['status']!='nodes' or counts['visit']==n)
            assert counts.get('pending',0)==len(r['pending'])
            assert Counter(code.index('.') for code in r['quotients'])=={int(k):v for k,v in counts.items() if k.isdecimal()}
            rows[i]=r
    additional=json.loads((CERT/'obtuse-three-additional.json').read_text())
    for i,c in CELLS.items(): additional[str(i)]=[c]
    closed=[]
    tally=Counter()
    for i,r in sorted(rows.items()):
        words=r['words']
        result=Counter()
        for code in r['quotients']+additional.get(str(i),[]):
            stars=triples(words,code)
            n=code.index('.')
            if n==24 and i==272:
                assert words==['00001','0000002']
                span=equations(stars).row_space()
                def fails(x):
                    u=x[0]-30*one
                    return all(z in span for z in [x[1]-30*one,x[2]+2*u-30*one,
                                                   x[3]+30*one-3*u,x[4]+2*u-30*one])
                assert fails(e[:5]) or fails(e[:5][::-1])
            elif n==24:
                assert i==268 and words==['00001','0000022']
                a=[40,50,50,30,50,20]
                span=equations(stars).row_space()
                assert any(all(z-q*one in span for z,q in zip(e[5:],b+[30],strict=True)) for b in (a,a[::-1]))
            else:
                assert n in {4,6,8,12,16}
            result[n]+=1
        if r['pending']:
            if i in (140,141,144,198):
                for p in r['pending']: check_path(i,r,p)
            else:
                verify_pending(i,r,additional)
        if r['status']=='finished':
            closed.append(i)
            tally.update(result)
    print('covered',len(closed),closed,tally)
    print('remaining',sorted(set(rows)-set(closed)))


if __name__=='__main__': run()
