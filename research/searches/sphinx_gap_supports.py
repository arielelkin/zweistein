"""Triangular offsets. Determine supports via exact integer equations."""
from collections import Counter
from itertools import combinations, permutations, product, combinations_with_replacement
from functools import cache
from math import gcd
import json
from pathlib import Path
import sys


def reflect(w):
    return tuple(-a if a % 2 else a for a in w)


def mirror(w):
    return reflect(w[1::-1] + w[:1:-1])


def norm(w):
    return min(w, mirror(w))


def rot(v, k):
    x, y = v
    for _ in range(k):
        x, y = -y, x+y
    return x, y


def sub(v, w):
    return tuple(x-y for x, y in zip(v, w))


def add(v, w):
    return tuple(x+y for x, y in zip(v, w))


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def area(p):
    return sum(det(p[i-1], x) for i, x in enumerate(p))


def sq(v):
    x, y = v
    return x*x + x*y + y*y


def gap(z, t):
    a,d,c,f,e,b = map(z.get, t)
    assert add(a, d) == (2, 0)
    return (a, add((2,0), rot(c,2)), sub((0,2), rot(f,2)), sub((0,2), rot(e,1)), rot(b,1))


def signature(p):
    return tuple(sq(sub(x,y)) for x,y in combinations(p, 2)) + tuple(
        det(sub(y,x), sub(z,x)) for x,y,z in combinations(p, 3))


# Each representative has grid step 2. Variables in (1, omega) basis, with
# z=(r-s, 2s), conjugate=(r+s,-2s).
families = {
    "one":    lambda y,u,v: {3:(1-y,2*y),5:(u-v,2*v)},
    "both":   lambda y,v: {3:(1-y,2*y),5:(1-v,2*v)},
    "cross":  lambda x,y: {3:(x-y,2*y),5:(2-x+y,-2*y)},
    "fixed":  lambda y,m: {2:(1,0),4:(m,0),3:(1-y,2*y)},
    "swap":   lambda y,m: {2:(m,0),4:(2-m,0),3:(1-y,2*y)},
    "LM":     lambda x,y,m: {2:(m,0),4:(2-m,0),3:(x-y,2*y)},
    "L":      lambda x,y,m: {2:(1,0),4:(m,0),3:(x-y,2*y)},
    "Z":      lambda y,l,m: {2:(l,0),4:(m,0),3:(1-y,2*y)},
    "smallL": lambda x,y: {2:(1,0),3:(x-y,2*y)},
    "smallZ": lambda y,m: {2:(m,0),3:(1-y,2*y)},
    "smallB": lambda y: {2:(1,0),3:(1-y,2*y)},
}


class Trial:
    def __init__(self, formula):
        self.n = n = formula.__code__.co_argcount
        self.quad = list(combinations_with_replacement(range(n),2))
        span = [[int(i == j) for j in range(n)] for i in range(n)]
        def letters(vals):
            q = formula(*vals)
            q.update({-i:(x+y,-y) for i,(x,y) in q.items() if i%2})
            return q
        self.zs = [letters([0]*n)] + [letters(v) for v in span] + [
            letters(add(span[i], span[j])) for i,j in self.quad]
        self.A = sorted(self.zs[0])
        # Every polynomial vector entry is twice the coefficient.
        self.zero = tuple(0 for _ in self.zs)
        self.P = set(product(self.A, repeat=2))
        self.comp = {(a,b) for a,b in self.P if all(
            add(z[a],z[b]) == (2,0) for z in self.zs)}
        self.maps = []
        for image in permutations(self.A):
            m = dict(zip(self.A, image))
            if tuple(map(m.get, reflect(self.A))) == reflect(image) and {
                    (m[a],m[b]) for a,b in self.comp} == self.comp:
                self.maps.append(m)
        self.words = sorted({norm(i+j+k) for i in self.comp
                             for j,k in product(self.P-self.comp, repeat=2)})
        self.renames = [{t: norm(tuple(map(m.get, t))) for t in self.words} for m in self.maps]
        self.required = self.coeffs([[
            sq(sub(z[a], z[b])) for a,b in combinations(self.A,2)] + [
            sq(sub(add(z[a], z[b]),(2,0))) for a,b in sorted(self.P-self.comp) if a<=b]
            for z in self.zs])
        self.stats = Counter()

    def coeffs(self, rows):
        def vector(samples):
            c, *values = samples
            linear = values[:self.n]
            q = [w-linear[i]-linear[j]+c for (i,j),w in zip(self.quad,values[self.n:])]
            q = [v if i==j else 2*v for (i,j),v in zip(self.quad,q)]
            d = [v for (i,j),v in zip(self.quad,q) if i==j]
            return (*q, *(2*(a-c)-b for a,b in zip(linear,d)), 2*c)
        return tuple(map(vector, zip(*rows)))

    @cache
    def shape(self, t, k=0, h=1):
        ps = [gap(z,t) for z in self.zs]
        return self.coeffs([signature([p[(k+h*i)%5] for i in range(5)]) for p in ps])

    @cache
    def strict(self, t):
        return self.shape(t)[10:] + self.coeffs([(4-area(gap(z,t)),) for z in self.zs])

    @cache
    def companions(self, affine):
        return tuple(tuple(affine[j] if i == k else affine[i] if j == k else 0
                           for i,j in self.quad) + tuple(affine[-1] if j == k else 0 for j in range(self.n)) + (0,)
                     for k in range(self.n))

    @staticmethod
    def reduce_row(v, pivot):
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if (r := pivot[i]) is None:
                return i, v
            y = r[i]
            v = tuple(y*u-x*t for u,t in zip(v,r))
        return -1,v

    def solve(self, eqs, positive, seed=None):
        piv = [None]*len(self.zero) if seed is None else list(seed)
        while eqs:
            i, v = self.reduce_row(eqs.pop(), piv)
            if i < 0:
                continue
            if i == len(piv)-1:
                return None
            g = gcd(*v)*(1 if v[i]>0 else -1)
            piv[i] = tuple(u//g for u in v)
            if i >= len(self.quad):
                eqs.extend(self.companions(piv[i][len(self.quad):]))
        for row in positive:
            i, v = self.reduce_row(row, piv)
            if i < 0 or i == len(piv)-1 and v[i] <= 0:
                return None
        return piv

    def graph(self):
        edges = {t:set() for t in self.words}
        for t,s in combinations(self.words,2):
            if any(tuple(sorted((m[t],m[s]))) < (t,s) for m in self.renames):
                continue
            self.stats["pair"] += 1
            if next(self.matching((t,s)), None) is not None:
                self.stats["survivor"] += 1
                for m in self.renames:
                    a,b = sorted((m[t],m[s]))
                    edges[a].add(b)
        return edges

    @cache
    def hub(self, w):
        ps = [tuple(rot(z[a], i) for i,a in enumerate(w)) for z in self.zs]
        ar = self.coeffs([(area(p),) for p in ps])[0]
        # All neighbors distinct, strict on every nonconsecutive triple.
        turns = self.coeffs([[det(sub(p[i], p[i-1]),sub(p[(i+1)%6],p[i-1])) for i in range(6)]
                             for p in ps])
        triples = [ix for ix in combinations(range(6),3) if not any(
            set(ix)=={i,(i+1)%6,(i+2)%6} for i in ix)]
        strict = self.coeffs([[det(sub(p[j],p[i]),sub(p[k],p[i])) for i,j,k in triples]
                              for p in ps])
        strict += tuple(add(a,b) for a,b in combinations(turns,2))
        return ar, strict, turns

    @staticmethod
    def walks(group):
        def poses(t):
            for u in (t,mirror(t)):
                for i in range(0,6,2):
                    yield u[i:]+u[:i]
        def hub(w):
            return min(u[i:]+u[:i] for u in (w,reflect(w[::-1])) for i in range(6))
        edges = {p[:2] for t in group for p in poses(t)}
        if any((y,x) not in edges for x,y in edges):
            return {}
        near = {e:[] for e in edges}
        for t in group:
            for p in poses(t):
                near[p[:2]].append(p)
        out = {}
        def grow(first, arc, path):
            if len(path)==6:
                if arc == first:
                    h = hub(tuple(p[0] for p in path))
                    out.setdefault(h, set()).update(path)
                return
            for p in near[arc]:
                grow(first, p[-1:-3:-1], path+[p])
        for a in near:
            grow(a, a, [])
        need = {p for t in group for p in poses(t)}
        return out if set().union(*out.values()) == need else {}

    def matching(self, group):
        lhs = self.shape(group[0])
        strict = self.required + sum((self.strict(t) for t in group), ())
        def step(i, piv):
            if i == len(group):
                yield piv
                return
            for k,h in product(range(5),(1,-1)):
                rhs = self.shape(group[i],k,h)
                if h==-1:
                    rhs = rhs[:10]+tuple(tuple(-a for a in row) for row in rhs[10:])
                eqs = [sub(a,b) for a,b in zip(lhs,rhs) if a != b]
                result = self.solve(eqs, strict, piv)
                if result is not None:
                    yield from step(i+1, result)
        return step(1,None)


    def audit(self, positive, piv, ar=None, hubs=None):
        # Optional independent cross-check of the smaller regimes.
        import z3
        x = z3.Reals("x y m")[:self.n]
        vals = [x[i]*x[j] for i,j in self.quad]+list(x)+[1]
        @cache
        def term(row):
            return sum(c*y for c,y in zip(row,vals) if c)
        def check(*rules):
            s = z3.SolverFor("QF_NRA")
            s.add([term(row)==0 for row in piv if row])
            s.add([term(row)>0 for row in positive])
            s.add(*rules)
            result = s.check()
            assert result in [z3.sat,z3.unsat]
            return result == z3.sat
        if hubs is None:
            return check()
        if not check():
            return
        def rules(w):
            a, strict_q, t = self.hub(w)
            return z3.And([term(a)==term(ar)] + [term(row)>0 for row in strict_q]
                          + [term(row)>=0 for row in t])
        def flat(w):
            return z3.Or([term(u)==0 for u in self.hub(w)[2]])
        def congruent(w, v):
            def points(u):
                return [[rot(z[a],i) for i,a in enumerate(u)] for z in self.zs]
            def dists(ps, k, h):
                return self.coeffs([[sq(sub(p[(k+h*i)%6],p[(k+h*j)%6]))
                                     for i,j in combinations(range(6),2)] for p in ps])
            lhs = dists(points(w), 0, 1)
            other = points(v)
            return z3.Or([z3.And([term(a)==term(b) for a,b in zip(lhs,dists(other,k,h))])
                          for k,h in product(range(6),(1,-1))])
        cand = [q for q in hubs if check(rules(q))]
        for w,v in combinations(cand,2):
            self.stats["audit hub pairs"] += 1
            assert not check(rules(w),rules(v),z3.Or(z3.And(flat(w), flat(v)), congruent(w,v)))

    def supports(self, group):
        if any(tuple(sorted(m[t] for t in group)) < group for m in self.renames):
            return
        self.stats["support",len(group)==2] += 1
        hubs = self.walks(group)
        if not hubs:
            return
        self.stats["spokes",len(group)==2] += 1
        needed = set().union(*hubs.values())
        strict = self.required + sum((self.strict(t) for t in group), ())
        ar = self.coeffs([(8-2*area(gap(z,group[0])),) for z in self.zs])[0]
        sets = list(self.matching(group))
        if not sets:
            return
        self.stats["joint",len(group)==2] += 1
        for piv in sets:
            uses = {}
            for q in hubs:
                a, strict_q, _ = self.hub(q)
                if self.solve([sub(a, ar)], strict+strict_q, piv):
                    uses[q] = hubs[q]
            if set().union(*uses.values()) != needed:
                continue
            self.stats["potential",len(group)] += 1
            if len(group) == 2:
                self.audit(strict, piv, ar, uses)
                continue
            assert group == ((2,4,-3,2,-3,2), (2,4,2,-3,3,2), (2,4,3,2,2,3))
            assert self.comp == {(2,4),(4,2)}
            assert piv[6] == (0,0,0,0,0,0,1,-3,-1,0)
            assert piv[4] == (0,0,0,0,1,0,0,-2,0,0)
            assert piv[3] == (0,0,0,24,28,3,0,-32,-8,4)
            # y nonzero gives m=2 and y=-1, hence x=-1. Then P0=P2.
            z = {2:(2,0), 4:(0,0), 3:(0,-2), -3:(-2,2)}
            p = gap(z, group[0])
            assert p[0] == p[2]
            print("terminal", group, flush=True)

    def run(self, audit):
        edges = self.graph()
        self.stats["words"] = len(self.words)
        self.stats["edge"] = sum(map(len, edges.values()))
        def cliques(prefix, rest):
            for t in sorted(rest):
                u = prefix+(t,)
                if len(u)>1:
                    self.stats[len(u)] += 1
                    if audit and len(self.A)==3:
                        positive = self.required + sum((self.strict(v) for v in u), ())
                        if any(self.audit(positive, p) for p in self.matching(u)):
                            self.stats["geometric",len(u)] += 1
                    if len(u)>2 or audit:
                        self.supports(u)
                cliques(u, rest & edges[t])
        cliques((), set(self.words))
        print(self.stats, flush=True)
        if audit and len(self.A)==3:
            assert (self.stats["geometric",2],self.stats["geometric",3]) == {
                1:(22,4), 2:(14,2), 3:(0,0)}[len(self.comp)]


def masks():
    src = Path(__file__).resolve().parents[1]/"certificates"/"sphinx-sector-subsets.json"
    cases = json.loads(src.read_text())["cases"]
    rows = []
    for c in cases:
        for mask, _, array in c["yes"]:
            if len(array) <= 4 or all(a%2==0 for a in c["template"]):
                continue
            hubs = [h for i,h in enumerate(c["hubs"]) if mask & (1<<i)]
            rows.append((c["template"], mask, hubs))
    assert len(rows)==9
    for row in rows:
        print("long mask", *row)


if __name__ == "__main__":
    assert __debug__
    audit = sys.argv[1:] == ["--audit"]
    assert audit or not sys.argv[1:]
    masks()
    for key, formula in families.items():
        if audit or not key.startswith("small"):
            print(key,flush=True)
            Trial(formula).run(audit)
