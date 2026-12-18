"""Audit the order and metric claims of the 29-row continuation.

No imports from the search. Use column vectors on the exact affine solution
set, including the homogeneous coordinate. Independently expand the two
realized codes and test length words, angle sums and connected vertex links.
"""
from base64 import b64decode
from collections import Counter
import itertools
import json
from pathlib import Path
from sage.all import QQ,matrix,CyclotomicField

CERT=Path(__file__).resolve().parents[1]/'certificates'


def order():
    # Allow all weak orderings, represented canonically by consecutive ranks.
    count=0
    forms=set()
    for x in itertools.product(range(5),repeat=5):
        if set(x)!=set(range(1+max(x))): continue
        def match(i):
            a=x[i]-x[(i+2)%5]
            b=x[(i+3)%5]-x[(i+4)%5]
            return a*b>0 or a==b==0
        if not all(map(match,range(5))): continue
        count+=1
        images={tuple(x[(i+j*d)%5] for j in range(5)) for d in (-1,1) for i in range(5)}
        ranked={u for u in images if u[0]<=u[3]<=u[2]<=u[1]<=u[4]}
        assert len(ranked)==1
        forms.update(ranked)
    assert count==21 and forms=={(0,0,0,0,0),(0,1,1,0,2),(0,2,1,1,2),(0,3,2,1,4)}


def solutions(path):
    m=[[1]*5+[0]*7+[-90],[0]*5+[1]*7+[-270]]
    for t in path:
        m.append([t.count(format(j,'x')) for j in range(12)]+[-90])
    k=matrix(QQ,m).right_kernel_matrix()
    assert k.column(12)
    return tuple(tuple(r) for r in k)


def close(k,words):
    # Find reflected length words with exactly one unsolved corner equality.
    y=matrix(QQ,k)
    for h,w in enumerate(words):
        n=len(w)
        for i in range(n):
            if any(w[(i+j)%n]!=w[(i-j-1)%n] for j in range(n)): continue
            l=[y.column(5*h+(i+j)%n)-y.column(5*h+(i-j)%n) for j in range(1,n//2+1)]
            l=[v for v in l if v]
            if len(l)==1:
                y=matrix(QQ,l).right_kernel_matrix()*y
    assert y.column(12)
    return y


def metric_cases():
    records={r['index']:r for r in map(json.loads,(CERT/'obtuse-three-simplex.jsonl').read_text().splitlines())}
    for i in (197,266,267):
        row=records[i]
        groups=Counter(map(solutions,row['pending']))
        closed=Counter()
        cuts=Counter()
        for k,m in groups.items():
            y=close(k,row['words'])
            x=y.columns()
            u=x[12]
            if i==197:
                def test(a,b,c,d,e):
                    return b==30*u and a+c==d+30*u and e+2*d==30*u
                assert test(*x[:5]) or test(*x[:4][::-1],x[4])
                v=[x[1]-30*u,x[2]-30*u]
                y=matrix(QQ,v).right_kernel_matrix()*y
                x=y.columns()
                t,u=x[11:]
                assert y.nrows()==2 and u and x[:12]==[
                    t-30*u,30*u,30*u,t-30*u,90*u-2*t,90*u-t,30*u,30*u,30*u,90*u-t,t,t]
            if i==267 and y.nrows()==1:
                a=[r/u[0] for r in y[0][:-1]]
                if all(t in QQ and t.denominator()==1 for t in a):
                    # Compare transverse components by reducing a Laurent
                    # polynomial modulo the 360th cyclotomic polynomial.
                    z=CyclotomicField(360).gen()
                    s=sum(z**sum(t-90 for t in a[j+1:]) for j in range(5,11))
                    if s!=s.conjugate(): cuts['transverse']+=m
                else:
                    b=[10,9,9,9,9,11,6]
                    assert [t*21/90 for t in a[:5]]==[6,1,1,6,7]
                    assert [t*21/90 for t in a[5:]] in [b,b[::-1]]
                    def charge(t):
                        return {1:-2,10:1,11:2}.get(t,0)
                    vals=[t*21/90 for t in a]
                    assert all(sum(map(charge,t))>=0 for t in itertools.product(set(vals),repeat=3)
                               if sum(t)==21)
                    assert sum(map(charge,vals))==-1
                    cuts['capacity']+=m
            closed[tuple(tuple(r) for r in y.echelon_form())]+=m
        print(i,sum(groups.values()),'paths',len(groups),'initial',len(closed),'after closure',cuts)
        if i==197: assert len(closed)==1
        if i==266: assert len(groups)==19 and len(closed)==13
        if i==267: assert cuts=={'capacity':14,'transverse':271}


def codes():
    table=json.loads((CERT/'obtuse-three-additional.json').read_text())
    for i,n,words,angles in [
        (197,4,['00011','0000121'],[6,30,30,6,18,54,30,30,30,54,36,36]),
        (267,12,['00011','0000002'],[20,10,10,20,30,40,50,30,30,30,50,40])]:
        code,=[s for s in table[str(i)] if s.startswith('+'*n+'.')]
        offsets=[(f,j) for f in range(n) for j in range(len(words[2*f//n]))]
        mate=dict(zip(offsets,(offsets[z] for z in b64decode(code[n+1:],validate=True)),strict=True))
        def label(t): return words[2*t[0]//n][t[1]]
        def next_edge(t):
            f,j=t
            return f,(j+1)%len(words[2*f//n])
        def idx(t): return 5*(2*t[0]//n)+t[1]
        keys=set()
        for s,t in mate.items():
            assert mate[t]==s and s!=t and label(s)==label(t)
            v=next_edge(t)
            w=next_edge(mate[v])
            assert next_edge(mate[w])==s and len({s,v,w})==3
            k=tuple(sorted(map(idx,(s,v,w))))
            keys.add(''.join(format(t,'x') for t in k))
            assert sum(angles[j] for j in k)==90
        active={(0,0)}
        while (ext:=active|set(map(next_edge,active))|{mate[s] for s in active})!=active: active=ext
        assert active==set(offsets)
        if i==197: assert keys=={'019','278','356','4ab'}
        print(i,'links',sorted(keys))


if __name__=='__main__':
    order()
    metric_cases()
    codes()
