"""Cross-check the universal five-or-more length cover without searching for tori."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ, matrix, stirling_number2

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'searches'))
from unrestricted_obtuse import palettes, TARGET

NAMES = ('01234', '56789ab')


def palette_check():
    """Independently verify completeness by weighted orbit sizes."""
    weights = Counter()
    seen = set()
    def moves(w):
        return [v[i:]+v[:i] for v in (w,w[::-1]) for i in range(len(w))]
    for a,b in palettes(5):
        assert len(a)==5 and len(b)==7 and set(a)&set(b)
        images = set()
        for u,v in product(moves(a),moves(b)):
            d = {}
            images.add(tuple(d.setdefault(k,len(d)) for k in u+v))
        assert min(images) == a+b and a+b not in seen
        seen.add(a+b)
        weights[len(set(a+b))] += len(images)
        yield tuple(''.join(format(k,'x') for k in w) for w in (a,b))
    for k in range(5,12):
        apart = sum(stirling_number2(5,j)*stirling_number2(7,k-j)
                    for j in range(1,6) if 1 <= k-j <= 7)
        assert weights[k] == stirling_number2(12,k) - apart


@lru_cache(maxsize=8192)
def system(stars):
    names = ''.join(NAMES)
    rows = [[s.count(c) for c in names]+[total] for s,total in
            [(NAMES[0],540),(NAMES[1],900)]+[(s,360) for s in sorted(stars)]]
    m = matrix(QQ,rows).echelon_form()
    if 12 in m.pivots():
        return None
    if any(row[:-1].hamming_weight()==1 and not 90 < row[-1] < 180 for row in m):
        return None
    return m


def quotient(row):
    """Union endpoints directly. Verify both involution and all links."""
    sysmat = system(frozenset(row['stars']))
    hands = row['hands']
    n = len(hands)
    assert n in (4,6,8) and set(hands) <= {1,-1}
    words, corners = {}, {}
    for i,hand in enumerate(hands):
        t = i//(n//2)
        w, names = row['words'][t], NAMES[t]
        for j in range(len(w)):
            words[i,j] = w[j if hand==1 else -1-j]
            corners[i,j] = names[j*hand]
    parent = {p:p for p in words}
    def root(p):
        while parent[p] != p:
            p = parent[p]
        return p
    adjacent = defaultdict(set)
    for i,j in words:
        t,u = row['partners'][i][j]
        assert (i,j)!=(t,u) and row['partners'][t][u]==[i,j] and words[i,j]==words[t,u]
        adjacent[i].add(t)
        parent[root((i,j))] = root((t,(u+1)%len(NAMES[t//(n//2)])))
    connected = {0}
    for _ in range(n):
        connected |= set().union(*(adjacent[i] for i in connected))
    assert len(connected)==n
    stars = defaultdict(str)
    for p,c in corners.items():
        stars[root(p)] += c
    assert all(len(s)==3 for s in stars.values())
    assert sysmat.stack(system(frozenset(stars.values()))).rank()==sysmat.rank()
    return sysmat


def chains(words, h, mixed_only):
    """Build the actual exposed side labels at each corner of an indexed crown."""
    def assemble(i, head, first, last):
        if i==len(words[h]):
            if first==last and (not mixed_only or any(t!=h for t,j,s in head)):
                yield head
            return
        for t,w in enumerate(words):
            for j,label in enumerate(w):
                if words[h][i]!=label:
                    continue
                for s in (-1,1):
                    left, right = w[(j-s)%len(w)], w[(j+s)%len(w)]
                    if not i or last==left:
                        yield from assemble(i+1,head+((t,j,s),),first if i else left,right)
    yield from assemble(0,(),None,None)


def offered(h, r, i):
    return h, i, r[i], r[i-1], r[(i+1)%len(r)]


def required(h, r, i):
    t,j,s = r[i]
    sides = {}
    for delta in (-1,1):
        p,k,d = r[(i+delta)%len(r)]
        sides[delta*s] = p,(k-delta*d)%len(NAMES[p]),-s*d
    return t,j,(h,i,s),sides[-1],sides[1]


def reduce_crowns(crowns):
    while crowns:
        available = {offered(h,r,i) for h,r in crowns for i in range(len(r))}
        keep = [(h,r) for h,r in crowns if all(required(h,r,i) in available for i in range(len(r)))]
        if len(keep)==len(crowns):
            break
        crowns = keep
    return crowns


def equations(h, r):
    eqs = set()
    for i,angle in enumerate(NAMES[h]):
        p,k,d = r[i-1]
        q,j,s = r[i]
        end = NAMES[p][(k+int(d>0))%len(NAMES[p])]
        start = NAMES[q][(j+int(s<0))%len(NAMES[q])]
        eqs.add(''.join(sorted((angle,end,start))))
    return frozenset(eqs)


def cover(words, alternatives, tally):
    for h in (0,1):
        if next(chains(words,h,True),None) is None:
            return
    all_crowns = reduce_crowns([(h,r) for h in (0,1) for r in chains(words,h,False)])
    eqs = {c:equations(*c) for c in all_crowns}
    def cross(c):
        return any(t!=c[0] for t,j,s in c[1])

    @lru_cache(maxsize=None)
    def visit(stars):
        m = system(stars)
        if m is None or any(m.stack(q).rank()==m.rank() for q in alternatives):
            return
        # Try all possible fixed vertices of an angle reflection.
        for w,names in zip(words,NAMES):
            n = len(w)
            for i in range(n):
                if sum(w[(i+j)%n]!=w[(i-1-j)%n] for j in range(n//2))!=1:
                    continue
                constraints = [[int(c==names[(i+j)%n])-int(c==names[(i-j)%n])
                                for c in ''.join(NAMES)]+[0] for j in range(1,1+n//2)]
                if m.stack(matrix(QQ,constraints)).rank()==m.rank():
                    return
        compatible = reduce_crowns([c for c in all_crowns if system(stars|eqs[c]) is not None])
        if not any(map(cross,compatible)):
            return
        implied = [c for c in compatible if system(stars|eqs[c]).rank()==m.rank()]
        assert not any(map(cross,reduce_crowns(implied))), (words,stars)
        for c in set(compatible)-set(implied):
            visit(stars|eqs[c])

    support = defaultdict(list)
    for h,r in all_crowns:
        if h==1:
            for i in range(7):
                support[offered(h,r,i)].append((h,r))
    for h,r in all_crowns:
        if h==0 and cross((h,r)):
            i = next(i for i,(t,j,s) in enumerate(r) if t==1)
            for c in support[required(h,r,i)]:
                tally['adjacent'] += 1
                visit(eqs[h,r]|eqs[c])


if __name__ == '__main__':
    data = json.loads(TARGET.read_text())
    certificates = defaultdict(list)
    for row in data['quotients']:
        certificates[tuple(row['words'])].append(quotient(row))
    print(len(data['quotients']), 'flat quotient checks passed', flush=True)
    counts = Counter()
    for words in palette_check():
        counts['patterns'] += 1
        cover(words,certificates.pop(words,[]),counts)
    assert not certificates
    for key,source in [('patterns','palettes'),('adjacent','adjacent')]:
        assert counts[key]==sum(v.get(source,0) for v in data['counts'].values())
    print(dict(counts))
