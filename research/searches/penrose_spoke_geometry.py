"""Exact source census, paired pentagons and periodic controls for the spoke test.

Run from repository root, optionally passing --write to replace these three files.
The atlas projections are rounded for display only.
"""
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys
from penrose_spoke_transfer import CONTACTS, enumerate_patterns

# Reconstruct the existing five-deflation source and its bipartition. The
# earlier metric-specific sector test below this point is not executed.
source = Path(__file__).with_name("penrose-branch-edge-fusion-2026-11-21.py")
exec(source.read_text().split("def sector_tail", 1)[0])
sign = lru_cache(maxsize=None)(sign)
z = (1 - (w - 1/w)/10)/2
assert z == 1 - z.conjugate()


def audit_source():
    """Cancel seams exactly, including discarded boundary triangles."""
    cells = list(rhombs)
    for _,a,b,c in unmatched:
        cells.append([a,b,c] if sign(cross(b-a,c-a)) > 0 else [a,c,b])
    for p in cells:
        for a,b in edges(p):
            assert all(sign(cross(b-a,c-a)) > 0 for c in p if c != a and c != b)
    counts = Counter(e for p in cells for e in edges(p))
    assert all(n == 1 for n in counts.values())
    exposed = [(a,b) for a,b in counts if (b,a) not in counts]
    for a,b in exposed:
        assert any(onseg(a,x,y) and onseg(b,x,y) and sign(dot(b-a,y-x)) > 0
                   for x,y in edges(outer))
    assert sum(cross(a,b) for a,b in exposed) == sum(cross(a,b) for a,b in edges(outer))


def unit_angle(i, j):
    p = rhombs[i]
    v = (p[(j-1)%4]-p[j])/(p[(j+1)%4]-p[j])
    return next(m for m in range(1, 5) if w**m == v)


def contact_census(phase):
    counts = Counter()
    witnesses = {}
    for pair in seams.values():
        if len(pair) == 1:
            continue
        (i,j),(k,l) = pair
        if color[rhombs[i][j]] != phase:
            (i,j),(k,l) = (k,l),(i,j)
        assert rhombs[i][j] == rhombs[k][(l+1)%4]
        assert rhombs[i][(j+1)%4] == rhombs[k][l]
        # Long 0 starts at source angle m, short 1 ends at n.
        code = (unit_angle(i,j), unit_angle(k,(l+1)%4))
        counts[code] += 1
        witnesses.setdefault(code, [i,j,k,l])
    assert set(counts) == CONTACTS and sum(counts.values()) == 815
    return [[m,n,counts[m,n],*witnesses[m,n]] for m,n in sorted(counts)]


def pentagon(a, u, v):
    return (a, a+u*z, a+u, a+u+v*(1-z), a+v*z)


def edges(p):
    return zip(p, p[1:]+p[:1])


def gram_word(p):
    """Edge squared lengths and corner diagonal squares under both senses."""
    def words(t):
        return tuple((norm(b-a),norm(t[(i+2)%5]-a)) for i,(a,b) in enumerate(edges(t)))
    return frozenset(words(t[i:]+t[:i]) for t in (p,p[::-1]) for i in range(5))


ref = [pentagon(K(0), K(1), w**m) for m in (1, 2)]
words = [gram_word(p) for p in ref]
assert words[0] != words[1]


def verify(p, kind):
    for a,b in edges(p):
        assert all(sign(cross(b-a,c-a)) > 0 for c in p if c != a and c != b)
    key = tuple((norm(b-a),norm(p[(i+2)%5]-a)) for i,(a,b) in enumerate(edges(p)))
    assert key in words[kind]


def torus(kind):
    v = w**(1+kind)
    basis = (1+v, v-1)
    faces = [pentagon(a,u,t) for a,u,t in
             ((K(0), K(1), v), (1+v, K(-1), -v), (K(2), v, K(-1)), (1+v, -v, K(1)))]
    for p in faces:
        verify(p, kind)
    assert sum(cross(a,b) for p in faces for a,b in edges(p)) == 2*cross(*basis)
    # Pair exact lifted edges under lattice translations.
    def key(a,b):
        x,y = basis
        uv = (cross(a,y)/cross(x,y), cross(x,a)/cross(x,y))
        r,s = (AA(emb(t)).floor() for t in uv)
        return a-r*x-s*y,b-a
    assert (Counter(key(a,b) for p in faces for a,b in edges(p)) ==
            Counter(key(b,a) for p in faces for a,b in edges(p)))
    return basis,faces


def source_patch():
    faces = []
    kinds = []
    for pair in seams.values():
        if len(pair) == 1:
            continue
        i,j = next((i,j) for i,j in pair if color[rhombs[i][j]] == 0)
        p = rhombs[i]
        face = pentagon(p[j],p[(j+1)%4]-p[j],p[(j-1)%4]-p[j])
        verify(face,rh[i][0])
        faces.append(face)
        kinds.append(rh[i][0])
    return faces,kinds


def distance2(a,b):
    t = -dot(a,b-a)/norm(b-a)
    if sign(t) < 0:
        return norm(a)
    if sign(t-1) > 0:
        return norm(b)
    return norm(a+t*(b-a))


def patch_metrics(faces,kinds):
    directed = {(a,b): i for i,p in enumerate(faces) for a,b in edges(p)}
    assert len(directed) == 5*len(faces)
    boundary = [(a,b) for a,b in directed if (b,a) not in directed]
    assert any(K(0) in p for p in faces)
    r2 = min((distance2(a,b) for a,b in boundary), key=lambda x:AA(emb(x)))
    diameter2 = max((norm(a-b) for p in ref for a,b in combinations(p,2)),
                    key=lambda x:AA(emb(x)))
    # Exact translation classes of full one-edge coronas. The centroid of
    # the central pentagon is the distinguished origin.
    coronas = Counter()
    for i,p in enumerate(faces):
        if not all((b,a) in directed for a,b in edges(p)):
            continue
        center = sum(p)/5
        cells = [i]+[directed[b,a] for a,b in edges(p)]
        coronas[frozenset((kinds[j],frozenset(x-center for x in faces[j])) for j in cells)] += 1
    assert sign(r2)>0
    return dict(pentagons=len(faces), by_kind=[kinds.count(i) for i in range(2)],
                boundary_sides=len(boundary), radius2=vec(r2), diameter2=vec(diameter2),
                depth2=vec(r2/diameter2), edge_coronas=sum(coronas.values()),
                translation_classes=len(coronas), largest_multiplicity=max(coronas.values())), float(AA(emb(r2/diameter2)).sqrt())


@lru_cache(maxsize=None)
def project(a):
    t = complex(emb(a))
    return [round(t.real,10),round(t.imag,10)]


def polygons(faces):
    return [[project(a) for a in p] for p in faces]


def write_or_check(path, data, indent=None):
    f = Path(path)
    if "--write" in sys.argv:
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(json.dumps(data,indent=indent,ensure_ascii=False)+"\n")
    else:
        assert json.loads(f.read_text()) == data, path


def compare_catalog(atlas):
    """Report similar existing five-sided faces for inspection only."""
    from math import dist
    def shape(p):
        ds = sorted(dist(a,b)**2 for a,b in combinations(p,2))
        return [d/ds[-1] for d in ds]
    probes = [shape(row["faces"][0]) for row in atlas]
    for path in sorted(Path("atlas/catalog").glob("*.json")):
        if path.name == "penrose-spokes.json":
            continue
        for row in json.loads(path.read_text()):
            for p in row["faces"]:
                if len(p) == 5 and any(dist(shape(p),sig)<1e-5 for sig in probes):
                    print("Check possible similar pentagon",row["id"])


def main():
    audit_source()
    report = dict(field="Q(w), w=exp(i*pi/5), coefficients ascending", apex=vec(z),
                  contact_fields="m n count i j k l", contacts=[contact_census(s) for s in (0,1)])
    report["enumeration"] = []
    for name,counts,survivors in enumerate_patterns():
        assert len(survivors) == (8 if name == "same isosceles" else 0)
        report["enumeration"].append([name,dict(counts),len(survivors)])
    report["reference_pentagons"] = [[vec(a) for a in p] for p in ref]
    atlas = []
    grids = []
    doc = "research/searches/penrose-spoke-transfer.md"
    for k in (0,1):
        m = 36*(k+1)
        basis,faces = torus(k)
        label = f"{m}° pentagon"
        note = ("A common isosceles triangle crosses each rhomb edge. Alternating the cuts on a "
                f"grid of {m}° rhombs uses only one of the two pentagons.")
        atlas.append(dict(id=f"penrose-spoke-{m}-pentagon-alone",name=f"Penrose seam · {label} alone",
                          group="One pentagon",category="Omission",doc=doc,
                          basis=list(map(project,basis)),faces=polygons(faces),
                          kinds=[0]*4,note=note,details=note))
        patch = [tuple(a+i*basis[0]+j*basis[1] for a in p)
                 for i,j in product(range(-2,3),repeat=2) for p in faces]
        grids.append(dict(name=f"{label} alone",faces=polygons(patch),legend=[label],
                          kinds=[0]*len(patch),note=note))
    compare_catalog(atlas)
    faces,kinds = source_patch()
    metrics,depth = patch_metrics(faces,kinds)
    report["patch"] = metrics
    print(metrics,"depth",depth)
    selection = [i for i,p in enumerate(faces) if sign(norm((p[0]+p[2])/2)-25) < 0]
    crop = dict(name="Penrose patch",faces=polygons([faces[i] for i in selection]),
                kinds=[kinds[i] for i in selection],legend=["36° pentagon","72° pentagon"],
                note=f"Showing {len(selection)} of {len(faces)} pentagons, selected by diagonal midpoint within radius 5. Each pentagon straddles a rhomb edge.")
    from penrose_three_roles import STARS
    rings = []
    remaining = (498351,2499,14,4,0)
    for pos,(i,description) in enumerate(zip((417,416,419,410),STARS,strict=True)):
        j = next(t for t in (0,1) if color[rhombs[i][t]] == 0)
        cells = [i]
        kinds = [unit_angle(i,j)-1]
        for offset in range(4):
            edge = frozenset((rhombs[i][(j+offset)%4],rhombs[i][(j+offset+1)%4]))
            neighbor,k = next((p,q) for p,q in seams[edge] if p!=i)
            cells.append(neighbor)
            base = (k+1)%4 if color[rhombs[neighbor][k]] else k
            kinds.append(unit_angle(neighbor,base)-1)
        assert tuple(x+1 for x in kinds)==description
        order = " · ".join(str(36*(x+1))+"°" for x in kinds)
        rings.append(dict(name=f"Test {pos+1} · {remaining[pos+1]:,} left",
                          faces=polygons([rhombs[t] for t in cells]), kinds=kinds,
                          legend=["36° start","72° start","108° start","144° start"],
                          note=f"Three triangular roles. {remaining[pos]:,} → {remaining[pos+1]:,} assignments. "
                               f"Start angles for the center and its four neighbors in counterclockwise order are {order}."))
    exp = dict(id="penrose-spoke-transfer",name="Pentagons across Penrose seams",
               date="2026-12-18",mechanism="Rhomb recomposition",status="periodic-escape",evidence="exact",
               caption="Across 815 Penrose seams, two pentagons emerge. Each also tiles a periodic grid alone.",
               summary="Can a pentagon spanning two rhombs inherit the matching rules of a Penrose tiling?",
               outcome="With one designated triangular piece per shape, the contact equations force a common isosceles triangle. Each pentagon then tiles a periodic grid alone.",
               depth=f"The full patch covers a disk centered at the origin with radius {depth:.2f} tile diameters.",
               diversity=f"{metrics['translation_classes']} neighborhoods up to translation among {metrics['edge_coronas']} pentagons with all five edge neighbors.",
               symmetry="Each shape admits a periodic tiling with four pentagons per cell.",
               sources=[dict(label="Construction and obstruction",path=doc),
                        dict(label="Four neighborhood tests",path="research/searches/penrose-three-roles.md"),
                        dict(label="Exact measurements",path="research/certificates/penrose-spoke-transfer.json")],
               related=atlas[0]["id"], patches=[crop,*grids,*rings])
    write_or_check("research/certificates/penrose-spoke-transfer.json", report, 2)
    write_or_check("atlas/catalog/penrose-spokes.json",atlas)
    write_or_check("atlas/experiments/catalog/penrose-spokes.json",[exp])


if __name__ == "__main__":
    main()
