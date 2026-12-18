"""One-parameter pending spaces. Test simultaneous closure by Laurent minors."""
from collections import Counter
from itertools import combinations
from sage.all import QQ, CyclotomicField, PolynomialRing, matrix, lcm

from obtuse_three_chain import read
from obtuse_four import ROOT,substitute,extend


def residuals(r):
    result=Counter()
    for path in r['pending']:
        s=ROOT
        for e in path:
            s=extend(s,substitute(s,tuple(int(i,16) for i in e)))
        result[s]+=1
    return result


def minors(words,s):
    free=set(range(12))-set(dict(s))
    assert len(free)<=1
    j=next(iter(free),None)
    M=lcm([r[i] for i,r in s])
    field=CyclotomicField(4*M)
    u=field.gen()
    R=PolynomialRing(field,'z')
    z=R.gen()
    x={i:(M*r[-1]//r[i],-M*r[j]//r[i] if j is not None else 0) for i,r in s}
    if j is not None:x[j]=(0,M)
    rows=[]
    for h,w in enumerate(words):
        for d in (1,-1):
            a=b=0
            edges=[]
            for k,c in enumerate(w):
                if k:
                    p,q=x[5*h+k]
                    a+=d*(M-p)
                    b-=d*q
                edges.append((int(c),a,b))
            lo=min(b for c,a,b in edges)
            rows.append([sum(u**a*z**(b-lo) for c,a,b in edges if c==label)
                         for label in range(3)])
    g=R.zero()
    for v in combinations(rows,3):
        g=g.gcd(matrix(R,v).det())
    return M,g


def arc(M,g,l,h):
    from sage.all import QQbar
    n=8*M*lcm([QQ(l).denominator(),QQ(h).denominator()])
    F=CyclotomicField(n)
    v=F.gen()
    y=PolynomialRing(F,'y').gen()
    A=v**(n*l/(4*M))
    B=v**(n*h/(4*M))
    c=v**(n*(l-h)/(8*M))
    f=g.base_ring().hom([v**(n//(4*M))],F)
    d=g.degree()
    H=sum(f(a)*(A+c*y*B)**j*(1+c*y)**(d-j) for j,a in enumerate(g.list()) if a)
    coeff=H.coefficients()
    ref=coeff[len(coeff)//2].conjugate()
    return all(QQbar(a*ref).real()>0 for a in coeff)


def verify():
    rows=read()
    assert rows[17]['words']==['00112','0001002']
    s,=residuals(rows[17])
    # x_j = (c + u*x_9 + v*x_b)/d for the two-parameter ratio argument.
    forms=[(-2,0,3,3),(1,0,0,3),(0,1,0,1),(1,0,0,3),(1,-1,-1,1),
           (4,0,-3,3),(1,0,0,3),(1,0,0,3),(2,-3,0,3),(0,1,0,1),
           (1,0,0,3),(0,0,1,1)]
    assert set(dict(s))==set(range(12))-{9,11}
    for i,r in s:
        c,u,v,d=forms[i]
        assert all(r[j]*d==r[i]*{i:d,9:-u,11:-v,12:c}.get(j,0) for j in range(13))
    print(17,'two-angle ratio test',sum(residuals(rows[17]).values()))
    for i in [110,113,143,150]:
        r=rows[i]
        assert r['status']=='finished' and r['pending']
        for s,m in sorted(residuals(r).items()):
            assert len(s)>=11
            M,g=minors(r['words'],s)
            assert g
            if g.number_of_terms()==1:
                print(i,m,M,g.degree(),'monomial')
                continue
            assert set(dict(s))==set(range(11))
            l,h={4:(0,QQ(1)/3),8:(QQ(1)/3,1),5:(QQ(1)/5,QQ(1)/2),
                 9:(0,QQ(1)/2)}[M]
            # Necessary bounds from x_i>0 and the open unit interval for x_b.
            assert l==0 or any(a[11]<0 and a[-1]==a[11]*l for j,a in s)
            assert h==1 or any(a[11]>0 and a[-1]==a[11]*h for j,a in s)
            assert arc(M,g,l,h)
            print(i,m,M,g.degree(),l,h,'arc excluded')


if __name__=='__main__':
    verify()
