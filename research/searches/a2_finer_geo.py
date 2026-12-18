"""Metric closure in the real cyclotomic subfield for no-T designs."""
import a2_acute as old
from a2_finer import scan,it,Counter
from sage.all import AA,QQ,NumberField,QQbar
def grid(h):
    root=2*(QQbar.zeta(2*h).real())
    F=NumberField(root.minpoly(),"z",embedding=root)
    z=F.gen()
    old.F=F
    C=[F.one(),z/2]
    for k in range(2,2*h):C.append(z*C[-1]-C[-2])
    old.dirs=[(C[i],C[(h//2-i)%(2*h)]) for i in range(2*h)]
    assert h%2==0 and old.dirs[h//2]==(0,1)
    old.rays=lambda w:tuple(old.dirs[k%(2*h)] for k in it.accumulate(h-t for t in w))
    old.zonotope.cache_clear()
def parts(p,q,h):
    # Old routines compare gaps and receiver values only.
    a,b=(tuple(x+(12-h) if i in (0,len(w)-1) else x for i,x in enumerate(w)) for w in (p,q))
    return old.partitions(a,b,old.allowed(a,b))
def feasible(h,c):
    grid(h)
    for p,q in scan(h,c,source=False):
        for b in parts(p,q,h):
            c['systems']+=1
            if not old.zonotope(p,b[:4]) or not old.zonotope(q,old.simplify(b[4:])):continue
            c['projected']+=1
            v=old.affine(p,q,b)
            if v is not None:
                c['feasible']+=1
                yield p,q,b,v
def analyze(p,q,b,h,only=False):
    pieces=[(p,tuple(b[:4])+(9,)),(q,tuple(b[4:])+(9,))]
    ends=[(i,k,w[k],l[k-1],l[k]) for i,(w,l) in enumerate(pieces) for k in range(len(w))]
    stars=[(i,k,t,s,u) for i,k,t,l,r in ends for s,u in set(((l,r),(r,l)))]
    def walk(left,x,y):
        if not left:
            if x==y:yield ()
            return
        for i,k,t,u,v in stars:
            if t<=left and u==x:
                for rest in walk(left-t,v,y):yield ((i,k),)+rest
    free=[(i,k) for i,k,t,l,r in ends if not any(walk(2*h-t,r,l))]
    if only:return free
    options={}
    for i,j in it.combinations_with_replacement(range(2),2):
        a,b=pieces[i]
        c,d=pieces[j]
        for rev in (0,1):
            ia=(0,-1)
            ic=ia if rev else ia[::-1]
            u,v=[list(walk(2*h-a[x]-c[y],b[x*2],d[y*2])) for x,y in zip(ia,ic)]
            for f,g in it.product(u,v):
                assert len(f)==len(g)==1
                if sorted([i,j,f[0][0],g[0][0]])!=[0,0,1,1]:return None,None
                options.setdefault((i,j),[]).append((rev,f[0],g[0]))
    assert len(options)==3
    return free,options

def children(b):
    for i,j in it.combinations(sorted(set(b)),2):
        yield tuple(i if y==j else y for y in b)
def refine(h,c):
    seen=set()
    for p,q,b,(v,x) in feasible(h,c):
        todo=[b]
        while todo:
            u=todo.pop()
            if (p,q,u) in seen:continue
            seen.add((p,q,u))
            if not old.zonotope(p,u[:4]) or not old.zonotope(q,old.simplify(u[4:])):continue
            if old.affine(p,q,u) is None:continue
            todo.extend(children(u))
            free=analyze(p,q,u,h,True)
            c['refined']+=1
            if not free:c['survive']+=1
            yield p,q,u,free

def endpoint(p,q,b,h):
    corners=[]
    for i,(w,l) in enumerate(((p,b[:4]+(9,)),(q,b[4:]+(9,)))):
        for hand in (1,-1):
            for k,t in enumerate(w):
                a=(i,hand,(k-(hand==1))%len(w))
                d=(i,hand,(k-(hand==-1))%len(w))
                corners.append((a,t,d,l[a[2]],l[d[2]]))
    def extend(path,total):
        if total==2*h:
            if path[0][3]==path[-1][4]:
                yield tuple((c[2],d[0]) for c,d in zip(path,path[1:]+path[:1]))
            return
        for c in corners:
            if total+c[1]<=2*h and (not path or c[3]==path[-1][4]):
                yield from extend(path+[c],total+c[1])
    stars=list(extend([],0))
    n=0
    while True:
        links=set(it.chain.from_iterable(stars))
        if {c[0] for c in corners}!={x for x,y in links}:return n,False
        new=[s for s in stars if all((y,x) in links for x,y in s)]
        if len(new)==len(stars):return n,True
        stars=new
        n+=1
