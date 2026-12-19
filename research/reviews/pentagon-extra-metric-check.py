"""Independent bit-column and exact path-length check, Python 3."""
from itertools import product, permutations
from collections import Counter

alphabet = "UVabcdef"
rows = [("UVabc", "UVdef"), ("UVabc", "UdVef"), ("UaVbc", "UdVef")]
open_rows = [[], ["Ub f", "Vb e", "ae b", "b cf"],
             ["U ad", "V ad"]]


def check(i):
    words = rows[i]
    corners = {w[j-1]+w[j] for w in words for j in range(5)}
    corners |= {s[::-1] for s in corners}
    through = [(w*2)[j:j+5] for c in words for w in (c,c[::-1]) for j in range(5)]
    tests = []
    for tail in product([0,1], repeat=7):
        d = dict(zip(alphabet,(0,)+tail))
        if all(sum(d[w[j-1]]^d[w[j]] for j in range(5)) == 4 for w in words):
            tests.append(d)

    def verify(m,n):
        ok = [d for d in tests if {d[x] for x in m} == {0,1}
              or {d[x] for x in n} == {0,1} or d[m[0]] == d[n[0]]]
        assert 1 <= len(ok) <= 17
        full = (1 << len(ok))-1
        col = {x:sum(d[x]<<j for j,d in enumerate(ok)) for x in alphabet}
        diff = lambda a,b: col[a]^col[b]
        eq = lambda a,b: full^diff(a,b)
        def allowed(a,b):
            x,u,v,y = a[4],a[3],b[1],b[0]
            if col[a[2]] != col[b[2]] or (a[2]==b[2] and u!=v):
                return False
            left,right=eq(x,u),eq(y,v)
            if u==v:
                return not left&right
            if max(left,right)==0:
                return True
            groups = [sorted([diff(u,t) for t in s]) for s in (m,n)]
            if any(j&~k for g in groups for j,k in zip(g,g[1:])):
                return False
            h,l=groups[0][-1],groups[1][-1]
            return not h&l and any(not z&~g for g in [h,l] for z in [left,right])

        vertices=[w for w in through if eq(w[1],w[2])==eq(w[2],w[3])==0]
        paths={(a,b) for a,b in product(vertices,repeat=2) if allowed(a,b)}
        tails=set(vertices)
        for _ in range(20):
            tails={a for a,b in paths if b in tails}
        keep=[(a,b) for a,b in paths if b in tails]
        if not keep:
            return 'short'
        if i!=2 or any(set(a[2]+b[2])!=set('ad') or a[3]!=b[1] for a,b in keep):
            return 'open'
        pairs=[]
        for h,x,y in ['Ucf','Vbe']:
            assert eq(x,h)|eq(y,h)
            possible=[]
            for z,w in corners:
                bits=[eq(h,x),eq(h,y),diff(x,z),diff(y,w),eq(z,w)]
                if sum(t.bit_count() for t in bits)==len(ok) and not any(
                        a&b for a,b in permutations(bits,2)):
                    assert set(z+w) in [set('bc'),set('ef')]
                    possible.append((x+z,y+w))
            pairs.append(possible)
        if not all(pairs):
            return 'half'
        assert set(m+n) in [set("bf"),set("ce")] and col[m]==col[n]
        assert all(eq(x,y) for x,y in corners if x in m+n)
        assert all(set(m+n) in [set(a),set(b)] for ls in pairs for a,b in ls)
        return 'proportional'

    result=Counter()
    for vals in product(range(3),repeat=8):
        m,n=[''.join(a for a,s in zip(alphabet,vals) if s==v) for v in (1,2)]
        if not (m and n and m<n and set(m+n)&set('abc') and set(m+n)&set('def')):
            continue
        cat=verify(m,n)
        result[cat]+=1
        assert (cat=='open')==any({frozenset(m),frozenset(n)}==
             {frozenset(s) for s in opt.split()} for opt in open_rows[i])
    assert sum(result.values())==2846
    print(i+1,result)


for row in range(3):
    check(row)
