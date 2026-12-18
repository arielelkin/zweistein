"""Branch on signed star support for strictly obtuse P5/Q7 with four lengths."""
from base64 import b64encode
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import product
from math import gcd
from operator import or_
from pathlib import Path
import json
import sys

from obtuse_four_lift import lift
from mirror_heptagon_reciprocal import requirements
from unrestricted_obtuse import face_data

from unrestricted_obtuse import palettes, count, ANGLES, prune, mixed, find_torus, verify_torus, equation

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'obtuse-four.json'
N = range(12)
NEXT = (1,2,3,4,0,6,7,8,9,10,11,5)
PREV = tuple(NEXT.index(i) for i in N)
ROOT = ((0, (1,1,1,1,1,0,0,0,0,0,0,0,1)), (5,(0,0,0,0,0,1,1,1,1,1,1,1,3)))


def primitive(row):
    d = gcd(*row)
    if not d:
        return ()
    if next(x for x in row if x) < 0:
        d = -d
    return row if d==1 else tuple(x//d for x in row)


def check_box(row):
    # All excesses (angle - 90)/90 belong to (0,1).
    lower, upper = 0, 0
    for a in row[:12]:
        if a>0: upper += a
        if a<0: lower += a
    return lower < row[12] < upper


def substitute(space, indices):
    row = [0]*13
    for i in indices:
        row[i] += 1
    row[12] = 1
    for p,r in space:
        if row[p]:
            a,b = r[p], row[p]
            row = [a*x-b*y for x,y in zip(row,r)]
    return primitive(tuple(row))


def extend(space, row):
    if not row:
        return space
    if not check_box(row):
        return None
    j = next(i for i,v in enumerate(row) if v)
    out = [(j, row)]
    for p,r in space:
        if r[j]:
            a,b = row[j],r[j]
            r = primitive(tuple(a*x-b*y for x,y in zip(r,row)))
            if not check_box(r):
                return None
        out.append((p,r))
    return tuple(sorted(out))


def reflected(words, space):
    fixed = dict(space)
    def same(i,j):
        if i not in fixed or j not in fixed:
            if j in fixed:
                i,j=j,i
            return i in fixed and fixed[i][j]==-fixed[i][i] and sum(map(bool,fixed[i]))==2
        a,b = fixed[i], fixed[j]
        return a[i]==b[j] and all(a[k]==b[k] for k in range(13) if k!=i and k!=j)
    for indices,w in zip(ANGLES,words):
        n = len(w)
        for t in range(n):
            if sum(w[j] != w[(t-j-1)%n] for j in range(n))!=2:
                continue
            if all(same(indices[j],indices[(t-j)%n]) for j in range(n) if j<(t-j)%n):
                return True
    return False


def wedge(corners, i):
    # In a circuit of signed corners, the next sector meets outgoing side i.
    j,h = corners[i]
    p,d = corners[(i-h)%3]
    q,e = corners[(i+h)%3]
    a = p if d*h>0 else PREV[p]
    b = PREV[q] if e*h>0 else q
    def code(k,s):
        return int(k>=5),k-5*(k>=5),s
    return j,code(a,-d*h),code(b,-e*h)


@lru_cache(maxsize=1)
def all_stars():
    # Up to change of starting corner and global reflection.
    unique = {}
    for i in N:
        for j,k,h,t in product(N,N,(1,-1),(1,-1)):
            if min(i,j,k)!=i:
                continue
            z = ((i,1),(j,h),(k,t))
            transitions = tuple(sorted(set(wedge(z,m) for m in range(3))))
            unique[transitions] = tuple(sorted((i,j,k)))
    return sorted(unique.items())


def either(it):
    return reduce(or_,it,0)


class Sweep:
    def __init__(self,words):
        self.words = words
        labels = sum(words,())
        self.eq = defaultdict(int)
        self.wedges = [defaultdict(int) for _ in N]
        self.cross = 0
        out,inc = defaultdict(int),defaultdict(int)
        self.n = 0
        for transitions,eq in all_stars():
            if any(labels[i]!=words[t][j] or labels[PREV[i]]!=words[s][k]
                   for i,(s,k,d),(t,j,e) in transitions):
                continue
            bit = 1 << self.n
            self.n+=1
            self.eq[eq] |= bit
            if eq[0]<5<=eq[-1]:
                self.cross |= bit
            for i,a,b in transitions:
                self.wedges[i][a,b] |= bit
                inc[PREV[i],a] |= bit
                out[i,b] |= bit
        self.alive = (1 << self.n)-1
        self.constraints = sorted({tuple(sorted((out[k],inc[k]))) for k in set(out)|set(inc)})
        self.covers = [either(w.values()) for w in self.wedges]+[self.cross]
        self.counts = Counter()
        self.pending = []
        self.known = {}
        self.masks=[]

    def reduce(self, available):
        """A contact recorded at one endpoint also occurs at the other."""
        while available:
            old = available
            for a,b in self.constraints:
                if not available & a:
                    available &= ~b
                elif not available & b:
                    available &= ~a
            if not all(available & x for x in self.covers):
                return 0
            if available==old:
                break
        return available

    def crowns(self, allowed):
        """Combine surviving transitions cyclically and require reciprocal neighbors."""
        edge = [defaultdict(list) for _ in N]
        for i in N:
            for (a,b),m in self.wedges[i].items():
                if m & allowed:
                    edge[i][a].append(b)
        rings = [[],[]]
        def extend(i, first, path):
            if len(path)==len(slots):
                if path[-1]==first:
                    rings[h].append(path)
                return
            for b in edge[i][path[-1] if path else first]:
                extend(NEXT[i], first, path+(b,))
        for h,slots in enumerate(ANGLES):
            for a in edge[slots[0]]:
                extend(slots[0], a, ())
            if not rings[h]:
                return None
        keep = prune(self.words,rings)[1]
        if any(mixed(0,r) for r in keep[0]):
            return keep

    def solve(self, path, keep):
        sysmat = equation(frozenset(path))

        patterns = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, 1), (1, 1, 1, -1), (1, -1, 1, -1)]
        patterns += [(1,)*6, (1,)*3+(-1,)*3]
        for n in ((4,6) if self.words==SPECIAL else (4,)):
            patterns += [((1,)*(n//2)+(-1,)*(n//2))*2,(1,)*(2*n),(1,)*n+(-1,)*n]
        for hands in patterns:
            partners = find_torus(self.words,sysmat,hands,keep)
            if partners:
                verify_torus(self.words,sysmat,hands,partners)
                return hands,partners
        return try_lift(self.words,path,keep)

    def settle(self,space,path,keep):
        # A periodic alternative can use any implied star, even if a different
        # branch featured that star earlier.
        all_true = frozenset(eq for eq in self.eq if not substitute(space,eq))
        if self.words==SPECIAL and all(not substitute(space,s) for s in SPECIAL_EQ):
            # Closure forces equal B endpoint angles 5 and b.
            if (1,5,11) in all_true and not (1,5,5) in all_true:
                all_true |= {(1,5,5)}
                stronger = equation(all_true)
                all_true = frozenset(eq for eq in self.eq if implied_by(eq,stronger))
                self.counts['closed_chain']+=1
        if any(c<=all_true for c in self.known):
            self.counts['already']+=1
            return True
        full = self.crowns(self.reduce(either(self.eq[z] for z in all_true)))
        assert full
        result=self.solve(all_true,full)
        if result:
            hands,partners=result
            stars=stars_of(hands,partners)
            assert stars<=all_true
            self.known[stars]=encode(hands,partners)
            self.masks.append(either(self.eq[z] for z in stars))
            self.counts[str(len(hands))]+=1
            return True
        if box_conflict(space):
            self.counts['box']+=1
            return True
        if flow_conflict(self.words,keep):
            self.counts['flow']+=1
            return False
        self.pending.append([''.join(format(i,'x') for i in s) for s in path])
        self.counts['pending']+=1
        return True

    def visit(self,space,available,path):
        """For a plane tiling using available stars, cover its angular data.

        A group collects all angle equations equivalent modulo the current
        space. When its child is complete we can forbid this group's stars
        in every later sibling. A quotient need not respect these exclusions.
        """
        self.counts['visit']+=1
        if reflected(self.words,space):
            self.counts['reflection']+=1
            return
        groups = {}
        implied = 0
        for eq,mask in self.eq.items():
            if mask & available:
                row = substitute(space,eq)
                if not row:
                    implied |= mask
                    continue
                if row in groups:
                    groups[row][0] |= mask
                    continue
                child = extend(space,row)
                if child is None:
                    available &= ~mask
                else:
                    groups[row] = [mask,eq,child]
        available = self.reduce(available)
        if not available:
            self.counts['unsupported']+=1
            return
        implied &= available
        targets = [x for x in self.covers if not x & implied]
        if not targets:
            support = self.reduce(implied)
            if support:
                if any(not (m & ~implied) for m in self.masks):
                    self.counts['already']+=1
                    return
                keep = self.crowns(support)
                if keep and self.settle(space,path,keep):
                    return
            targets = [available]
        options = [v for v in groups.values() if v[0] & available]
        x = min(targets,key=lambda x:sum(bool(m&x&available) for m,e,c in options))
        for m,e,c in options:
            if m & x & available:
                self.visit(c,available,path+(e,))
                available &= ~m
                available = self.reduce(available)
                if not available:
                    return

    def run(self):
        if self.words==GIANT:
            # At corner 8, the only alternatives are i78 or i88 for i
            # a pentagon index. Rotate the equilateral P to i=0.
            mask=self.covers[8] & self.reduce(self.alive)
            assert {s for s,m in self.eq.items() if m & mask}=={
                (i,j,8) for i in range(5) for j in (7,8)}
            for eq in ((0,7,8),(0,8,8)):
                self.visit(extend(ROOT,substitute(ROOT,eq)),self.alive,(eq,))
        else:
            self.visit(ROOT,self.alive,())



def cases():
    for words in palettes(4):
        if len(set(sum(words,())))==4:
            n = count(words,0)*count(words,1)
            if n:
                yield n,words


def word_pair(a,b):
    return tuple(tuple(map(int,x)) for x in (a,b))


GIANT=word_pair('00000','0010203')
SPECIAL=word_pair('00112','0222203')
SPECIAL_EQ=((0,9,10),(0,6,7),(0,6,9))


def implied_by(s,sysmat):
    m=equation(frozenset((s,)))
    return m is not None and m.is_subspace(sysmat)


def try_lift(words,path,keep):
    if sum(map(len,keep))>10:
        return None
    seen=set()
    def attempt(rr):
        key=tuple(map(tuple,rr))
        if key in seen or not rr[0] or not rr[1]:return
        seen.add(key)
        result=lift(words,path,rr)
        if result: return result
        for h in range(2):
            for i,r in enumerate(rr[h]):
                smaller=[list(cr) for cr in rr]
                del smaller[h][i]
                kept=prune(words,smaller)[1]
                witness=attempt(kept)
                if witness:return witness
    return attempt(keep)


def box_conflict(space):
    for (p,a),(q,b) in product(space,repeat=2):
        for i in N:
            if a[i] and b[i] and p!=q:
                row=tuple(b[i]*x-a[i]*y for x,y in zip(a,b))
                if not check_box(row): return True
    return False


def flow_conflict(words,keep):
    from sage.all import QQ,matrix
    faces=[(h,r)for h,cr in enumerate(keep) for r in cr]
    if len(faces)>20: return False
    flows=defaultdict(Counter)
    for i,(h,r) in enumerate(faces):
        for j in range(len(r)):
            key=h,tuple(sorted((k,r[k]) for k in ((j-1)%len(r),j,(j+1)%len(r))))
            rev=requirements(words,h,r,j)
            flows[key][i]+=1
            flows[rev][i]-=1
    # Incidence balance with species normalizations.
    rows=[[c[i]for i in range(len(faces))]+[0] for c in flows.values()]
    rows += [[int(h==g) for h,r in faces]+[1] for g in (0,1)]
    for row in matrix(QQ,rows).echelon_form():
        if row[-1]<0 and all(x>=0 for x in row[:-1]): return True
        if row[-1]>0 and all(x<=0 for x in row[:-1]): return True
    return False



def stars_of(hands,partners):
    names=face_data(ANGLES,hands)[1]
    result=set()
    for i,links in enumerate(partners):
        for j,(t,k) in enumerate(links):
            u,v=partners[t][(k+1)%len(partners[t])]
            result.add(tuple(sorted((names[i][j],names[t][(k+1)%len(partners[t])],names[u][(v+1)%len(partners[u])]))))
    return frozenset(result)

def encode(hands,partners):
    code={(t,j):n for n,(t,j) in enumerate((t,j) for t,row in enumerate(partners) for j in range(len(row)))}
    return ''.join('+' if d==1 else '-' for d in hands)+'.'+b64encode(bytes(
        code[tuple(m)] for row in partners for m in row)).decode()


def job(words):
    q=Sweep(words)
    q.run()
    return dict(words=[''.join(map(str,w)) for w in words],counts=dict(q.counts),
                quotients=list(q.known.values()),pending=q.pending)


def aggregate(records):
    counts=Counter()
    rows=[]
    for data in sorted(records,key=lambda d:d['words']):
        assert not data['pending'],data['words']
        counts.update(data['counts'])
        if data['quotients']:
            rows.append([*data['words'],data['quotients']])
    assert len(records)==3275 and len({tuple(d['words']) for d in records})==3275
    return dict(mixed_palettes=len(records),counts=dict(sorted(counts.items())),solutions=rows)


def run():
    from multiprocessing import Pool
    jobs=sorted(cases(),reverse=True)
    assert sum(n for n,w in jobs)==4423026625
    # Longest running palette first, with assignment order independent
    # of the order in which the four workers finish.
    with Pool(4) as pool:
        return aggregate(list(pool.imap_unordered(job,[w for n,w in jobs])))


if __name__=='__main__':
    data=run()
    if '--write' in sys.argv:
        rows=[json.dumps(r,separators=(',',':')) for r in data['solutions']]
        TARGET.write_text('{"mixed_palettes":3275, "counts":'+json.dumps(data['counts'])+
                          ', "solutions":[\n'+',\n'.join(rows)+'\n]}\n')
    assert data==json.loads(TARGET.read_text())
    print(data['counts'],len(data['solutions']),'palettes with quotient records')
