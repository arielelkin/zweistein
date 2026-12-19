"""Independent exact replay for dense Cairo contacts."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
from functools import lru_cache
import json
from sage.all import AA, QuadraticField, matrix, vector

K = QuadraticField(3,"w",embedding=AA(3).sqrt())
w = K.gen()
root = Path("research/certificates")

def records(name):
    return json.loads((root/(name+".json")).read_text())["records"]

def arm_patterns():
    for k in (3,4):
        for a,b in product(combinations(range(4),k),repeat=2):
            for c in permutations(b):
                yield tuple(zip(a,c))

def orbit(edges):
    def relabel(i, flip):
        return 3-i if flip else i
    return min(tuple(sorted((relabel(j,y),relabel(i,x)) if swap else
                            (relabel(i,x),relabel(j,y)) for i,j in edges))
               for x,y,swap in product((False,True),repeat=3))

def words(edges):
    rows = matrix(K,[[0,1,-1,-w,0,0,0,0], [0,0,0,0,0,1,-1,-w]])
    rows[0,0] = rows[1,4] = w
    for i,j in edges:
        row = [0]*8
        row[i] = 1
        row[4+j] = -1
        rows = rows.stack(matrix(K,[row]))
    arms = rows.right_kernel().basis_matrix().transpose()
    return arms.stack(matrix(K,[w*arms[i+2]+arms[i+3]-2*arms[i] for i in (0,4)]))

def sums(L):
    events = [set() for _ in range(10)]
    for i,j in product(range(8),repeat=2):
        if L[i^1] == L[j^1]:
            events[i].add(tuple(L[i]+L[j]))
    events[8].add(tuple(L[8]))
    events[9].add(tuple(L[9]))
    return events

def corner_test(L):
    E = sums(L)
    joins = [[bool(E[i]&E[j]) or i<8 and j<8 and L[i]==L[j]
              for j in range(10)] for i in range(10)]
    corners = [(s+i,s+j) for s in (0,4) for i,j in ((1,2),)]
    corners += [(8,0),(3,8),(9,4),(7,9)]
    hands = corners + [(j,i) for i,j in corners]
    return all(any(joins[b][c] and joins[d][e] and joins[f][a]
                   for c,d in hands for e,f in hands) for a,b in corners)

def exceptional(W):
    L = list(W.rows())
    E = sorted(set.union(*sums(L)))
    d = W.ncols()
    assert d <= 3
    lines = set()
    for a,b in combinations(E,2):
        delta = vector(K,a)-vector(K,b)
        if delta:
            lines.add(tuple(delta/next(x for x in delta if x)))
    spaces = []
    for form in sorted(lines):
        B = W*matrix(K,[form]).right_kernel().basis_matrix().transpose()
        if B[0] != 0:
            spaces.append(B)
    if d == 3:
        rays = set()
        normals = list(map(lambda f: vector(K,f),sorted(lines)))
        for left,right in combinations(normals,2):
            ray = left.cross_product(right)
            scale = W[0]*ray
            if scale:
                rays.add(tuple(ray/scale))
        spaces.extend(matrix(K,[W*vector(K,r)]).transpose() for r in sorted(rays))
    return spaces

def samples(L):
    a = L[0]
    assert a
    if len(a)==1:
        q = vector(K,[1/a[0]])
        if all(z*q>0 for z in L):
            yield q
        return
    assert len(a)==2
    o = vector(K,[1/a[0],0] if a[0] else [0,1/a[1]])
    d = vector(K,[-a[1],a[0]])
    forms = L+[x-y for x,y in combinations(L[:8],2)]
    cuts = sorted({-(f*o)/(f*d) for f in forms if f*d})
    assert cuts
    for x,y in zip([cuts[0]-2]+cuts,cuts+[cuts[-1]+2]):
        q = o+(x+y)*d/2
        if all(z*q>0 for z in L):
            yield q

def carriers():
    allowed = {("orbit0",11),("orbit0",23),("orbit2",23),("orbit7",12),
               ("orbit6",142),("orbit6",239),("separated",46),("separated",49)}
    for family in ("two-cross","remaining-eighteen"):
        for r in records(f"partial-contact-cairo-{family}-residual-colors"):
            tag = (r["pattern"],r["flat_id"])
            if tag in allowed and not r["source_order_chamber_id"]:
                X = matrix(K,r["arm_forms"]+r["e_forms"])
                yield tag,X.left_kernel().basis_matrix()
    # The first parameter rows in these records may be re-expressed below
    # by comparing column spaces directly, without choosing a parameterization.

def carrier_match(B, known):
    for x,y,swap in product((False,True),repeat=3):
        a,b = list(range(4)),list(range(4,8))
        if x:
            a.reverse()
        if y:
            b.reverse()
        Y = B.matrix_from_rows(b+a+[9,8] if swap else a+b+[8,9])
        for tag,X in known:
            if (X*Y).is_zero():
                return tag

def boundary_words(L,q):
    E = sums(L)
    options = []
    for i in range(10):
        choices = {(tuple(L[i]),)}
        if i < 8:
            for j in range(8):
                if E[i]&E[j] and (L[i]-L[j])*q>0:
                    m = tuple(L[j])
                    n = tuple(L[i]-L[j])
                    choices.add((m,n) if i%2==0 else (n,m))
        else:
            for j,k in product(range(8),repeat=2):
                if L[j^1]==L[k^1] and L[j]+L[k]==L[i]:
                    choices.add((tuple(L[j]),tuple(L[k])))
        options.append(choices)
    output = set()
    for i in (0,4):
        turns = (120,90,120,90,120)
        for word in product(*options[i:i+4],options[8+i//4]):
            face = tuple((a if j==0 else 180,p)
                         for a,parts in zip(turns,word) for j,p in enumerate(parts))
            reflected = tuple((face[-j%len(face)][0],face[(-j-1)%len(face)][1])
                              for j in range(len(face)))
            output.update((face,reflected))
    return sorted(output)

def no_ring(faces):
    start, nxt, prev, angle, lengths = [], {}, {}, {}, {}
    for face in faces:
        seq = list(range(len(angle),len(angle)+len(face)))
        start.append(seq)
        for d,(a,l) in zip(seq,face):
            angle[d],lengths[d] = a,l
        nxt.update(zip(seq,seq[1:]+seq[:1]))
        prev.update(zip(seq,seq[-1:]+seq[:-1]))
    groups = defaultdict(list)
    for d in angle:
        groups[lengths[d]].append(d)
    mates = {d:{m for m in groups[lengths[d]]
                if (angle[d]==120)==(angle[nxt[m]]==120)
                and (angle[m]==120)==(angle[nxt[d]]==120)
                and angle[d]+angle[nxt[m]] <= 270
                and angle[m]+angle[nxt[d]] <= 270} for d in angle}

    active = start
    while active:
        alive = [f for f in active if all(mates[d] for d in f)]
        if len(alive) != len(active):
            dead = {d for f in active if f not in alive for d in f}
            mates = {d: (m-dead if d not in dead else set()) for d,m in mates.items()}
            active = alive
            continue

        @lru_cache(maxsize=None)
        def fan(neighbor,remaining):
            if remaining == 0:
                return {prev[neighbor]}
            if remaining < 0:
                return set()
            return {target for mate in mates[prev[neighbor]]
                    for target in fan(mate,remaining-angle[mate])}

        def transition(q,d):
            remaining = 360-angle[q]-angle[d]
            if remaining <= 0:
                return set()
            return fan(q,remaining) & mates[d]

        supports = {d:set() for d in angle}
        next_active = []
        for face in active:
            seed = min(face,key=lambda d:len(mates[d]))
            k = face.index(seed)
            cycle = face[k+1:]+face[:k+1]
            for first in mates[seed]:
                chain = [{first}]
                for d in cycle:
                    chain.append({m for p in chain[-1] for m in transition(p,d)})
                    if not chain[-1]:
                        break
                if len(chain)!=len(cycle)+1 or first not in chain[-1]:
                    continue
                last = {first}
                for d,entry in zip(reversed(cycle),reversed(chain[:-1])):
                    supports[d].update(last)
                    last = {p for p in entry if transition(p,d)&last}
            if supports[seed]:
                next_active.append(face)
        revised = {d:{m for m in S if d in supports[m]} for d,S in supports.items()}
        if mates==revised:
            return not next_active
        mates = revised
        active = next_active
    return True

def main():
    source = {tuple(map(tuple,r["cross_block_matches"])):r for r in
              records("partial-contact-cairo-generic-repeated-patterns")
              if r["internal_types"]==["D","D"] and len(r["cross_block_matches"])>=3}
    assert set(source)==set(arm_patterns())
    previous = set()
    cones = list(carriers())
    counter = Counter()
    retained = set()
    for edges in arm_patterns():
        row = source[edges]
        W = words(edges)
        arm_count = 8-len(edges)
        if len(set(map(tuple,W.rows()[:8]))) < arm_count:
            assert row["status"]=="forced-extra-arm-equality"
            continue
        X = matrix(K,row["arm_forms"]+row["e_forms"])
        assert W.rank()==X.rank()==W.augment(X).rank()
        if row["status"]!="generic-beta-obstruction":
            assert row["status"]=="generic-periodic-survivor"
            continue
        tag = orbit(edges)
        if tag in previous or len(tag)==4 and tag==tuple((i,i) for i in range(4)):
            continue
        previous.add(tag)
        print("checking",row["pattern_id"],flush=True)
        for B in exceptional(W):
            L = list(B.rows())
            if len(set(map(tuple,L[:8]))) != arm_count or not corner_test(L):
                continue
            Q = list(samples(L))
            if not Q:
                continue
            retained.add((tag,tuple(B.transpose().echelon_form().list())))
            match = carrier_match(B,cones)
            if match:
                counter["periodic"] += 1
                continue
            for q in Q:
                assert no_ring(boundary_words(L,q)), (edges,B,q)
                counter["excluded chamber"] += 1
    certificate = set()
    by_id = {r["pattern_id"]:key for key,r in source.items()}
    for index,_,rows in json.loads((root/"cairo-dense.json").read_text()):
        B = matrix(K,rows)
        e = by_id[index]
        # The producer representatives can be compared after confirming
        # both enumerations keep the same representative order.
        certificate.add((orbit(e),tuple(B.transpose().echelon_form().list())))
    assert certificate == retained
    print(len(previous),"orbits",len(retained),"surviving spaces",counter)

if __name__=="__main__":
    main()
