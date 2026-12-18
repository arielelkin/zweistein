"""One-parameter shape check on rank ten projected systems."""
from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter
from fractions import Fraction


def pairs(A):
    u=tuple((a,b) for a,b,n in A)
    labels=tuple(i for i,(_,_,n) in enumerate(A) for _ in range(n))
    if len(u)==12:
        ps=combinations(labels,5)
    else:
        ps=sorted(set(combinations(labels,5)))
    for p in ps:
        T=sum(u[i][0] for i in p)
        H=sum(u[i][1] for i in p)
        if T:
            s=1 if T>0 else -1
            g=[(-a*s,(T*b-H*a)*s) for a,b in u]
            D=abs(T)
        elif H:
            s=1 if H>0 else -1
            g=[(-b*s,a*abs(H)) for a,b in u]
            D=abs(H)
        else:
            continue
        lo,ld,hi,hd=-1,0,1,0
        for a,b in g:
            if b>0:
                if (-D-2*a)*ld>lo*(2*b):
                    lo,ld=-D-2*a,2*b
                if (D-a)*hd<hi*b:
                    hi,hd=D-a,b
            elif b<0:
                if (a-D)*ld>lo*(-b):
                    lo,ld=a-D,-b
                if (D+2*a)*hd<hi*(-2*b):
                    hi,hd=D+2*a,-2*b
            elif not -D<2*a<2*D:
                break
            if ld*hd and lo*hd>=hi*ld:
                break
        else:
            # Regular pentagon if its five angles are forced rational.
            if not any(g[i][1] for i in p):
                continue
            if len(set(p)) not in (3,5) or any(p.count(i)>2 for i in p):
                continue
            yield p,g,D,Fraction(lo,ld),Fraction(hi,hd)


def split(p,g,D,lo,hi):
    cuts={lo,hi}
    for i,j in combinations(p,2):
        a,b=g[i]
        c,d=g[j]
        if b!=d:
            t=Fraction(c-a,b-d)
            if lo<t<hi:
                cuts.add(t)
    cuts=sorted(cuts)
    for x,y in zip(cuts,cuts[1:]):
        z=x+y
        a,b,c,d,e=sorted(p,key=lambda j:2*g[j][0]*z.denominator+g[j][1]*z.numerator)
        if (a==b)!=(c==d) or (b==c)!=(d==e):
            continue
        for i,j,k,l in ((d,c,b,a),(c,b,e,d)):
            if i==j:
                continue
            h,m=[r-s-t+v for r,s,t,v in zip(g[i],g[j],g[k],g[l])]
            if m>0:
                x=max(x,Fraction(-h,m))
            elif m<0:
                y=min(y,Fraction(-h,m))
            elif h<=0:
                break
        else:
            if x<y:
                yield (a,d,c,b,e),x,y


# Headings in 60 degree units. Absolute error bound 10^-12.
S=10**14
PI=314159265358979


@lru_cache(maxsize=131072)
def trig(h):
    j,r=divmod(2*h+3*S//2,3*S)
    x=((2*r-3*S)*PI)//(12*S)
    z=(x*x)//S
    c,s=S,x
    a,b=S,x
    for i in range(2,18,2):
        a=(-a*z)//(S*i*(i-1))
        b=(-b*z)//(S*i*(i+1))
        c+=a
        s+=b
    return ((c,s),(-s,c),(-c,-s),(s,-c))[j%4]


def frame(seq,g,D):
    a=b=0
    forms=[]
    for i in seq[1:]:
        c,d=g[i]
        a+=D-c
        b-=d
        forms.append((a,b))
    return forms


def point(f,D,t):
    p,q=t.numerator,t.denominator
    x=S
    y=0
    for a,b in f:
        c,s=trig(((a*q+b*p)*S)//(D*q))
        x+=c
        y+=s
    return x,y


def intervals(P,g,D,l,h,depth=28):
    f=frame(P,g,D)
    # linear interpolation error <= 1/7 * sum (delta heading in 60 units)^2
    var=sum(b*b for a,b in f)
    w=h-l
    err=1+(S*var*w.numerator**2)//(7*D*D*w.denominator**2)
    def visit(a,b,x,y,e,d):
        for p,q in zip(x,y):
            if min(p,q)>e+1000 or max(p,q)<-e-1000:
                return
        if not d:
            yield a,b
            return
        u=(a+b)/2
        z=point(f,D,u)
        yield from visit(a,u,x,z,(e+3)//4,d-1)
        yield from visit(u,b,z,y,(e+3)//4,d-1)
    yield from visit(l,h,point(f,D,l),point(f,D,h),err,depth)


@lru_cache(maxsize=512)
def arrangements(sig):
    seq=[i for i,n in enumerate(sig) for j in range(n)]
    return [s for s in sorted(set(permutations(seq))) if all(s<=t[i:]+t[:i] for t in (s,s[::-1]) for i in range(7))]


def tail(A,P):
    vals=[(n-P.count(i),i) for i,(_,_,n) in enumerate(A) if n>P.count(i)]
    ns,ids=zip(*sorted(vals))
    for q in arrangements(ns):
        yield tuple(ids[i] for i in q)



def assess(source):
    groups=[]
    c=Counter()
    for A in source:
        for p,g,D,x,y in pairs(A):
            c['pair']+=1
            for P,l,h in split(p,g,D,x,y):
                kind=len(set(P))
                c[f'order_{kind}']+=1
                for a,b in intervals(P,g,D,l,h):
                    c[f'P_{kind}']+=1
                    keep=[]
                    for Q in tail(A,P):
                        c['Q']+=1
                        if list(intervals(Q,g,D,a,b,0)):
                            keep.append(Q)
                    if keep:
                        c['cases']+=len(keep)
                        groups.append([A,g,D,P,str(a),str(b),keep])
    print('shape',len(source),dict(c),flush=True)
    return dict(c),groups
