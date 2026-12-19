"""Independent repeated-arm coverage audit up to the deferred JSONL domains."""
import json
from itertools import combinations
from collections import Counter
from pathlib import Path
from runpy import run_path
from sage.all import Polyhedron, matrix, vector

D = run_path(str(Path(__file__).with_name("cairo-dense.py")))
K, root = D["K"], D["root"]


def partition(L):
    return tuple(tuple(i for i in range(8) if L[i] == L[j]) for j in range(8))


def representatives():
    seen = set()
    for r in D["records"]("partial-contact-cairo-generic-repeated-patterns"):
        if r["internal_types"] == ["D","D"] or r["status"] != "generic-beta-obstruction":
            continue
        W = matrix(K,r["arm_forms"]+r["e_forms"])
        p,q = list(W[:4]),list(W[4:8])
        orbit = {partition(A+B) for a in (p,p[::-1]) for b in (q,q[::-1])
                 for A,B in ((a,b),(b,a))}
        if partition(p+q) in seen or any(t[:4]==t[4:] for t in orbit):
            continue
        seen.update(orbit)
        yield r["pattern_id"],W


def spaces(W):
    """Add event pairs in increasing index order. Keep the earliest prefix for each span."""
    labels = partition(W)
    events = list(set.union(*D["sums"](list(W))))
    normals = set()
    for a,b in combinations(events,2):
        f = vector(K,a)-vector(K,b)
        normals.add(tuple(f/next(z for z in f if z)))
    tests = [vector(K,z) for z in sorted(normals)]
    layer = {():matrix.identity(K,W.ncols())}
    while layer:
        children = {}
        for prefix,T in layer.items():
            B = W*T
            if partition(B)!=labels or not B[0]:
                continue
            L = list(B)
            if B.ncols()<=2:
                if not list(D["samples"](L)):
                    continue
            elif Polyhedron(ieqs=[[-1]+list(z) for z in L],base_ring=K,backend="field").is_empty():
                continue
            if D["corner_test"](L):
                yield B
            if B.ncols()==1:
                continue
            for i in range(prefix[-1]+1 if prefix else 0,len(tests)):
                f = tests[i]*T
                if f:
                    key = tuple(f/next(z for z in f if z))
                    children.setdefault((prefix,key),(prefix+(i,),T,f))
        layer = {}
        seen = set()
        for prefix,T,f in sorted(children.values(),key=lambda item:item[0]):
            C = T*matrix(K,[f]).right_kernel().basis_matrix().transpose()
            key = tuple(C.transpose().echelon_form().list())
            if key not in seen:
                layer[prefix] = C
                seen.add(key)


def signature(p,B,q):
    sign = () if q is None else tuple((r*q>s*q)-(r*q<s*q) for r,s in combinations(list(B)[:8],2))
    return p,tuple(B.transpose().echelon_form().list()),sign


def main():
    deferred = set()
    for i in range(3):
        for line in (root/f"cairo-repeated-{i}.jsonl").read_text().splitlines():
            p,_,_,_,rows,q = json.loads(line)
            deferred.add(signature(p,matrix(K,rows),vector(K,q) if q else None))
    assert len(deferred)==130
    carriers = list(D["carriers"]())
    for r in D["records"]("partial-contact-cairo-remaining-eighteen-residual-colors"):
        if r["flat_id"] in (459,575,759) and not r["source_order_chamber_id"]:
            X = matrix(K,r["arm_forms"]+r["e_forms"])
            assert X.ncols()==1
            carriers.append((r["flat_id"],X.left_kernel().basis_matrix()))
    assert len(set(tag for tag,_ in carriers))==11
    counts = Counter()
    for p,W in representatives():
        counts["patterns"] += 1
        for B in spaces(W):
            L = list(B)
            if any(B[i]==B[i^1] and 2*B[i]==B[8+i//4] or
                   B[i]==B[i+3] and 2*B[i]==B[8+i//4] for i in (0,4)) or any(
                   B[i]==B[i-1] and 2*B[i]==B[8+i//4] for i in (3,7)):
                counts["mono"] += 1
                continue
            if D["carrier_match"](B,carriers):
                counts["carrier"] += 1
                continue
            for q in D["samples"](L) if B.ncols()<=2 else [None]:
                key = signature(p,B,q)
                if key in deferred:
                    deferred.remove(key)
                    continue
                assert q is not None
                assert D["no_ring"](D["boundary_words"](L,q)), (p,B,q)
                counts["empty"] += 1
        print(p,counts,len(deferred),flush=True)
    assert not deferred
    assert counts==dict(patterns=61,mono=176,carrier=71,empty=557)


if __name__=="__main__":
    main()
