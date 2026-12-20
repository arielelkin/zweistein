"""Necessary two-endpoint link consistency on whole-edge pentagon tilings."""
import json
from pathlib import Path
from collections import defaultdict
from itertools import product

from pentagon_high_partner import arcs, canon, rev
from pentagon_six_lengths import amount, check, ring_set

cases = [
    ('0011200314', '0055 166 278 399 4488 5577'),
    ('0001203044', '0066 0088 155 177 258 267 3366 3388 4444 999'),
    ('0001203044', '0055 0077 166 188 258 267 3355 3377 4444 999'),
]


def advance(c):
    i,h = c
    return i-i%5+(i+h)%5,h


def readings(t):
    for r in (t, rev(t)):
        for i,(_,d) in enumerate(r):
            if d>0:
                yield r[i:]+r[:i]


def neighbor(pair):
    """Same edge in the frame of the opposite face, normalized to +."""
    a,b = pair
    aa = a[1:]+a[:1]
    bb = b[-1:]+b[:-1]
    if a[1][1] > 0:
        return bb,aa
    def flip(t):
        return rev(t[1:]+t[:1])
    return flip(aa),flip(bb)


def node(t):
    # A two-element reading represents one high ray. The high corner
    # accepts every pair of incoming and outgoing high rays.
    return t[:1] if len(t)==2 else t


def entries(terms):
    """Produce all side records and index by their opposite records."""
    left = defaultdict(list)
    right = defaultdict(list)
    for t in terms:
        for a in set(readings(t)):
            if len(t)>2 or a[:2] in (t,rev(t)):
                left[a[0],a[1]].append((a,t))
            if len(t)>2 or a[-1:]+a[:1] in (t,rev(t)):
                right[a[0],advance(a[-1])].append((a,t))
    data = {}
    for (x,y),aa in left.items():
        for (a,u),(b,v) in product(aa,right[advance(x),y]):
            data[a,b] = (u,v,node(a),node(b))
    return data


def cycles(rows):
    """All records participating in a path through these five layers
    with equal endpoint nodes. Use one bit per possible starting node."""
    if not all(rows):
        return set()
    k = min(range(5),key=lambda j:len(rows[j]))
    layers = rows[k:] + rows[:k]
    root = {x for _,x,y in layers[0]}
    initial = {x:1<<j for j,x in enumerate(root)}
    prefix = [initial]
    for layer in layers[:-1]:
        nxt = defaultdict(int)
        prev = prefix[-1]
        for _,x,y in layer:
            nxt[y] |= prev.get(x,0)
        prefix.append(nxt)
    retained = set()
    suffix = initial
    for layer,reachable in reversed(list(zip(layers,prefix))):
        pending = defaultdict(int)
        for e,x,y in layer:
            hits = reachable.get(x,0) & suffix.get(y,0)
            if hits:
                pending[x] |= hits
                retained.add(e)
        suffix = pending
    return retained


class Filter:
    """Supply the universe of canonical signed links and canonical high
    rays. Each operation takes a subset of their union, self.terms."""

    def __init__(self, links, high):
        links,high = set(links),set(high)
        self.terms = links|high
        data = entries(self.terms)
        self.need = {t:{node(a) for a in readings(t)} for t in links}
        ids = {e:i for i,e in enumerate(data)}
        self.rows = [(ids[neighbor(e)],*d,d[2][0][0]) for e,d in data.items()]
        self.adj = defaultdict(list)
        for i,(_,u,v,_,_,_) in enumerate(self.rows):
            self.adj[u].append((i,v))

    def surviving(self, terms):
        terms = set(terms)
        assert terms<=self.terms
        rows = self.rows
        active = {i for u in terms for i,v in self.adj[u] if v in terms}
        while active:
            layers = [[] for _ in range(10)]
            for i in active:
                j,u,v,x,y,k = rows[i]
                if j in active:
                    layers[k].append((i,x,y))
            kept = cycles(layers[:5])|cycles(layers[5:])
            found = defaultdict(set)
            for i in kept:
                j,u,v,x,y,k = rows[i]
                found[u].add(x)
                found[v].add(y)
            possible = {t for t,seen in found.items() if len(t)==2 or self.need[t]<=seen}
            if len(kept)==len(active) and possible==terms:
                return possible
            active = {i for i in kept if rows[i][1] in possible and rows[i][2] in possible}
            terms = possible
        return set()

    def cut(self, terms, target):
        """For a rejected target return terms initially absent, at least
        one of which is necessary for the target to be present."""
        allowed = set(terms)|{target}
        assert target not in self.surviving(allowed)

        def add(group):
            if not group:
                return
            # An extension that still rules out target is safe to keep.
            if target not in self.surviving(allowed.union(group)):
                allowed.update(group)
            elif len(group)>1:
                k = len(group)//2
                add(group[:k])
                add(group[k:])
        add(sorted(self.terms-allowed, key=lambda t:(len(t),amount(t),t)))
        return self.terms-allowed


def split(terms):
    return {t for t in terms if len(t)>2},{t for t in terms if len(t)==2}


def prune(links,high=()):
    links,high = set(links),set(high)
    return split(Filter(links,high).surviving(links|high))


def totals(s):
    return {tuple(map(int,t)) for t in s.split()}


def projections(cell):
    """Regression test. Every choice of hiding some signed link types
    in the cell behind their individual rays must pass the filter."""
    faces,mate = cell
    labels = [(5*(abs(f)-1) + (k if f>0 else -k)%5, 1 if f>0 else -1)
              for f in faces for k in range(5)]
    unseen = set(range(len(mate)))
    links = set()
    while unseen:
        j = min(unseen)
        t = []
        while j in unseen:
            unseen.remove(j)
            t.append(labels[j])
            k = mate[j]
            j = k-k%5+(k+1)%5
        links.add(canon(tuple(t)))
    rays = {e for t in links for e in arcs(t)}
    f = Filter(links,rays)
    for mask in range(1<<len(links)):
        kept = {t for i,t in enumerate(sorted(links)) if mask>>i & 1}
        high = {e for t in links-kept for e in arcs(t)}
        assert f.surviving(kept|high)==kept|high
    print('cell projections',1<<len(links))


def replay():
    union = set()
    for (w,signature),size in zip(cases,(9,13,13),strict=True):
        universe = ring_set(w,3)|ring_set(w,4)
        links = {t for t in universe if amount(t) in totals(signature)}
        assert len(links)==size and prune(links)==(set(),set())
        if w=='0001203044':
            union.update(links)
        print(w,size,'empty')
    f = Filter(union,())
    retained = f.surviving(union)
    mixed = totals('0055 0088 166 177 258 3366 3377 4444 999')
    assert len(union)==19 and len(retained)==11
    assert {amount(t) for t in retained}==mixed
    assert all(not f.surviving(retained-{t}) for t in retained)
    print('union',len(union),'unique nonempty fixed set',len(retained))
    path = Path(__file__).resolve().parents[1]/'certificates/sparse-tori.json'
    cell = json.loads(path.read_text())['0001203044']
    assert set(check('0001203044',*cell))==totals('0058 167 258 3367 4444 999')
    projections(cell)


if __name__=='__main__':
    replay()
