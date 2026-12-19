"""Independent audit of periodic map gluings and their whole-chamber domains."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
from runpy import run_path
from sage.all import AA, Polyhedron, QuadraticField, matrix, vector

K = QuadraticField(3,"w",embedding=AA(3).sqrt())
root = Path("research/certificates")

def native_affine_map(records):
    side_equations = []
    dart_edges = {}
    angles = {}
    mate = {}
    successor = {}
    sides = []
    for i,face in enumerate(records):
        A = face["angles"]
        assert all(a in (90,120,180) for a in A)
        assert [a for a in A if a!=180] == [120,90,120,90,120]
        assert A[0]==120 and face["kind"] in (0,1)
        assert len(A)==len(face["mates"])
        native = [4*face["kind"]+j for j in range(4)]
        if face["reflected"]:
            native.reverse()
        native.append(8+face["kind"])
        ordinal = -1
        for j,a in enumerate(A):
            dart = (i,j)
            angles[dart] = a
            successor[dart] = (i,(j+1)%len(A))
            mate[dart] = tuple(face["mates"][j])
            key = tuple(sorted((dart,mate[dart])))
            dart_edges.setdefault(key,len(dart_edges))
            if a!=180:
                ordinal += 1
                side_equations.append([])
                sides.append(native[ordinal])
            side_equations[-1].append(dart_edges[key])
    for dart,m in mate.items():
        assert mate[m]==dart
        z,total = dart,0
        while total<360:
            total += angles[z]
            z = successor[mate[z]]
        assert total==360 and z==dart
    X = matrix(K,[[items.count(j) for j in range(len(dart_edges))]
                  for items in side_equations])
    Y = matrix(K,[[int(i==k) for i in range(10)] for k in sides])
    # Choose independent equations, solve those exactly, then retain all
    # remaining equations as compatibility constraints of the metric map.
    keep = X.transpose().pivots()
    assert len(keep)==X.ncols()
    U = X.matrix_from_rows(keep).solve_right(Y.matrix_from_rows(keep))
    return X*U-Y,U,dart_edges

def strictly_positive(rows, target):
    """The homogeneous open cone has no point with target <= 0."""
    if any(target==r for r in rows):
        return True
    # Scale the finitely many strict positive inequalities simultaneously to >=1.
    inequalities = [[-1]+list(z) for z in rows]+[[0]+list(-target)]
    return Polyhedron(ieqs=inequalities,base_ring=K,backend="field").is_empty()

def compatible_words(B):
    for x,y,z in product((False,True),repeat=3):
        p,q = list(range(4)),list(range(4,8))
        if x:
            p.reverse()
        if y:
            q.reverse()
        yield (x,y,z),B.matrix_from_rows(q+p+[9,8] if z else p+q+[8,9])


def chamber_domains():
    for batch in range(3):
        for line in (root/f"cairo-repeated-{batch}.jsonl").read_text().splitlines():
            p,k,c,_,rows,sample = json.loads(line)
            B = matrix(K,rows)
            L = list(B.rows())
            if sample is not None:
                q = vector(K,sample)
                assert all(row*q>0 for row in L)
                order = []
                for i,j in combinations(range(8),2):
                    form = L[i]-L[j]
                    if form:
                        assert form*q!=0
                        order.append(form if form*q>0 else -form)
                yield (p,k,c),B,L+order,q
                continue
            assert B.ncols()>=3
            # Reconstruct the switch order cut from native perpendicular events.
            E = [{tuple(L[i]+L[j]) for j in range(8) if L[i^1]==L[j^1]}
                 for i in range(8)]
            switches = {tuple(L[i]-L[j]) for i in range(8) for j in range(i)
                        if L[i]!=L[j] and E[i]&E[j]}
            assert len(switches)==1
            d = vector(K,switches.pop())
            for tag,side in enumerate((d,-d)):
                cuts = L+[side]
                T = Polyhedron(ieqs=[[-1]+list(z) for z in cuts],base_ring=K,backend="field")
                if not T.is_empty():
                    yield (p,k,tag),B,cuts,T.representative_point()

def main():
    dense = run_path(str(Path(__file__).with_name("cairo-dense.py")))
    rings = run_path(str(Path(__file__).with_name("cairo-rings.py")))
    md = json.loads((root/"cairo-repeated-maps.json").read_text())
    maps = [native_affine_map(data) for _,_,_,data in md]
    raw = json.loads((root/"cairo-repeated-coverage.json").read_text())
    choices = {tuple(r[:3]):(r[3],tuple(r[4])) for r in raw if len(r)==5}
    drawings = {r["id"]:r for r in
                json.loads((root/"cairo-repeated-drawings.json").read_text())}
    seen_drawings = set()
    dead = {tuple(r[:3]) for r in raw if r[3]=="dead"}
    checked = set()
    counts = Counter()
    for key,B,cone,q in chamber_domains():
        name = "cairo-repeat-"+"-".join(map(str,key))
        if name in drawings:
            index,code = choices[key]
            p,k,c,data = md[index]
            assert (p,k,c)==key
            V,U,darts = maps[index]
            X = dict(compatible_words(B))[code]
            assert (V*X).is_zero()
            edges = U*X
            words = [list(X.rows()[4*i:4*i+4])+[X[8+i]] for i in range(2)]
            for i,face in enumerate(data):
                face["lengths"] = [list(edges[darts[tuple(sorted(((i,j),tuple(mate))))]])
                                   for j,mate in enumerate(face["mates"])]
            rings["verify_geometry"](data,words,q,drawings[name],name)
            seen_drawings.add(name)
        if key in choices:
            index,code = choices[key]
            V,U,_ = maps[index]
            X = dict(compatible_words(B))[code]
            assert (V*X).is_zero()
            assert all(strictly_positive(cone,atom) for atom in (U*X).rows()), key
            counts[index] += 1
        else:
            assert key in dead
            print("checking rejected chamber",key,flush=True)
            assert dense["no_ring"](dense["boundary_words"](list(B.rows()),q)), key
            counts["excluded"] += 1
        checked.add(key)
    assert checked == set(choices) | dead
    print(len(maps),"maps,",sum(counts.values()),"domains:",counts,flush=True)
    assert seen_drawings == set(drawings)

if __name__=="__main__":
    main()
