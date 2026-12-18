"""Finite stars and two-by-two exchanges for an adjacent length repeat."""
import itertools as it
import z3 as z
from collections import Counter


# labels x,x,y,w,z. Angles a,b,c,d,e. Dart (corner,incoming,outgoing,far angle of incoming).
labels = (0,1,2,3,0)  # outgoing from each corner
def darts():
    for i in range(5):
        for j in (1,-1):
            yield i,labels[(i+(j-1)//2)%5],labels[(i+(-j-1)//2)%5],(i+j)%5

D=list(darts())
def patterns():
    """Each requirement is a tuple of angle tests, with a bound on a sum of slot weights."""
    for i,x,y,far in D:
        for j,u,v,end in D:
            if x==u:
                yield 'flat', ((i,j),), (i,j), 0
            if y!=v: continue
            for k,left,right,far_k in D:
                if right!=u: continue
                star=tuple(sorted((i,j,k)))
                if x==left:
                    yield 'full', (star,), star, -3
                else:
                    # mismatched ray i-k; k's incoming left, i's incoming x
                    # each reaches a T with the same opposite numerical label as on the other bank
                    for a,b in it.product(range(5), repeat=2):
                        if not any(l==left and c==a for c,l,_,__ in D): continue
                        if not any(l==x and c==b for c,l,_,__ in D): continue
                        tests=(star,tuple(sorted((far,a))),tuple(sorted((far_k,b))))
                        yield 'swap', tests, tuple(sorted(star*2+(far,a,far_k,b))), 6

def main():
    rows=sorted(set(patterns()))
    print('profiles',Counter(r[0] for r in rows))
    angles=z.Reals('a b c d e')
    S=z.Solver()
    for i,a in enumerate(angles): S.add(0<a,a<180,a+angles[i-1]!=180)
    S.add(sum(angles)==540)
    active=[]
    for kind,tests,slots,bound in rows:
        active.append(z.And([sum(angles[i] for i in t)==(360 if len(t)==3 else 180) for t in tests]))
    weights=[w for w in it.product(range(-3,2),repeat=5) if sum(w)==0]
    print('weights',len(weights))
    for w in weights:
        bad=[a for a,(_,__,slots,bound) in zip(active,rows) if sum(w[i] for i in slots)>bound]
        S.add(z.Or(bad))
    for special in [(120,120,90,120,90),(120,90,120,90,120)]:
        S.add(z.Or([x!=q for x,q in zip(angles,special)]))
    profiles=[]
    while True:
        status=S.check()
        if status==z.unsat: break
        assert status==z.sat
        m=S.model()
        word=[str(m.eval(a)) for a in angles]
        indices=[i for i,a in enumerate(active) if z.is_true(m.eval(a))]
        profiles.append(word)
        print(word,Counter(rows[i][0] for i in indices))
        S.add(z.Not(z.And([active[i] for i in indices])))
    print('outside the two Cairo words',len(profiles))
    assert not profiles
if __name__=='__main__': main()
