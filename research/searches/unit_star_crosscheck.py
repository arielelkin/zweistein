"""Cross-check star support via direct signed endpoint records, without a torus solver."""
from base64 import b64decode
from collections import Counter
from functools import lru_cache
from itertools import product, combinations_with_replacement
from sage.all import QQ, matrix, vector
from unit_star_rank import maps, specifications, TARGET
import json

slots = tuple(range(12))
stars = list(combinations_with_replacement(slots,3))
rows = {s:vector(QQ,[s.count(i) for i in slots]) for s in stars}
blocks = (slots[:5],slots[5:])


def step(i,d):
    seq = blocks[i>=5]
    return seq[(seq.index(i)+d)%len(seq)]


def quotient(text):
    hands,blob = text.split('.')
    n = len(hands)
    assert n in (4,6,8) and set(hands)<=set('+-')
    faces = [blocks[int(2*i>=n)] for i in range(n)]
    faces = [f if h=='+' else f[:1]+f[:0:-1] for f,h in zip(faces,hands)]
    fr = [(i,j) for i,f in enumerate(faces) for j in range(len(f))]
    mate = list(b64decode(blob))
    assert len(mate)==len(fr) and all(j!=k and mate[k]==j for j,k in enumerate(mate))
    vertices = {v:{v} for v in fr}
    connected = {0}
    for _ in faces:
        for index,m in enumerate(mate):
            (f,a),(g,b) = fr[index],fr[m]
            if f in connected:
                connected.add(g)
            A,B = (f,a),(g,(b+1)%len(faces[g]))
            union = vertices[A]|vertices[B]
            for t in union:
                vertices[t]=union
    assert len(connected)==len(faces)
    assert all(len(s)==3 for s in vertices.values())
    return frozenset(tuple(sorted(faces[f][i] for f,i in v)) for v in vertices.values())


@lru_cache(None)
def alternatives(t):
    # For every ray between corners i and j, store the reverse ray needed
    # at the far endpoint. Each corner contributes opposite signs on its rays.
    opts = []
    for h in product((-1,1),repeat=3):
        pairs = []
        for u in range(3):
            i,j = t[u-1],t[u]
            a,b = h[u-1],-h[u]
            now = tuple(sorted(((i,a),(j,b))))
            other = tuple(sorted(((step(i,a),-a),(step(j,b),-b))))
            pairs.append((now,other))
        opts.append((h,pairs))
    return opts


@lru_cache(None)
def local(t):
    def bit(i,j):
        return 1 << (12*max(i,j)+min(i,j))
    contributes = 0
    demands = []
    for _,pairs in alternatives(t):
        m = 0
        for ((i,_),(j,_)),((a,_),(b,_)) in pairs:
            contributes |= bit(i,j)
            m |= bit(a,b)
        demands.append(m)
    return contributes,demands


def endpoint(allowed,needed):
    present = 0
    for t in allowed:
        present |= local(t)[0]
    for t in needed:
        if not any(m & present==m for m in local(t)[1]):
            return
    opts = [(t,h,pairs) for t in allowed for h,pairs in alternatives(t)]
    while True:
        rays = {p for _,_,pairs in opts for p,q in pairs}
        keep = [(t,h,pairs) for t,h,pairs in opts if all(q in rays for p,q in pairs)]
        if not set(needed)<={t for t,h,pairs in keep}:
            return
        if len(keep)==len(opts):
            return opts
        opts=keep


def missing_pentagon(opts,needed):
    # For every native P corner, collect ordered transitions between
    # the neighboring signed slots on its preceding and following sides.
    steps=[set() for i in range(5)]
    for t,h,pairs in opts:
        for i,k in enumerate(t):
            if k>=5:
                continue
            j,l=(i-1)%3,(i+1)%3
            a,b=(t[j],h[j]),(t[l],-h[l])
            if h[i]<0:
                a,b=b,a
            steps[k].add((a,(step(*b),-b[1]),t))
    for t in needed:
        for i in set(t):
            if i>=5:
                continue
            edges={(a,b) for a,b,u in steps[i] if u==t}
            for j in range(1,5):
                edges={(a,d) for a,b in edges for c,d,_ in steps[(i+j)%5] if b==c}
            if not any(a==b for a,b in edges):
                return t,i


def run(m,quotients):
    counts = Counter()
    for k,raw in specifications(m):
        A = matrix(QQ,[rows[t] for t in raw])
        assert A.rank()<=6
        # A star lies in the span iff every annihilating functional vanishes.
        dual = A.right_kernel_matrix().transpose()
        data = [tuple(row) for row in dual]
        legal = [t for t in stars if all(a+b+c==0 for a,b,c in zip(*(data[i] for i in t)))]
        for g in maps(k):
            counts['placed']+=1
            remember = lambda t:tuple(sorted((g[t[0]],g[t[1]],g[t[2]])))
            needed = list(map(remember,raw))
            allowed = frozenset(map(remember,legal))
            status=endpoint(allowed,needed)
            if status is None:
                continue
            if any(w<=allowed for w in quotients):
                counts['direct']+=1
                continue
            # Add the pentagon angle sum. The heptagon sum follows.
            B = matrix(QQ,[list(rows[t])+[1] for t in needed]+[[1]*5+[0]*7+[1]])
            bad = False
            for row in B.echelon_form():
                if any(row) and not sum(min(x,0) for x in row[:-1]) < row[-1] < sum(max(x,0) for x in row[:-1]):
                    bad=True
            if any(len(set(t))==3 and max(t)<5 for t in needed):
                bad=True
            if bad:
                counts['box']+=1
            elif missing_pentagon(status,needed):
                counts['pentagon']+=1
            else:
                counts['pending']+=1
                print('pending',needed,flush=True)
    print(m,counts,flush=True)
    return counts['pending']


if __name__=='__main__':
    data = json.loads(TARGET.read_text())
    quotients = [quotient(w) for r in data.values() for w in r['quotients']]
    print('quotients',len(quotients),flush=True)
    assert not sum(run(m,quotients) for m in (6,5,4))
