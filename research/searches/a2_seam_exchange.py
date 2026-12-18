"""Akiyama A2 deformation by common seam vectors, exact finite search."""

from collections import defaultdict, Counter
import itertools as it
import json
from pathlib import Path
import sys

from ortools.sat.python import cp_model

# Scalars are in Z[c] where c^4 = c^2+1, in increasing powers.
Z = (0, 0, 0, 0)
O = (1, 0, 0, 0)
C = (0, 1, 0, 0)
C2 = (0, 0, 1, 0)
C3 = (0, 0, 0, 1)


def mul(t):
    a, b, d, e = t
    return e, a, b + e, d


C4, C5 = mul(C3), mul(mul(C3))


def sub(a, b):
    return tuple(i - j for i, j in zip(a, b))


def add(a, b):
    return tuple(i + j for i, j in zip(a, b))


I, J = sub(C3, C), sub(C2, O)
origin = (Z, Z)


def apply(m, v):
    return tuple(v[k-1] if k > 0 else sub(Z, v[-k-1]) for k in m)


def plus(p, q):
    return add(p[0], q[0]), add(p[1], q[1])


def compose(m, n):
    return tuple(n[abs(k)-1]*(1 if k > 0 else -1) for k in m)


def ref(m):
    return (1 if abs(m[0]) == 1 else -1)*(1 if m[0]*m[1] > 0 else -1)


A = ((Z,C4),(Z,add(O,O)),(Z,O),origin,(C,Z),(C3,Z),(C3,O),(C3,C2),(C,C2),(C,C4))
B = ((Z,C3),(Z,I),origin,(O,Z),(C2,Z),(C2,C),(O,C),(O,C3))
VS = (A, B)
# Child type, anchor and frame.
RULE = (((0,(C4,Z),(-2,1)),(1,(Z,C5),(1,-2))),((0,origin,(1,2)),))


def inflate(patch):
    for k, b, m in patch:
        for i, t, n in RULE[k]:
            yield i, plus(tuple(map(mul, b)), apply(m, t)), compose(m, n)


def patch_at(depth):
    p = [(0, origin, (1,2))]
    for _ in range(depth):
        p = list(inflate(p))
    return p


def corners(pose):
    k, b, m = pose
    return [plus(b, apply(m, p)) for p in VS[k]]


def contacts(patch):
    edges = defaultdict(list)
    vertices = defaultdict(list)
    for index, pose in enumerate(patch):
        pts = corners(pose)
        for i, p in enumerate(pts):
            q = pts[(i+1) % len(pts)]
            edges[tuple(sorted((p,q)))].append((index,i))
            vertices[p].append((index,i))
    return edges, vertices


def label(k, i):
    return "AB"[k] + str(i)


def source(depth):
    patch = patch_at(depth)
    edges, stars = contacts(patch)
    assert all(1 <= len(s) <= 2 for s in edges.values())
    boundary = {p for e, entries in edges.items() if len(entries) == 1 for p in e}
    return patch, edges, {p: s for p, s in stars.items() if p not in boundary}


ANGLES = (1,2,2,1,2,1,2,1,3,1, 1,2,1,2,1,1,3,1)


def determinant(a):
    # Bareiss elimination, including row swaps.
    a = [list(r) for r in a]
    sign = d = 1
    n = len(a)
    for k in range(n-1):
        pivot = next((i for i in range(k,n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k+1,n):
            for j in range(k+1,n):
                q = a[i][j]*a[k][k] - a[i][k]*a[k][j]
                assert not q % d
                a[i][j] = q // d
        d = a[k][k]
    return a[-1][-1] * sign


def rank_certificate():
    patch, edges, stars = source(6)
    table = {}
    for p, s in stars.items():
        key = tuple(sorted(10*patch[t][0] + i for t,i in s))
        assert sum(ANGLES[j] for j in key) == 4
        if key not in table:
            table[key] = dict(point=p, poses=s, labels=[label(*divmod(j,10)) for j in key])
    keys = sorted(table)
    for subset in it.combinations(range(len(keys)), 18):
        matrix = [[keys[row].count(j) for j in range(18)] for row in subset]
        d = determinant(matrix)
        if d:
            break
    assert d
    return dict(order=6, shapes=VS, poses=patch, internal_stars=len(stars),
                atlas=[table[k] for k in keys], independent_rows=subset, determinant=d,
                right_angle_counts=ANGLES)


def atlas_lattice():
    # c^2 by c^3 unmarked B. Floating point is only for the viewer.
    c = ((1 + 5**0.5)/2)**0.5
    return dict(id="golden-bee-unmarked", name="Golden bee · unmarked repeat",
                group="Ammann A2", doc="research/lemmas/a2-seam-exchange.md",
                details=("One small golden bee repeats by translation. The two A2 sizes "
                         "give the same repeat up to scale. This tiling omits the matching marks."),
                basis=[[c**2, c-c**3], [1-c**2, c**3]],
                faces=[[[0,0],[c**2,0],[c**2,c],[1,c],[1,c**3],[0,c**3]]],
                kinds=[0])


def options(d):
    # For each macro arc use '+' for self's endpoint and '-' for its neighbor's.
    # A two-endpoint arc lists them in CCW order from this face.
    for own in it.combinations(range(d),2):
        for other in it.combinations(range(d),2):
            patterns = [[("+-","-+"),("+",)][i not in other] if i in own
                         else [("-" if i in other else "")] for i in range(d)]
            for states in it.product(*patterns):
                word = "".join("." + s for s in states)
                first, last = word.index("+"), word.rindex("+")
                h = last-first
                if 4 <= h <= 5 and 4 <= len(word)-h <= 5:
                    yield states


def scaffold(depth):
    patch, edges, stars = source(depth)
    interior = {}
    neighbor = {}
    for pair in edges.values():
        if len(pair) == 2:
            for a,b in (pair,pair[::-1]):
                neighbor[a] = b
    for i, pose in enumerate(patch):
        pp = corners(pose)
        if all(p in stars for p in pp):
            js = tuple(j for j,p in enumerate(pp) if len(stars[p]) >= 3)
            assert 4 <= len(js) <= 6
            nbrs = [neighbor[i,j][0] for j in js]
            if ref(pose[2]) < 0:
                js = js[:1]+js[:0:-1]
                nbrs.reverse()
            assert len(set(nbrs)) == len(nbrs)
            interior[i] = (js, nbrs)
    return patch, interior, stars


MOBILE = {d:list(options(d)) for d in (4,5,6)}
STATES = ("","+","-","+-","-+")
DUAL = (0,2,1,3,4)


def mobile_problem(depth):
    patch, cells, stars = scaffold(depth)
    model = cp_model.CpModel()
    items = {}
    for i,(js, nbrs) in cells.items():
        d = len(js)
        items[i] = []
        for j in nbrs:
            var = model.new_int_var(0,4,'')
            items[i].append(var)
            if j in items:
                other = items[j][cells[j][1].index(i)]
                model.add_allowed_assignments([var,other],list(enumerate(DUAL)))
        model.add_allowed_assignments(items[i], [tuple(STATES.index(s) for s in row) for row in MOBILE[d]])
    return patch,cells,stars,model,items


def solver():
    engine = cp_model.CpSolver()
    engine.parameters.num_search_workers = 1
    engine.parameters.random_seed = 0
    engine.parameters.max_deterministic_time = 5
    return engine


def spec(states, flips):
    word = "".join("." + s for s in states)
    l = len(word)
    slots = [[] for _ in word]
    starts = [i for i,k in enumerate(word) if k == "+"]
    for ix, (a,b) in enumerate(zip(starts, starts[1:] + [starts[0]+l])):
        keys = list(range(5) if b-a == 4 else range(5,11))
        assert len(keys) == b-a+1
        if flips[ix]:
            keys.reverse()
        for i,k in enumerate(keys, a):
            slots[i%l].append(k)
    j = 0
    arcs = []
    for s in states:
        count = len(s)
        arcs.append([tuple(sorted(row)) for row in slots[j:j+count+1]])
        j += count+1
    return arcs


def specs(d):
    for states in MOBILE[d]:
        for flips in it.product(range(2),repeat=2):
            yield states, flips, spec(states, flips)


SPEC = {d:list(specs(d)) for d in (4,5,6)}


def token(x):
    return {'+':'-', '-':'+'}[x]


def opposite(trace):
    return tuple((token(s),a) for s,a in trace[::-1])


def patterns(signature, p_index, q_index):
    d = len(signature)
    targets = {1+j:(120 if j == p_index else 90) for j in range(3)}
    targets.update({6+j:(90 if j == q_index else 120) for j in range(4)})
    outs = {4:[(120,120)],5:[(90,120),(120,90)],6:[(90,90)]}
    valid = set()
    for states, flips, arcs in SPEC[d]:
        if any(360//degree != targets[arc[0][0]] for degree,arc in zip(signature,arcs)):
            continue
        for out in outs[d]:
            req = iter(out)
            valid.add(tuple(tuple((s,targets[x[0]] if s == "-" else next(req))
                                  for s,x in zip(state,arc[1:]))
                           for state,arc in zip(states,arcs)))
    return sorted(valid)


def assignment(depth):
    patch, cells, stars, model, items = mobile_problem(depth)
    engine = solver()
    status = engine.solve(model)
    assert status == cp_model.OPTIMAL
    answer = {i:tuple(STATES[engine.value(w)] for w in var) for i,var in items.items()}
    for i, words in answer.items():
        nbrs = cells[i][1]
        assert words in MOBILE[len(nbrs)]
        for s,j in zip(words,nbrs):
            if j in cells:
                opposite_side = answer[j][cells[j][1].index(i)]
                assert opposite_side == ''.join(token(z) for z in reversed(s))
    return dict(order=depth, states=answer,
                neighbors={i:v[1] for i,v in cells.items()})


def record():
    patch, cells, stars = scaffold(6)
    assert all(v in stars.values() or list(reversed(v)) in stars.values()
               for v in [[(9,1),(19,1)],[(9,6),(8,7)],[(9,7),(8,8)],
                         [(19,6),(18,7)],[(19,7),(18,8)]])
    signature = {i:[len(stars[corners(patch[i])[j]]) for j in js]
                 for i,(js,nbrs) in cells.items()}
    counts = {}
    for k,l in it.product(range(2),repeat=2):
        eight = patterns(signature[8],k,l)
        eighteen = patterns(signature[18],k,l)
        labels = (cells[8][1].index(18),cells[18][1].index(8))
        sends = {z[labels[0]] for z in eight}
        receives = {opposite(z[labels[1]]) for z in eighteen}
        assert not sends.intersection(receives)
        counts[f"{k}{l}"] = dict(choices=[len(eight),len(eighteen)],
                                 offered=sorted(sends),accepted=sorted(receives))
    return dict(assignment=assignment(11), scaffold=cells, signatures=signature,
                contradictions=counts, local_counts={d:len(v) for d,v in MOBILE.items()},
                rank=rank_certificate(), atlas=atlas_lattice())


if __name__=="__main__":
    path = Path(__file__).resolve().parents[1]/"certificates"/"a2-seam-exchange.json"
    result = record()
    raw = json.dumps(result,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--check"]:
        assert raw == path.read_text()
    else:
        assert not sys.argv[1:]
        path.write_text(raw)
    print("determinant",result["rank"]["determinant"])
    print(result["signatures"],result["contradictions"])
    print("core",len(result["assignment"]["states"]))
