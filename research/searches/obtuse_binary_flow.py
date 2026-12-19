"""Binary trivalent stars with seam flows, angles and connectivity."""
import z3 as z
from itertools import product, permutations
from collections import defaultdict
from pathlib import Path
from base64 import b64decode
import json
import sys

records={r['index']:r for r in map(json.loads,(Path(__file__).parent.parent/'certificates'/'obtuse-binary-axis.jsonl').read_text().splitlines())}

def verify(words,code):
    hands,blob=code.split('.')
    mate=b64decode(blob,validate=True)
    n=len(hands)
    assert n%2==0 and set(hands)<={'+','-'}
    angles=[]; lengths=[]; nxt=[]; face=[]
    for i,hand in enumerate(hands):
        k=int(i>=n//2)
        word=words[k]
        head=len(face)
        for t in range(len(word)):
            face.append(i)
            lengths.append(word[t if hand=='+' else -1-t])
            angles.append(5*k+(t if hand=='+' else -t%len(word)))
            nxt.append(head+(t+1)%len(word))
    assert len(mate)==len(face)
    triples=set()
    for i,j in enumerate(mate):
        assert mate[j]==i!=j and lengths[i]==lengths[j]
        b=nxt[j]; c=nxt[mate[b]]
        assert nxt[mate[c]]==i and len({i,b,c})==3
        triples.add(tuple(sorted((angles[i],angles[b],angles[c]))))
    seen={0}
    for _ in hands:
        seen.update(face[j] for i,j in enumerate(mate) if face[i] in seen)
    assert len(seen)==n
    return sorted(triples)

def solve(i,cap):
    r=records[i]
    words=r['words']
    w=''.join(words)
    s=z.SolverFor('QF_LRA')
    x=z.Reals(' '.join(f'x{j}' for j in range(12)))
    for a in x:s.add(a>0,a<1)
    s.add(sum(x[:5])==1,sum(x[5:])==3)
    symmetry=defaultdict(list)
    for h,word in zip((0,5),words):
        n=len(word)
        for v,d in product(range(n),(-1,1)):
            corners=[h+(v+d*j)%n for j in range(n)]
            sides=[h+(v+d*j-(d<0))%n for j in range(n)]
            if ''.join(w[j] for j in sides)!=word:continue
            if h==0 and d==-1 and len(set(word))>1:
                fixed=3*v%5
                assert corners[fixed]==fixed
                a,b,c,e,f=x[fixed:5]+x[:fixed]
                s.add(z.Or(z.And(f>b,c-e>f-b),z.And(f==b,c==e)))
            eq=z.And(*(x[h+j]==x[t] for j,t in enumerate(corners)))
            for j,t in enumerate(sides):
                if h+j<t:symmetry[h+j,t].append(eq)
    if words[0]=='00000':
        a,d,c,b,e=x[:5]
        s.add(z.Or(z.And(a==b,d==c),z.And(a<b,b-a<d-c)),
              z.Or(z.And(e==d,c==b),z.And(d<e,e-d<c-b)),a<e)
    for code in r['quotients']:
        s.add(z.Or(*(sum(x[j] for j in t)!=1 for t in verify(words,code))))
    prev=[4,0,1,2,3,11,5,6,7,8,9,10]
    after=[prev.index(j) for j in range(12)]
    def out(a):return a[0] if a[1] else prev[a[0]]
    def flip(a):return a[0],1-a[1]
    def far(a):return (after[a[0]],0) if a[1] else (prev[a[0]],1)
    changes={j for j in range(12) if w[j]!=w[prev[j]]}
    assert len(changes)<=8
    counts=defaultdict(list); seam=defaultdict(list); bypair=defaultdict(list)
    stars={}
    for t in product(product(range(12),range(2)),repeat=3):
        rev=tuple(map(flip,t[::-1]))
        if any(u[k:]+u[:k]<t for u in (t,rev) for k in range(3)):continue
        pairs=[tuple(sorted((t[j-1],flip(t[j])))) for j in range(3)]
        if any(w[out(a)]!=w[out(b)] for a,b in pairs):continue
        trip=tuple(sorted(a[0] for a in t))
        if len(changes)==8 and not changes.intersection(trip):continue
        if trip[-1]<5 and len(set(trip))==3:continue
        f=z.Real('f'+str(len(stars)))
        stars[t]=f
        s.add(f>=0,z.Implies(f>0,sum(x[j] for j in trip)==1))
        for j in trip:counts[j].append(f)
        for pair in pairs:
            seam[pair].append(f)
            bypair[tuple(sorted(map(out,pair)))].append(f)
    for j in range(12):s.add(sum(counts[j])==1)
    for a,fs in seam.items():
        b=tuple(sorted(map(far,a)))
        s.add(sum(fs)==sum(seam.get(b,[])))
    # Connected iff distances can decrease to fixed root.
    distance=[z.Real(f'd{j}') for j in range(12)]
    for j in range(12):
        if j==w.index(w[j]):continue
        choices=[]
        for k in range(12):
            if k==j or w[k]!=w[j]:continue
            p=tuple(sorted((j,k)))
            choices.append(z.And(distance[k]<distance[j],z.Or(sum(bypair[p])>0,*symmetry[p])))
        s.add(z.Or(*choices))
    print(i,words,len(stars),flush=True)
    if cap:s.set(rlimit=cap)
    result=s.check()
    print(i,result,s.statistics().get_key_value('rlimit count'),flush=True)
    if result==z.sat:
        m=s.model()
        print([str(m[a]) for a in x])
        print([(t,str(m[f])) for t,f in stars.items() if z.is_true(m.eval(f>0))])

def batch(write):
    from concurrent.futures import ThreadPoolExecutor
    from subprocess import check_output
    target=Path(__file__).parent.parent/'certificates'/'obtuse-binary-flow-fixed.jsonl'
    prior={r['index']:r for r in map(json.loads,target.read_text().splitlines())} if target.exists() else {}
    ids=[i for i in sorted(records) if i not in (33,36,40,41,51,55)]
    assert len(ids)==57
    ids=[i for i in ids if i<62]
    assert len(ids)==49
    def run(i):
        output=check_output([sys.executable,__file__,str(i),'1500000'],text=True)
        return dict(index=i,output=output.splitlines())
    with ThreadPoolExecutor(3) as pool:
        for record in pool.map(run,[i for i in ids if not write or i not in prior]):
            i=record['index']
            if write:
                with target.open('a') as f:f.write(json.dumps(record)+'\n')
            else:assert record==prior[i]
            print(record['output'][1],flush=True)

if __name__=='__main__':
    if len(sys.argv)>2:solve(*map(int,sys.argv[1:]))
    else:batch('--write' in sys.argv)
