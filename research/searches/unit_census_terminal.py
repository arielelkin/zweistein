"""Recompute native-slot carriers and positive reciprocal crown coverage."""
from pathlib import Path
import zlib,sys,json
from unit_census_contact import target
from unit_census_places import systems
from unit_census import support_low
from multiprocessing import Pool
from collections import Counter
from itertools import product
from base64 import b64decode
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reviews'))
from obtuse_four_oriented import quotient,Vertices,peel,union,NEXT

ROOT=Path(__file__).resolve().parents[1]/'certificates'
V=Vertices('0'*12)

def records():
    for obj in json.loads((ROOT/'unit-star-rank.json').read_text()).values(): yield from obj['quotients']
    yield from json.loads((ROOT/'unit-seven.json').read_text())['quotients']
    yield from json.loads((ROOT/'unit-planes-records.json').read_text())['records']

def check(w):
    f,b=w.split('.')
    return quotient('0'*12,[{'+':1,'-':-1}[i] for i in f],b64decode(b,validate=True))

def sym(n,k):
    return [tuple(k+(a+i*t)%n for i in range(n)) for a,t in product(range(n),(-1,1))]
P,Q=sym(5,0),sym(7,5)
G=[p+q for p in P for q in Q]

@lru_cache(None)
def images(t):
    return [tuple(sorted(g[i] for i in t)) for g in G]

def trie(words):
    T={}
    for w in words:
        R=check(w)
        for t in zip(*(images(s) for s in R)):
            h=T
            for x in sorted(t):
                if None in h: break
                h=h.setdefault(x,{})
            else:
                h[None]=w
    return T

def covered(T,rows):
    if None in T: return True
    return any(covered(T[r],rows) for r in rows.intersection(T))


def native(e,t):
    idx=[tuple(i for i,x in enumerate(t) if x==j) for j in range(max(t)+1)]
    return frozenset(tuple(sorted(r)) for star in e for r in product(*(idx[i] for i in star)))

def canonical(ts):
    a=[0]*12
    for i,j,k in ts:
        a[i]+=1; a[j]+=1; a[k]+=1
    def best(gs):
        w=[tuple(a[i] for i in g) for g in gs]
        b=min(w)
        return [i for i,t in enumerate(w) if t==b]
    # Inverse image action preserving minimal degree words.
    choices=[index(p+q) for p in [P[i] for i in best(P)] for q in [Q[j] for j in best(Q)]]
    return min(tuple(sorted(images(t)[i] for t in ts)) for i in choices)

@lru_cache(None)
def index(g):
    return G.index(tuple(g.index(i) for i in range(12)))

def crowns(ts,d,t):
    mask=V.prune(union(V.eq[t] for t in ts))
    survivors=list(peel(V.crowns(mask)))[-1]
    present={tuple(sorted(x%12 for x in (a,b,NEXT[c]))) for r in survivors for a,b,c,_ in r}
    if not support_low([1]*12, sorted(present),4): return False
    k=len(set(t))
    merged={tuple(sorted(t[i] for i in row)) for row in present}
    return bool(support_low([t.count(i) for i in range(k)],sorted(merged),d))

T=trie(records())

def batch(args):
    d,e,words=args
    s=Counter()
    pending=set()
    seen=set()
    for i in range(0,len(words),12):
        t=tuple(int(j,16) for j in words[i:i+12])
        ts=native(e,t)
        if covered(T,ts):
            s['record']+=1
            continue
        key=canonical(ts)
        if key in seen:
            s['repeat']+=1
            continue
        seen.add(key)
        if crowns(ts,d,t):
            s['pending']+=1
            pending.add(key)
        else:
            s['crowns']+=1
    return s,pending

def code(ts):
    return ' '.join(''.join(format(i,'x') for i in t) for t in ts)

def decode(z):
    return tuple(tuple(int(i,16) for i in t) for t in z.split())

def run(pool,k,d):
    stats,lists=json.loads(zlib.decompress(target(k,d).read_bytes()))
    jobs=[(d,e,t[i:i+1200]) for (n,e),t in zip(systems(k,d),lists,strict=True) for i in range(0,len(t),1200)]
    s=Counter(); out=set()
    for a,b in pool.imap_unordered(batch,jobs):
        s.update(a); out.update(b)
    assert sum(s.values())==stats.get('signed',0)
    data=json.dumps([s,sorted(code(t) for t in out)],sort_keys=True)
    path=ROOT/f'unit-terminal-{k}-{d}.json'
    if '--write' in sys.argv: path.write_text(data+'\n')
    assert data+'\n'==path.read_text()
    print(k,d,len(out),s,flush=True)

if __name__=='__main__':
    with Pool(4) as pool:
        for k in range(5,13):
            for d in (3,4):
                run(pool,k,d)
