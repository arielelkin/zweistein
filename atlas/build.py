"""Audit edge contacts in the plane lift and prepare proper periodic graph colors."""
import json, math, re, sys
from pathlib import Path
import numpy as np
from itertools import product
if __package__:
    from . import dashboard
    from .experiments.build import records
else:
    import dashboard
    from experiments.build import records

ROOT = Path(__file__).resolve().parent
def cross(x,y):return x[0]*y[1]-x[1]*y[0]
def color(edges,n):
    best=None
    for w,h in [(1,1),(2,1),(1,2),(2,2),(3,1),(1,3),(3,3),(4,4),(5,5)]:
        adj=[set() for _ in range(w*h*n)]
        def idx(i,m,b):return ((b%h)*w+(m%w))*n+i
        for i,j,dx,dy in edges:
            for a,b in product(range(w),range(h)):
                u,v=idx(i,a,b),idx(j,a+dx,b+dy)
                adj[u].add(v);adj[v].add(u)
        if any(i in a for i,a in enumerate(adj)):continue
        states=[-1]*len(adj);avail=set(range(len(adj)));blocked=[set() for _ in adj]
        while avail:
            u=max(avail,key=lambda i:(len(blocked[i]),len(adj[i]),-i))
            c=next(k for k in range(len(adj[u])+1) if k not in blocked[u]);states[u]=c;avail.remove(u)
            for v in adj[u]:blocked[v].add(c)
        assert all(states[u]!=states[v] for u,s in enumerate(adj) for v in s)
        score=(max(states)+1,len(states))
        if best is None or score<best[0]:best=(score,[w,h,states])
        if score[0]<=2 or (w==h==3 and best and best[0][0]<=4):break
    if not best:raise ValueError("could not color torus")
    return best[1]
def audited(e):
    B=np.array(e["basis"],float);sc=math.sqrt(abs(np.linalg.det(B))); B/=sc; inv=np.linalg.inv(B)
    faces=[];area=0
    for poly in e["faces"]:
        p=np.array(poly,float)/sc
        if np.linalg.norm(p[-1]-p[0])<1e-10:p=p[:-1]
        ar=sum(cross(x,y) for x,y in zip(p,np.roll(p,-1,axis=0)))/2
        if ar<0:p=p[::-1];ar=-ar
        area+=ar;p=p-np.floor(p.mean(axis=0)@inv)@B;faces.append(p)
    assert abs(area-1)<2e-6,f"area ratio {area}"
    assert len(faces)==len(e["kinds"])
    bounds=[[(min(axis),max(axis)) for axis in (p@inv).T] for p in faces]
    pieces=[[[] for x in p] for p in faces];adj=set();eps=1e-7
    segments=[]
    for p in faces:
        ss=[]
        for a,b in zip(p,np.roll(p,-1,axis=0)):
            v=b-a;length=np.linalg.norm(v);assert length>eps/10
            ss.append((a,v/length,length))
        segments.append(ss)
    for i,ps in enumerate(segments):
        for j,qs in enumerate(segments):
            rng=[range(math.ceil(al-bh-eps),math.floor(ah-bl+eps)+1) for (al,ah),(bl,bh) in zip(bounds[i],bounds[j])]
            for m,n in product(*rng):
                if (i,0,0)==(j,m,n):continue
                t=m*B[0]+n*B[1]
                for k,(a,u,l) in enumerate(ps):
                    for b,v,s in qs:
                        if u@v>-.9999999 or abs(cross(u,v))>eps:continue
                        d=b+t-a
                        if abs(cross(d,u))>eps:continue
                        q=d@u;end=min(l,q);start=max(0,q-s)
                        if end-start>eps:
                            pieces[i][k].append((start,end));adj.add(min((i,j,m,n),(j,i,-m,-n)))
    for i,ss in enumerate(pieces):
        for k,ranges in enumerate(ss):
            tip=0
            for a,b in sorted(ranges):
                assert abs(a-tip)<eps*4,(i,k,"unmatched edge",a,tip)
                tip=b
            assert abs(tip-segments[i][k][2])<eps*4,(i,k,"open seam",tip,segments[i][k][2])
    def plain(a):return np.round(a,10).tolist()
    e.update(faces=[plain(p) for p in faces],basis=plain(B),graph=color(adj,len(faces)))
    return e

def main(output):
    entries = []
    ids = {"multiplier-junctions", "sphinx-substitution-plane", "sphinx-triangle-trapezoid-plane", "staggered-fibonacci-voronoi", "golden-stripe-hexagons"}
    catalogs = sorted((ROOT / "catalog").glob("*.json"))
    catalogs.append(ROOT.parent / "research/certificates/oblique-frontier-atlas.json")
    catalogs.append(ROOT.parent / "research/certificates/sphinx-sliding-slot-atlas.json")
    catalogs.extend(ROOT.parent / "research/certificates" / name
                    for name in ("unit-projection-motif.json", "unit-projection-beta.json"))
    for path in catalogs:
        for record in json.loads(path.read_text()):
            ident = record["id"]
            if ident in ids or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident):
                raise ValueError(f"{path}: invalid or duplicate ID {ident}")
            ids.add(ident)
            if not (ROOT.parent / record["doc"].split("#")[0]).is_file():
                raise ValueError(f"{ident}: missing source {record['doc']}")
            try:
                entry = audited(record)
            except Exception as exc:
                raise ValueError(f"{ident}: failed geometry check") from exc
            if ident == "q6-reflected-type-2-pentagon-alone":
                entry["verifier"] = (ROOT.parent / "research/reviews/changed-angle-q6-type2-cell.sage").read_text()
            entries.append(entry)
    # Keep the original thirteen opening exhibits and their historic order.
    entries[13:] = sorted(entries[13:], key=lambda e: (
        e["group"] in ("Boundary-word hexagons", "Kite-grid controls", "Oblique frontier tilings", "Oblique frontiers"),
        e["group"] == "Boundary-word hexagons" and len(set(e["kinds"])) == 1,
    ))
    def read(name):
        return (ROOT / name).read_text()
    experiments = records()
    dashboard.check_experiments(experiments, ids)
    def embedded(name, value):
        data = json.dumps(value, separators=(",", ":"), ensure_ascii=False,
                          allow_nan=False).replace("<", r"\u003c")
        return f'<script id="{name}" type="application/json">{data}</script>'

    styles = "\n".join(map(read, ("style.css", "dashboard.css", "results.css", "experiments/style.css")))
    scripts = "\n".join(map(read, ("fibonacci.js", "golden.js", "sphinx.js", "multiplier.js", "view.js", "experiments/view.js", "attribution.js", "results.js", "dashboard.js")))
    # Carry the actual proof text even when the research branch is unpublished.
    documents = {e["doc"].split("#")[0] for e in entries}
    documents.update(src["path"].split("#")[0] for e in experiments for src in e["sources"])
    documents.update(re.findall(r"arielelkin/zweistein/blob/main/([\w./-]+\.md)", scripts + read("dashboard.html")))
    documents.update("research/" + path for path in re.findall(
        r'"((?:lemmas|reviews|searches|literature)/[\w.-]+\.md)"', read("results.js")))
    snapshot = dashboard.snapshot(ids)
    documents.add(snapshot["q6"]["review"])
    audit = dashboard.result_audit()
    for excerpt in audit["chapters"].values():
        documents.update(re.findall(r"arielelkin/zweistein/blob/main/([\w./-]+\.md)", excerpt))
    documents.update(re.findall(r'"(research/[\w./-]+\.md)"', scripts))
    documents.add("research/lemmas/obtuse-three.md")
    # Keep the entire first two layers of the rank argument accessible offline.
    from posixpath import dirname, normpath
    frontier = {"research/lemmas/eight-length-rank.md"}
    for _ in range(2):
        frontier = {normpath(dirname(path)+"/"+target)
                    for path in frontier
                    for target in re.findall(r"\]\(([.\w/-]+\.md)", (ROOT.parent / path).read_text())}
        documents.update(dashboard.source(path) for path in frontier)
    texts = {path: (ROOT.parent / path).read_text() for path in sorted(documents) if path.endswith(".md")}
    html = (
        read("header.html").replace("<!-- ATLAS_CSS -->", styles)
        + read("dashboard.html")
        + read("results.html")
        + '<div id="experiments" hidden>' + read("experiments/body.html") + '</div>'
        + '<div id="verified" hidden>' + read("body.html") + '</div></main>'
        + embedded("data", entries) + embedded("experiments-data", experiments)
        + embedded("documents", texts)
        + embedded("snapshot", snapshot)
        + embedded("source-audit", audit)
        + "<script>\n" + scripts + "\n</script></body></html>"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html)
    print(f"Built {len(ids)} verified tilings and {len(experiments)} experiments in {output}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with geometry assertions enabled")
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dist/index.html"))
