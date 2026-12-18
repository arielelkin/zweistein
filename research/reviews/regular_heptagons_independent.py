"""Audit the regular pentagon and strictly obtuse heptagon results."""
from collections import Counter
from itertools import product, combinations
import json
from pathlib import Path
from sage.all import AA, QQbar, CyclotomicField

base = Path(__file__).resolve().parents[1] / 'certificates'


def check(row):
    # Work in native corner indices and merge endpoints as unoriented sets.
    n = len(row['hands'])//2
    case = row['case']
    hands = row['hands']
    assert hands == ([-1,-1,1,1,1,1,-1,-1] if n==4 else [-1,-1,1,1])
    v = {(f,j):{(f,j)} for f in range(2*n) for j in range(5 if f<n else 7)}
    used = set()

    def join(f,j,g,k):
        for h,l,t,m in ((f,j,g,k),(g,k,f,j)):
            assert (h,l) not in used
            used.add((h,l))
            pos = lambda i,a: a if hands[i]>0 else (5 if i<n else 7)-a-1
            assert row['partners'][h][pos(h,l)] == [t,pos(t,m)]
        for d in (0,1):
            p = (f,(j+d)%(5 if f<n else 7))
            q = (g,(k+(1-d if hands[f]==hands[g] else d))%(5 if g<n else 7))
            group = v[p] | v[q]
            for t in group:
                v[t] = group

    for i in range(n):
        d = i^1
        if i%2==0:
            join(i,0,d,0)
        join(i,1,n+i,0)
        join(i,4,n+d,6)
        alternate = {'S':(d,2,i,4),'A':(i^2,2,i,4),'B':(i^2,4,i^3,2)}
        a,b,c,e = alternate[case]
        join(i,2,n+a,b)
        join(i,3,n+c,e)
        if case!='S':
            join(n+i,1,n+(i^2),3 if case=='A' else 5)
        if i%2==0:
            for j in {'S':[1,3,5],'A':[5],'B':[3]}[case]:
                join(n+i,j,n+d,j)
    assert used==set(v)
    links = set(map(frozenset,v.values()))
    sig = Counter(tuple(sorted(j if i>=n else -1 for i,j in link)) for link in links)
    pairs = {'S':[(1,2),(3,4),(5,6)], 'A':[(1,3),(2,4),(5,6)], 'B':[(1,5),(2,6),(3,4)]}
    assert sig == Counter({(-1,*p):n for p in [(-1,0)]+pairs[case]})
    assert sig == Counter(map(tuple,row['cycles']))


def metric(row):
    # Solve the two equations for the free edges from scratch.
    z = QQbar.zeta(20)
    if row['word']=='equilateral':
        # Intersect a circle around 0 and a circle around target, by factoring
        # the equation for the unknown a using a conjugate = reciprocal.
        m = 1+z**3
        target = -1-z**9-z**12-z**18
        x = QQbar['x'].gen()
        eq = (target-m*x)*(target.conjugate()*x-m.conjugate())-x
        roots = eq.roots(multiplicities=False)
        assert len(roots)==2
        a = next(w for w in roots if (m*w/target).imag()<0)
        c = (target-m*a)/z**12
        turns = [z**2,a,z**3,z**6/a,z**3,c,z**6/c]
        lengths = [1]*7
    else:
        F = CyclotomicField(180)
        w = row['word'][1:]
        if w[0]!=w[1]:
            w=w[::-1]
        assert row['angles']==[144]+[124 if j=='B' else 128 for j in w]
        T = [F.gen()**((180-j)//2) for j in row['angles']]
        E = [F.one()]
        for t in T[1:]:
            E.append(E[-1]*t)
        # Project onto the real and imaginary axes using exact field operations.
        A = (E[1]+E[3])/E[5]
        B = -sum(E[::2])/E[5]
        l = (B-B.conjugate())/(A-A.conjugate())
        b = B-l*A
        assert A*l+b==B
        emb = F.hom([QQbar.zeta(180)])
        lengths = [1,AA(emb(l)),1,AA(emb(l)),1,AA(emb(b)),1]
        turns = list(map(emb,T))
    assert all(x>0 for x in lengths)
    assert all(t.real()>0 and t.imag()>0 and t*t.conjugate()==1 for t in turns)
    assert [i for i,t in enumerate(turns) if t==z**2]==[0]
    assert turns[1]*turns[3]==turns[2]*turns[4]==turns[5]*turns[6]==z**6
    assert turns[1]*turns[2]!=z**6
    if row['word']=='equilateral':
        s = 1
        u = 1
        for t in turns[1:]:
            u *= t
            s += u
        assert s==0
    assert list(map(float,lengths))==row['lengths']
    assert all(abs(float(a)-b) < 1e-14 for t,r in zip(turns,row["turns"],strict=True) for a,b in zip((t.real(),t.imag()),r,strict=True))
    print(row['word'], 'A, nonfixed 1 and 3')


def exceptional():
    q = [156,108,156,96,144,144,96]
    # Keep both hands even though this word has reflection symmetry.
    edges = [(-1,0)] + list(product(range(7),[-1,1]))
    def ends(e):
        j,h=e
        if h==0:
            return 108,108
        return q[(j+(h<0))%7],q[(j+(h>0))%7]
    def crowns(a, prefix=()):
        if len(prefix)==len(a):
            if a[0]+ends(prefix[-1])[1]+ends(prefix[0])[0]==360:
                yield prefix
            return
        for e in edges:
            if not prefix or a[len(prefix)]+ends(prefix[-1])[1]+ends(e)[0]==360:
                yield from crowns(a,prefix+(e,))
    pwords = list(crowns([108]*5))
    qwords = list(crowns(q))
    for w in qwords:
        i = w.index((-1,0))
        j,h = w[(i+1)%7]
        k,g = w[i-1]
        assert h and g
        triple = (((j-h)%7,h),(i,-1),((k+g)%7,g))
        assert not any(t[:3]==triple for t in pwords)
    print('exceptional signed crowns',len(pwords),len(qwords))


def short():
    # Reduce arbitrary sparse sums modulo x^8+x^7-x^5-x^4-x^3+x+1.
    v = [1]
    mod = 17**8+17**7-17**5-17**4-17**3+17+1
    # Evaluating at 17 mod Phi_30(17) is a necessary vanishing test.
    for j in range(29):
        v.append(v[-1]*17%mod)
    out = json.loads((base/'rational-equilateral-heptagons.json').read_text())['short']
    for k in (5,7):
        total = count = 0
        minimal = []
        for tail in combinations(range(1,30),k-1):
            total += 1
            if (1+sum(v[i] for i in tail))%mod:
                continue
            count += 1
            J = [0,*tail]
            if not any(sum(v[i] for i in s)%mod==0 for n in range(2,1+k//2)
                       for s in combinations(J,n)):
                minimal.append(J)
        assert dict(total=total,vanishing=count,minimal=minimal)==out[str(k)]
        print('modular candidates',k,total,count,len(minimal))


if __name__=='__main__':
    data = json.loads((base/'mixed-regular-heptagons.json').read_text())
    assert [r['case'] for r in data['templates']]==list('SAB')
    assert [r['word'] for r in data['drawings']]==['ABBCCBC','ABBCCCB','ABCBBCC','ACBBBCC','equilateral']
    for r in data['templates']+data['drawings']:
        check(r)
    for r in data['drawings']:
        metric(r)
    exceptional()
    short()
