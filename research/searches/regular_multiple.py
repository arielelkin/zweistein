"""Check the S/A/B/D periodic alternatives for any strictly obtuse heptagon
with a regular pentagon. Include all root placements and both hands.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys

from mirror_heptagon_reciprocal import requirements
from obtuse_four import Sweep, extend, substitute, either, ROOT, N, NEXT
from unrestricted_obtuse import ANGLES, partitions, normalize

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'regular-multiple.json'
P = (0,0,-1)


def project(r):
    # Relabel a neighboring pentagon by rotating and, if necessary, reflecting.
    return r if r[0] else P


def regular():
    # The P angle sum and four excesses equal to 1/5 also fix the fifth.
    space=ROOT
    for i in range(1,5):
        row=tuple(5*(j==i)+(j==12) for j in range(13))
        space=extend(space,row)
    return space


def simple(e):
    return tuple(i if i>=5 else 0 for i in e)


def prune(words, rings):
    while True:
        valid=set()
        for h,cr in enumerate(rings):
            for r in cr:
                for i in range(len(r)):
                    valid.add((h,tuple(sorted((j,r[j]) for j in ((i-1)%len(r),i,(i+1)%len(r))))))
        kept=[[],[]]
        for h,cr in enumerate(rings):
            for r in cr:
                for i in range(len(r)):
                    t,need=requirements(words,h,r,i)
                    if (t,tuple((j,project(z)) for j,z in need)) not in valid:
                        break
                else:
                    kept[h].append(r)
            if not kept[h]:
                return None
        if list(map(len,rings))==list(map(len,kept)):
            return kept
        rings=kept


def carriers(words):
    w=words[1]
    result={}
    for i,d in product(range(7),(-1,1)):
        j=lambda k: 5+(i+d*k)%7
        a=[w[(i+d*k+(d-1)//2)%7] for k in range(7)]
        if not any(a[:3]) and a[3]==a[6]:
            rows=frozenset([(0,0,j(1)),(0,0,j(2)),tuple(sorted((0,j(0),j(3)))),
                            tuple(sorted(j(t) for t in (4,5,6)))])
            result[rows]=(i,d,'D')
        if any(a[::2]):
            continue
        for kind,b,c,pairs in [('S',1,1,((1,2),(3,4),(5,6))),
                               ('A',1,3,((1,3),(2,4),(5,6))),
                               ('B',1,5,((1,5),(2,6),(3,4)))]:
            if a[b]!=a[c]:
                continue
            rows=frozenset([(0,0,j(0))]+[tuple(sorted((0,j(t),j(u)))) for t,u in pairs])
            result[rows]=(i,d,kind)
    return result


class Regular(Sweep):
    def __init__(self,words):
        super().__init__(words)
        # Merge pentagon indices in equations only. Keep full endpoint masks.
        eq=defaultdict(int)
        for e,m in self.eq.items():
            eq[simple(e)] |= m
        self.eq=eq
        # Only the crown search uses these reduced neighbor records.
        edge=[defaultdict(int) for _ in N]
        for i in N:
            for (p,q),m in self.wedges[i].items():
                edge[i][project(p),project(q)] |= m
        self.wedges=edge
        for e,v in carriers(words).items():
            assert all(t in self.eq for t in e)
            self.known[e]=v
            self.masks.append(either(self.eq[t] for t in e))

    @lru_cache(maxsize=256)
    def crowns(self, allowed):
        if not allowed:
            return None
        edge=[defaultdict(list) for _ in N]
        for i in N:
            for (a,b),m in self.wedges[i].items():
                if m & allowed:
                    edge[i][a].append(b)
        rings=[[],[]]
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
        return prune(self.words,rings)

    def settle(self,space,path,keep):
        true=frozenset(e for e in self.eq if not substitute(space,e))
        if any(c<=true for c in self.known):
            self.counts['reuse']+=1
            return True
        raise AssertionError(('uncovered', self.words, path, space, list(map(len,keep))))

    def run(self):
        # Root Q at one actual PPQ vertex. Its adjacent sides are unit.
        e=(0,0,5)
        space=regular()
        self.visit(extend(space,substitute(space,e)),self.alive,(e,))


def jobs(k):
    for s in partitions(6):
        if 1+max(s)!=k:
            continue
        w=s+(0,)
        if w<=normalize(w[::-1]):
            yield ((0,)*5,w)


def example():
    """D with four equal nonunit lengths. Develop all sides over Q(zeta_60)."""
    from sage.all import CyclotomicField, QQbar, AA

    # Face order P0, P1, Q0, Q1. All have positive hand.
    partners=[]
    for i in range(2):
        j=1-i
        partners.append([(i+2,1),(j,1),(j+2,0),(j+2,2),(j,4)])
    for i in range(2):
        j=1-i
        partners.append([(j,2),(i,0),(j,3),(i+2,6),(j+2,4),(j+2,5),(i+2,3)])
    pairs={(i,j):p for i,row in enumerate(partners) for j,p in enumerate(row)}
    F=CyclotomicField(60)
    z=F.gen()
    star=lambda u:u.conjugate()
    cross=lambda u,v:star(u)*v-u*star(v)
    r=(1+z**6+z**-6)/(z**5+z**-5)
    assert r==star(r)
    embed=F.hom([QQbar.zeta(60)])
    assert AA(embed(r))>1
    angles=[[108]*5,[126,144,144,126,120,120,120]]
    lengths=[[F.one()]*5,[F.one()]*3+[r]*4]
    cycles=[]
    todo=set(pairs)
    while todo:
        key=min(todo)
        p=key
        cycle=[]
        while True:
            todo.remove(p)
            t,j=p
            cycle.append((t,j))
            s,k=pairs[p]
            assert pairs[s,k]==p and p!=(s,k)
            assert lengths[s//2][k]==lengths[t//2][j]
            p=s,(k+1)%len(partners[s])
            if p==key:
                break
        assert len(cycle)==3 and sum(angles[t//2][j] for t,j in cycle)==360
        cycles.append(cycle)
    q_corners=Counter(tuple(sorted(j for t,j in cycle if t>=2)) for cycle in cycles)
    assert q_corners==Counter({(1,):2,(2,):2,(0,3):2,(4,5,6):2})
    polys=[]
    for a,l in zip(angles,lengths):
        v=F.zero()
        d=F.one()
        poly=[]
        for j in range(len(a)):
            poly.append(v)
            v+=d*l[j]
            d*=z**((180-a[(j+1)%len(a)])//6)
        assert not v and d==1
        polys.append(poly)
    faces={0:polys[0]}
    for i in range(4):
        poly=faces[i]
        for j,(k,l) in enumerate(partners[i]):
            if k in faces:
                continue
            target=polys[k//2]
            origin=target[(l+1)%len(target)]
            rot=(poly[(j+1)%len(poly)]-poly[j])/(target[l]-origin)
            assert rot*star(rot)==1
            faces[k]=[poly[j]+rot*(u-origin) for u in target]
    offsets=[]
    for (i,j),(k,l) in pairs.items():
        d=faces[k][l]-faces[i][(j+1)%len(faces[i])]
        assert d==faces[k][(l+1)%len(faces[k])]-faces[i][j]
        if d not in offsets:
            offsets.append(d)
    area=sum(cross(poly[j-1],u) for poly in faces.values() for j,u in enumerate(poly))/2
    a,b=next((x,y) for x,y in product(offsets,repeat=2) if cross(x,y)==area)
    assert all(cross(x,b)/area in [F(i) for i in range(-4,5)] and
               cross(a,x)/area in [F(i) for i in range(-4,5)] for x in offsets)
    def xy(x):
        return [float(AA(t)) if t else 0. for t in (embed(x).real(),embed(x).imag())]
    return dict(word="0001111",case="D",angles=angles[1],lengths=[xy(x)[0] for x in lengths[1]],
                basis=[xy(a),xy(b)],faces=[[xy(z) for z in faces[i]] for i in range(4)],
                kinds=[0,0,1,1],hands=[1]*4,partners=partners,cycles=cycles)

def run():
    data=dict(summary={},words={},drawing=example())
    for k in range(1,7):
        total=Counter()
        for w in jobs(k):
            q=Regular(w)
            q.run()
            data["words"][''.join(map(str,w[1]))]=dict(sorted(q.counts.items()))
            total.update(q.counts)
            total["palettes"]+=1
        data["summary"][str(k)]=dict(sorted(total.items()))
        print(k,data["summary"][str(k)],flush=True)
    assert len(data["words"])==117
    return json.loads(json.dumps(data))


if __name__=='__main__':
    data=run()
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
