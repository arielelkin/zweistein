"""Exhaustive equality test. See ../lemmas/quotient-rewire.md."""
from itertools import product, permutations
from collections import Counter, defaultdict
from functools import lru_cache

states = range(6)

def act(x, shift):
    return ((x % 3 + shift * (1 if x < 3 else -1)) % 3) + 3*(x//3)

def mirror(x):
    return (x+3)%6

def reverse(x):
    return mirror(act(x,1))


def partitions(n, prefix=()):
    if len(prefix)==n:
        yield prefix
    else:
        for i in range(max(prefix, default=-1)+2):
            yield from partitions(n, prefix+(i,))


def tags():
    """Enumerate equality of directed tags and the complementary mate map."""
    for part in partitions(6):
        labels = range(1+max(part))
        ref = [part[reverse(part.index(i))] for i in labels]
        if any(part[reverse(i)] != ref[part[i]] for i in states):
            continue
        for perm in permutations(labels):
            if any(perm[perm[i]] != i or ref[perm[i]] != perm[ref[i]] for i in labels):
                continue
            if any(part.count(i) != part.count(perm[i]) for i in labels):
                continue
            yield tuple(tuple(part[act(j,-1)]==perm[part[i]] for j in states) for i in states)


def shape(w, ab, pq):
    """Read the octagon starting at either double sector, either way."""
    def expand(v):
        return tuple('ab' if i==0 or (i==3 and ab) else 'ba' if i==3 else 'p' if i%3==1 or pq else 'q' for i in v)
    return min(expand(v[i:]+v[:i]) for v in (w, tuple(map(mirror,w[::-1]))) for i in range(6) if v[i]%3==0)

def rows(sh):
    x,y = Counter(), Counter()
    d=-1
    for s in sh:
        for c in s:
            d=(d+(-1 if c==s[-1] and len(s)==2 else 1))%4
            (x if d%2==0 else y)[c] += 1 if d<2 else -1
    return tuple(tuple(r[c] for c in 'abpq') for r in (x,y))

def words():
    for w in product(states, repeat=6):
        if sum(i%3==0 for i in w)==2:
            yield w

def allowed(tag, w):
    return all(tag[x][y] for x,y in zip(w,w[1:]+w[:1]))


def families(ab,pq):
    """Enumerate all truth assignments of the closure predicates."""
    import z3
    a,b,p,q = xx = z3.Reals('a b p q')
    test=z3.Solver()
    test.add(a>0,b>0,p>0,q>=p,(a==b)==bool(ab),(p==q)==bool(pq))
    allsh=sorted({shape(w,ab,pq) for w in words()})
    cond={s:z3.And(*(sum(x*n for x,n in zip(xx,row))==0 for row in rows(s))) for s in allsh}
    while True:
        t=test.check()
        if t==z3.unsat:
            return
        assert t==z3.sat
        m=test.model()
        yield frozenset(s for s in allsh if z3.is_true(m.eval(cond[s])))
        test.add(z3.Or(*(c!=m.eval(c) for c in cond.values())))


def edge(w,i):
    return w[i], w[(i+1)%6]

def other(e):
    return act(e[1],-1),act(e[0],1)

def prune(ws):
    """Drop words with an unsupported neighboring edge. Rotation invariant."""
    while True:
        es={edge(w,0) for w in ws}
        tmp=[w for w in ws if all(other(edge(w,i)) in es for i in states)]
        if len(tmp)==len(ws):
            return tmp
        ws=tmp
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))

def boxes(n, torus):
    for a in range(1,n+1) if torus else (n,):
        if torus and n%a:
            continue
        b=n//a if torus else n
        for h in range(a) if torus else (0,):
            def index(x,y):
                if not torus and not(0<=x<a and 0<=y<b):
                    return -1
                return ((x-(y//b)*h)%a)*b+y%b
            yield tuple(tuple(index(x+dx,y+dy) for dx,dy in D) for x in range(a) for y in range(b))

@lru_cache(maxsize=2000)

def solve(ws, n, torus):
    if not ws:
        return False
    ws=sorted(ws)
    good=[[0]*len(ws) for _ in states]
    for i in states:
        dic=defaultdict(int)
        for k,w in enumerate(ws):
            dic[edge(w,(i+3)%6)] |= 1<<k
        for k,w in enumerate(ws):
            good[i][k]=dic[other(edge(w,i))]
    def search(dom):
        if all(d.bit_count()==1 for d in dom):
            for j,d in enumerate(dom):
                for i,v in enumerate(box[j]):
                    if v>=0 and not good[i][d.bit_length()-1]&dom[v]:
                        return False
            return [ws[d.bit_length()-1] for d in dom]
        root=min((d.bit_count(),j) for j,d in enumerate(dom) if d.bit_count()>1)[1]
        left=dom[root]
        while left:
            bit=left&-left
            left-=bit
            new=dom[:]
            new[root]=bit
            q=[root]
            while q:
                j=q.pop()
                k=new[j].bit_length()-1
                for i,v in enumerate(box[j]):
                    if v<0:
                        continue
                    prev=new[v]
                    new[v]&=good[i][k]
                    if not new[v]:
                        break
                    if prev!=new[v] and new[v].bit_count()==1:
                        q.append(v)
                else:
                    continue
                break
            else:
                witness=search(new)
                if witness:
                    return witness
        return False
    for box in boxes(n,torus):
        assignment=search([(1<<len(ws))-1]*len(box))
        if assignment:
            for j,word in enumerate(assignment):
                assert word in ws
                for i,v in enumerate(box[j]):
                    if v>=0:
                        assert edge(assignment[v], (i+3)%6) == other(edge(word,i))
            return True
    return False

if __name__=="__main__":
    for ab,pq in product(range(2),repeat=2):
        fs=list(families(ab,pq))
        fam=set.union(*map(set,fs))
        shp={w:shape(w,ab,pq) for w in words()}
        shp={w:s for w,s in shp.items() if s in fam}
        ws={frozenset(prune([w for w in shp if allowed(t,w) and shp[w] in f])) for t in tags() for f in fs}
        cases=set()
        for u in ws:
            keys=sorted({shp[w] for w in u})
            for bits in product(range(2),repeat=len(keys)):
                sub=set(k for b,k in zip(bits,keys) if b)
                cases.add(frozenset(prune([w for w in u if shp[w] in sub])))
        print(ab,pq,len(cases))
        c=Counter()
        for u in sorted(cases,key=lambda u: (len(u),sorted(u))):
            if not u:
                continue
            for n in (1,2,3,4,-3):
                if solve(u,abs(n),n>0)==(n>0):
                    c[n]+=1
                    break
            else:
                c[0]+=1
                print("residue",len(u),sorted(set(shp[w] for w in u)))
        print(c)
        assert c[0]==0
