"""One pure sector in each positive star of a saturated binary row."""
from itertools import product
from collections import defaultdict
import sys
import z3 as z
from obtuse_binary_flow import records, verify

def test(i,limit):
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
        for v in range(n):
            corners=[h+(v-j)%n for j in range(n)]
            sides=[h+(v-j-1)%n for j in range(n)]
            if ''.join(w[j] for j in sides)!=word:continue
            if h==0:
                fixed=3*v%5
                assert corners[fixed]==fixed
                a,b,c,e,f=x[fixed:5]+x[:fixed]
                D,H=f-b,c-e
                s.add(z.Or(z.And(D>0,H>D),z.And(D==0,H==0)))
                if word=='00101':s.add(z.Implies(D>0,z.And(7*D<5*H,H<2*D)))
                if word=='00011':s.add(z.Implies(D>0,2*H<5*D))
            eq=z.And(*(x[h+j]==x[t] for j,t in enumerate(corners)))
            for j,t in enumerate(sides):
                if h+j<t:symmetry[h+j,t].append(eq)
    prev=[4,0,1,2,3,11,5,6,7,8,9,10]
    after=[prev.index(j) for j in range(12)]
    change=[j for j in range(12) if w[j]!=w[prev[j]]]
    assert len(change)==8
    def side(j,label):return j if w[j]==label else prev[j]
    def ray(a,b,j,k):
        assert w[j]==w[k]
        return tuple(sorted(((a,j),(b,k))))
    def rev(p):return tuple(sorted(((j if a!=j else after[j],j) for a,j in p)))
    stars={}
    for t in product([j for j in range(12) if j not in change],change,change):
        u,v,y=t
        if max(t)<5 and len(set(t))==3:continue
        L=w[u]
        M='1' if L=='0' else '0'
        stars[t]=(ray(u,v,prev[u],side(v,L)),ray(u,y,u,side(y,L)),ray(v,y,side(v,M),side(y,M)))
    while True:
        rays={p for ps in stars.values() for p in ps}
        old=len(stars)
        stars={t:ps for t,ps in stars.items() if all(rev(p) in rays for p in ps)}
        if old==len(stars):break
    print(i,len(stars),flush=True)
    counts=defaultdict(list); seam=defaultdict(list); bypair=defaultdict(list)
    freq={}
    for t,ps in stars.items():
        f=z.Real('f'+str(len(freq)))
        freq[t]=f
        s.add(f>=0,z.Implies(f>0,sum(x[j] for j in t)==1))
        for j in t:counts[j].append(f)
        for p in ps:
            seam[p].append(f)
            bypair[tuple(sorted(j for a,j in p))].append(f)
    for j in range(12):s.add(sum(counts[j])==1)
    for p,fs in seam.items():
        if p<rev(p):s.add(sum(fs)==sum(seam[rev(p)]))
    # Every positive star belongs to a complete positive crown at each sector.
    paths=defaultdict(list)
    for t,ps in stars.items():
        for j,u in enumerate(t):

            rec={}
            for k in ((0,1),(0,2),(1,2))[j]:
                p=ps[k]
                for a,b in p:
                    if a==u:
                        rec[b]=p
            assert set(rec)=={u,prev[u]}
            paths[u,rev(rec[prev[u]]),rec[u]].append(freq[t])
    for L in '01':
        group=[j for j in range(12) if w[j]==L]
        for bits in range(1,1<<(len(group)-1)):
            cut={j for b,j in enumerate(group) if bits>>b&1}
            crossing=[p for p in sorted(bypair.keys()|symmetry.keys()) if w[p[0]]==L and len(cut.intersection(p))==1 and p[0]!=p[1]]
            s.add(z.Or(*[sum(bypair[p])>0 for p in crossing],*[e for p in crossing for e in symmetry[p]]))
    for code in r['quotients']:
        s.add(z.Or(*(sum(x[j] for j in t)!=1 for t in verify(words,code))))
    if limit:s.set(rlimit=limit)
    for step in range(40):
        result=s.check()
        print(i,step,result,flush=True)
        if result!=z.sat:return
        m=s.model()
        active=[k for k,fs in paths.items() if z.is_true(m.eval(sum(fs)>0))]
        cuts=[]
        for u,a,b in active:
            reached={(u,b)}
            k=after[u]
            while k!=u:
                reached.update((w,y) for w,j,y in active if w==k and (prev[k],j) in reached)
                k=after[k]
            if (prev[u],a) in reached:continue
            # Any crown with this transition leaves reached before returning.
            missing=[sum(fs) for (k,j,y),fs in paths.items()
                     if k!=u and (prev[k],j) in reached and (k,y) not in reached]
            cuts.append(sum(paths[u,a,b])<=sum(missing))
        if not cuts:
            print([str(m[a]) for a in x])
            print([(t,str(m[f])) for t,f in freq.items() if z.is_true(m.eval(f>0))])
            return
        s.add(*cuts)
    print('step limit')
if __name__=='__main__':test(*map(int,sys.argv[1:]))
