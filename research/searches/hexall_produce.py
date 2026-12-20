"""Produce hexall certificates. Only the independent verifier decides the result."""
import json
from collections import defaultdict
from itertools import combinations, permutations

import z3

dirs = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))



def rotations(w):
    return [v[i:] + v[:i] for i in range(len(w)) for v in (w, w[::-1])]


def rn(w):
    d = {}
    return tuple((d.setdefault(i, len(d)) for i in w))


def singles(w=()):
    if len(w) == 6:
        if w == min(map(rn, rotations(w))):
            yield w
        return
    for v in range(max(w, default=-1) + 2):
        yield from singles(w + (v,))


# Normalize each cyclic word and enumerate partial injections of shared values.
def words(m):
    allw = sorted(singles(), key=lambda w: (max(w), w))
    for j, u in enumerate(allw):
        a = max(u) + 1
        if a * 2 < m:
            continue
        autom = [{x: y for x, y in zip(s, u)} for s in rotations(u) if rn(s) == u]
        for v in allw[:j + 1]:
            b = max(v) + 1
            if a + b < m:
                continue
            seen = set()
            for k in range(1, a + b - m + 1):
                for ss in combinations(range(b), k):
                    for pp in permutations(range(a), k):
                        d = dict(zip(ss, pp))
                        t = rn(u + tuple((d.get(x, 6 + x) for x in v)))[6:]
                        if t in seen:
                            continue
                        for r in rotations(t):
                            for f in autom:
                                seen.add(rn(u + tuple((f.get(x, x) for x in r)))[6:])
                        if u == v:
                            for r in rotations(t):
                                if rn(r) == u:
                                    for s in rotations(u):
                                        seen.add(rn(r + s)[6:])
                        yield (u + t)


def sh(i, h):
    return i - i % 6 + (i + h) % 6


def edges(t):
    return [tuple(sorted(((i, h), (j, -g)))) for (i, h), (j, g) in zip(t, t[1:] + t[:1])]


def opp(e):
    return tuple(sorted(((sh(i, h), -h) for i, h in e)))


def side(p):
    i, h = p
    return i if h == 1 else sh(i, -1)


def links(w):
    adj = defaultdict(list)
    for i, x in enumerate(w):
        y = w[sh(i, -1)]
        adj[y].append((i, 1, x))
        adj[x].append((i, -1, y))
    links = set()
    for x in adj:
        for i, h, y in adj[x]:
            for j, g, z in adj[y]:
                for k, f, t in adj[z]:
                    if x == t:
                        s = ((i, h), (j, g), (k, f))
                        links.add(min((r[p:] + r[:p] for r in (s, tuple(((u, -d) for u, d in s[::-1]))) for p in range(3))))
    return sorted(links)


def filter1(w):
    ll = {t: edges(t) for t in links(w)}
    while 1:
        mates = defaultdict(set)
        for ee in ll.values():
            for e in ee:
                i, j = map(side, e)
                mates[i].add(j)
                mates[j].add(i)
        if len(mates) < 12:
            return 'cover'
        a = {opp(e) for ee in ll.values() for e in ee}
        rr = {t: ee for t, ee in ll.items() if all((e in a for e in ee))}
        if rr == ll:
            return sorted(ll)
        ll = rr


def amount(t):
    return tuple(sorted((i for i, d in t)))


def model(w, links):
    s = z3.Solver()
    m = z3.Real('q')
    s.add(m > 0)
    a = z3.Reals(' '.join(('a%d' % i for i in range(12))))
    s.add(sum(a[:6]) == 0, sum(a[6:]) == 0)
    for i in range(12):
        if w[sh(i, 3)] == w[i]:
            s.add(sum((a[sh(i, t)] for t in (1, 2, 3))) != 0)
    d = defaultdict(list)
    b = defaultdict(list)
    var = {}
    wt = {}
    for j, wc in enumerate(links):
        v = z3.Real('w%d' % j)
        var[wc] = v
        u = amount(wc)
        wt.setdefault(u, []).append(v)
        s.add(v >= 0)
        for i, h in wc:
            d[i].append(v)
        for e in edges(wc):
            b[e].append(v)
    for u, vs in wt.items():
        s.add(z3.Implies(sum(vs) > 0, sum((a[i] for i in u)) == 0))
    for i in range(12):
        s.add(sum(d[i]) == (1 if i < 6 else m))
    for e in b:
        s.add(sum(b[e]) == sum(b[opp(e)]))
    s.add(sum((v for t, v in var.items() if len(set((i // 6 for i, h in t))) == 2)) > 0)
    return (s, a, var)


# Adapted from pentagon_six_lengths.py. Grow an oriented map starting at face x.
def search(word, totals, n, budget=16000, x=1):
    allowed = {tuple((t[i] for i in range(len(t)) if mask >> i & 1)) for t in totals for mask in range(1 << len(t))}
    nxt = [i - i % 6 + (i + 1) % 6 for i in range(6 * n)]
    prev = [i - i % 6 + (i - 1) % 6 for i in range(6 * n)]
    faces = {f: [abs(f) * 6 - 6 + i * (1 if f > 0 else -1) % 6 for i in range(6)] for f in (1, -1, 2, -2)}
    edges = {f: [word[i if f > 0 else prev[i]] for i in t] for f, t in faces.items()}
    mate = [-1] * (6 * n)

    def rec(ff, ee, aa):
        nonlocal budget
        budget -= 1
        if budget < 0:
            return
        free = [i for i in range(len(ee)) if mate[i] < 0]
        if not free:
            return (ff, mate[:len(ee)])

        def score(i):
            return (int(mate[prev[i]] >= 0) + int(mate[nxt[i]] >= 0), -word.count(ee[i]))
        i = max(free, key=score)
        for f in (0, -1, 1, -2, 2):
            if f:
                if len(ff) >= n:
                    continue
                g = ff + [f]
                h = ee + edges[f]
                b = aa + faces[f]
                js = range(len(ee), len(h))
            else:
                g, h, b, js = (ff, ee, aa, free)
            for j in js:
                if i == j or ee[i] != h[j]:
                    continue
                mate[i] = j
                mate[j] = i
                ok = True
                for st in (i, j):
                    u = st
                    t = []
                    while True:
                        t.append(b[u])
                        if mate[u] < 0:
                            u = st
                            while mate[prev[u]] >= 0:
                                u = mate[prev[u]]
                                t.append(b[u])
                            ok = tuple(sorted(t)) in allowed
                            break
                        u = nxt[mate[u]]
                        if u == st:
                            ok = tuple(sorted(t)) in totals
                            break
                    if not ok:
                        break
                if ok:
                    result = rec(g, h, b)
                    if result:
                        return result
                mate[i] = mate[j] = -1
    return rec([x], edges[x], faces[x])


def check(w, ff, mate):
    aa = []
    ee = []
    for f in ff:
        assert abs(f) in (1, 2)
        b = 6 * (abs(f) - 1)
        for k in range(6):
            aa.append(b + (k if f > 0 else -k) % 6)
            ee.append(w[b + (k if f > 0 else -k - 1) % 6])
    assert len(aa) == len(mate) > 0
    for i, j in enumerate(mate):
        assert 0 <= j < len(aa) and j != i and (mate[j] == i) and (ee[i] == ee[j])
    used = set()
    out = set()
    for i in range(len(aa)):
        if i in used:
            continue
        j = i
        t = []
        while j not in used:
            used.add(j)
            t.append(aa[j])
            k = mate[j]
            j = k - k % 6 + (k + 1) % 6
        assert j == i
        out.add(tuple(sorted(t)))
    return sorted(out)


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def dist(p):
    return max(abs(p[0]), abs(p[1]), abs(sum(p)))


def rotate(s, k):
    return (sh(s[0], s[1] * k), s[1])


def index(ll):
    opts = defaultdict(set)
    for t in ll:
        for i in range(3):
            c, j, k = t[i:] + t[:i]
            opts[k, j].add(c)
            opts[(j[0], -j[1]), (k[0], -k[1])].add((c[0], -c[1]))
    return opts


# A search budget overrun skips the exclusion. Never infer absence on a cutoff.
def patch(ll, b, r, budget=10000):
    opts = index(ll)
    cells = {(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if dist((x, y)) <= r}
    used = {(0, 0): (b, 1)}
    if b >= 12:
        a, j, k = ll[b - 12]
        used = {(0, 0): a, dirs[0]: rotate(k, -2), dirs[1]: rotate(j, -4)}

    def rec():
        nonlocal budget
        budget -= 1
        if budget < 0:
            return 'skip'
        if len(used) == len(cells):
            return used.copy()
        cand = {}
        for p, (i, h) in used.items():
            for d, D in enumerate(dirs):
                q = add(p, D)
                if q in used or q not in cells:
                    continue
                l = add(p, dirs[(d - 1) % 6])
                if l not in used:
                    continue
                e = d + 3
                arr = {rotate(z, -e) for z in opts.get((rotate((i, h), e + 2), rotate(used[l], e + 4)), ())}
                if q in cand:
                    cand[q] &= arr
                else:
                    cand[q] = arr
                if not cand[q]:
                    return
        if not cand:
            if len(used) != 1:
                raise Exception()
            cand[dirs[0]] = {rotate(k, -2) for (k, j), cc in opts.items() if (b, 1) in cc}
        p = min(cand, key=lambda q: (len(cand[q]), dist(q)))
        for s in sorted(cand[p]):
            used[p] = s
            x = rec()
            if x:
                return x
            del used[p]
    return rec()


# Try period lattices generated by (n,0) and (s,m). Symbols record corner 0 and hand.
def torus(w, ll, start=1, maxsize=36, cap=100000):
    opts = index(ll)

    def ind(s, d):
        return s[0] // 6 * 12 + (s[0] + s[1] * d) % 6 + (s[1] < 0) * 6
    H = [(6 * q + i, h) for q in (0, 1) for h in (1, -1) for i in range(6)]
    allowed = [defaultdict(int) for _ in range(6)]
    compat = [defaultdict(int) for _ in range(6)]
    for (j, k), cc in opts.items():
        for d in range(6):
            i1, i2 = (ind(j, -2 - d), ind(k, -4 - d))
            for c in cc:
                v = 1 << ind(c, -d)
                allowed[d][i1, i2] |= v
                compat[d][i1] |= v
    for N in range(start, maxsize + 1):
        for m in range(1, N + 1):
            if N % m:
                continue
            n = N // m
            for s in range(n):

                def norm(x, y):
                    return (x - y // m * s) % n + n * (y % m)
                nn = [[norm(i % n + u, i // n + v) for u, v in dirs] for i in range(N)]
                temp = set(range(1, N))
                order = []
                k = 0
                while temp:

                    def score(i):
                        return sum((u not in temp for u in nn[i]))
                    j = max(temp, key=score)
                    temp.remove(j)
                    tests = []
                    for d, j1 in enumerate(nn[j]):
                        j2 = nn[j][(d + 1) % 6]
                        if j1 in temp or j1 == j:
                            continue
                        if j2 in temp or j2 == j:
                            tests.append((d, j1, -1))
                        else:
                            tests.append((d, j1, j2))
                    order.append((j, tests))
                placement = [-1] * N
                placement[0] = 0

                def rec(step):
                    nonlocal cap
                    cap -= 1
                    if cap < 0:
                        return
                    if step == len(order):
                        for i, jj in enumerate(nn):
                            for d, j in enumerate(jj):
                                if not 1 << placement[i] & allowed[d].get((placement[j], placement[jj[(d + 1) % 6]]), 0):
                                    return
                        ff = [(x // 12 + 1) * (1 if x % 12 < 6 else -1) for x in placement]
                        mate = [-1] * (6 * N)
                        for i, jj in enumerate(nn):
                            for d, j in enumerate(jj):
                                x = placement[i]
                                y = placement[j]
                                e = (d - 1 + H[x][1] * H[x][0]) % 6
                                f = (d + 2 + H[y][1] * H[y][0]) % 6
                                mate[i * 6 + e] = j * 6 + f
                        assert set(check(w, ff, mate)) <= {amount(t) for t in ll}
                        return (ff, mate)
                    j, tests = order[step]
                    poss = (1 << 24) - 1
                    for d, i, k in tests:
                        poss &= compat[d].get(placement[i], 0) if k < 0 else allowed[d].get((placement[i], placement[k]), 0)
                        if not poss:
                            return
                    while poss:
                        placement[j] = (poss & -poss).bit_length() - 1
                        poss &= poss - 1
                        t = rec(step + 1)
                        if t:
                            return t
                ans = rec(0)
                if ans:
                    return ans
                if cap < 0:
                    return


# Greedily enlarge a failed support before adding the exclusion.
def patchgate(ll, used, s, vs, bad):
    selected = [t for t in ll if t in used]
    missing = [t for t in ll if t not in used]
    slots = [0, 6] + [12 + i for i in range(len(selected))]
    for b in slots:
        for r in (2, 3):
            pg = patch(selected, b, r, budget=1500)
            if pg:
                continue
            for t in missing[:60]:
                if not patch(selected + [t], b, r, budget=200):
                    selected.append(t)
            cnd = [vs[t] > 0 for t in ll if t not in selected]
            if b >= 12:
                cnd.append(vs[selected[b - 12]] == 0)
            s.add(z3.Or(cnd))
            bad.append((selected, b, r))
            return True
    return False


# Every learned constraint will be rechecked by hexall.py.
def solve(w, ll):

    s, a, var = model(w, ll)
    cells = []
    bad = []
    s.set(timeout=300000)
    while True:
        if len(cells) + len(bad) > 1000:
            return ('many', len(cells), len(bad))
        status = s.check()
        if status == z3.unsat:
            return [cells, bad]
        if status != z3.sat:
            return ('timeout', len(cells), len(bad))
        m = s.model()
        av = [m.eval(v, model_completion=True).as_fraction() for v in a]
        usedlinks = {t for t, v in var.items() if m.eval(v).as_fraction()}
        support = {amount(t) for t in usedlinks}
        available = {amount(t) for t in var if sum((av[i] for i, d in t)) == 0}
        gl = search(w, support, 4, 500) or search(w, available, 4, 500, 2) or search(w, support, 8, 1500)
        if not gl:
            if patchgate(ll, usedlinks, s, var, bad):
                continue
            if max(w) >= 4:
                gl = search(w, available, 8, 4000) or search(w, support, 12, 10000) or search(w, support, 12, 10000, 2)
            else:
                gl = torus(w, [t for t in ll if amount(t) in support], maxsize=24, cap=30000) or torus(w, [t for t in ll if amount(t) in available], maxsize=36, cap=50000)
        if not gl:
            return ('nogl', len(cells), len(bad), sorted(support), sorted(available))
        used = check(w, *gl)
        assert set(used) <= available
        cells.append(gl)
        s.add(z3.Or([sum((a[i] for i in u)) != 0 for u in used]))



def pack(ll, cells, bad):
    patches = []
    for selected, b, r in bad:
        used = [ll.index(t) for t in selected]
        mask = sum(1 << i for i in used)
        patches.append([format(mask, 'x'), b if b < 12 else 12 + used[b-12], r])
    return cells, patches


def produce():
    for w in words(4):
        ll = filter1(w)
        if ll == 'cover' or all(len({i//6 for i, _ in t}) == 1 for t in ll):
            continue
        key = ''.join(map(str, w))
        if key == '001223000000':
            continue  # alternating mirror rows
        ans = solve(w, ll)
        assert isinstance(ans, list), (key, ans)
        yield key, pack(ll, *ans)


if __name__ == '__main__':
    data = dict(produce())
    assert len(data) == 2496
    print('{')
    print(',\n'.join('  "' + k + '": ' + json.dumps(data[k], separators=(',', ':'))
                      for k in sorted(data)))
    print('}')
