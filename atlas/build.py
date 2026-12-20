"""Audit edge contacts in the plane lift and prepare proper periodic graph colors."""
import hashlib, json, math, re, shutil, sys
from pathlib import Path
import numpy as np
from itertools import product
if __package__:
    from . import dashboard, papers
    from .experiments.build import records
else:
    import dashboard, papers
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
    source = ROOT / "zweistein-preview.png"
    preview = output.with_name(source.name)
    # A custom HTML target may sit beside the source image itself.
    if output.resolve() == preview.resolve() or (output.exists() and output.samefile(source)):
        raise ValueError("Choose separate paths for the page and preview image")
    entries = []
    ids = {"switch-heptagon", "switch-hat", "multiplier-junctions", "sphinx-substitution-plane", "sphinx-triangle-trapezoid-plane", "staggered-fibonacci-voronoi", "golden-stripe-hexagons"}
    catalogs = sorted((ROOT / "catalog").glob("*.json"))
    catalogs.append(ROOT.parent / "research/certificates/oblique-frontier-atlas.json")
    catalogs.append(ROOT.parent / "research/certificates/sphinx-sliding-slot-atlas.json")
    catalogs.append(ROOT.parent / "research/certificates/quarter-notch.json")
    catalogs.append(ROOT.parent / "research/certificates/regular-needle.json")
    hat = ROOT.parent / "research/certificates/switch-hat.json"
    catalogs.append(hat)
    glide = ROOT.parent / "research/certificates/three-angle-right-glide-strips-atlas.json"
    annulus = ROOT.parent / "research/certificates/three-angle-right-crossed-annulus-atlas.json"
    catalogs.extend((glide, annulus))
    catalogs.extend(ROOT.parent / "research/certificates" / name
                    for name in ("unit-projection-motif.json", "unit-projection-beta.json"))
    binary = ROOT.parent / "research/certificates/obtuse-binary-closure-drawings.json"
    filler = ROOT.parent / "research/certificates/golden-filler-cells.json"
    deformed = ROOT.parent / "research/certificates/golden-filler-deformed.json"
    short = ROOT.parent / "research/certificates/golden-filler-short-side-3.json"
    cairo = ROOT.parent / "research/certificates/cairo-ring-drawings.json"
    repeated = ROOT.parent / "research/certificates/cairo-repeated-drawings.json"
    isolated = ROOT.parent / "research/certificates/three-angle-right-isolated-motif.json"
    opposite = ROOT.parent / "research/certificates/opposite-cut-overlapping-lengths.json"
    wheel = ROOT.parent / "research/certificates/opposite-cut-singleton-wheel.json"
    catalogs.extend((binary, filler, deformed, short, cairo, repeated, isolated, opposite, wheel))
    exhibits = {binary, filler, deformed, short, cairo, repeated, isolated, opposite, wheel, glide, annulus}
    exhibit_docs = set()
    repeated_notes = {
        "232-1-0": "Each A has two T-junctions on its sides. Half the B tiles have one each.",
        "232-1-1": "Only B has T-junctions on its sides. Half the B tiles have two each and the others have one.",
        "236-11-0": "Each A has three T-junctions on its sides. Only two of the six B tiles have any.",
        "455-0-0": "Each B has one T-junction on its sides. Compare 455-0-1, where A takes that role.",
        "455-0-1": "Each A has one T-junction on its sides. Compare 455-0-0, where B takes that role.",
        "522-8-0": "Each A and half the B tiles have one T-junction apiece on their sides.",
        "523-1-0": "All the T-junctions lie on the sides of A. Four A tiles have two each and four have one.",
        "523-1-1": "Each B has two T-junctions on its sides. Four A tiles have one each.",
        "356-34-0": "The two B tiles carry all six T-junctions on their sides, three apiece.",
        "356-34-1": "Every tile has one T-junction on its sides. Compare 356-34-0, where B carries all six.",
        "357-5-0": "All eight T-junctions lie on the sides of A. Two A tiles have two each, four have one and two have none.",
        "357-10-0": "Both B tiles and six of the eight A tiles have one T-junction apiece on their sides.",
        "357-10-2": "Each B has three T-junctions on its sides. Two A tiles have one each.",
        "359-18-0": "This three-tile repeat contains two copies of A and one of B. Each has one T-junction on its sides.",
    }
    cairo_notes = {
        "239": "This sample uses b = 1/2 in the lower interval of case 239. Compare case 906 to see the same ten tiles change shape while keeping their neighbors.",
        "906": "The ten tiles meet just as in case 239. Here b = (21√3 + 16)/97 changes the side lengths of both pentagons.",
        "575": "Twelve of the sixteen pentagons in the repeat each have one such junction on a side.",
        "759": "Eight of the twenty pentagons each have two such junctions on their sides.",
        "46": "At b = 3/4, two pentagons in the repeat each have two such junctions and four others each have one.",
        "49": "At b = 1/4, just two pentagons in the repeat carry all six such junctions, three apiece.",
    }
    for path in catalogs:
        raw = json.loads(path.read_text())
        if path == hat:
            raw = raw["repeat"]
        for record in ([raw] if isinstance(raw, dict) else raw):
            if path in (opposite, wheel):
                witness = record["witness"]
                record = dict(
                    id=witness["candidate"],
                    basis=witness["period_vectors"],
                    faces=[tile["polygon"] for tile in witness["placements"]],
                    kinds=[tile["species"] for tile in witness["placements"]],
                )
            if path == wheel:
                record.update(
                    name="Opposite cuts · one hexagon",
                    group="One hexagon",
                    doc="research/lemmas/opposite-cut-symbolic-hexagonal-reduction.md",
                    details=(
                        "Find a vertical side of length 7, the longest side of the hexagon. "
                        "A half-turn about its midpoint takes one tile to its neighbor. "
                        "This pair repeats in both directions using only the second "
                        "hexagon from the wheel test."
                    ),
                )
            if path == opposite:
                record.update(
                    name="Opposite cuts · equal lengths",
                    group="Two hexagons",
                    doc="research/lemmas/opposite-cut-mixed-contact-filter.md",
                    details=(
                        "Both hexagons have horizontal, vertical and slanted sides of length 5. "
                        "A slanted side could match a horizontal or vertical one by length alone. "
                        "Checking the corners at both ends rules out all 24 such arrangements "
                        "in the whole-edge test."
                    ),
                )
            if path == isolated:
                record.update(
                    id="right-pentagon-isolated-angle",
                    name="Right pentagons · two corner orders",
                    group="Pentagons",
                    doc="research/searches/three-angle-right-isolated-corona.md",
                    details=(
                        "Find the widest corner (6π/7) on each pentagon. On A it sits "
                        "between the two right angles. On B its neighbors are a right "
                        "angle and a 4π/7 angle. This eight-tile repeat works for the "
                        "specific side lengths in the proof."
                    ),
                )
            if path == repeated:
                case = record["id"].removeprefix("cairo-repeat-")
                record.update(
                    name=f"Cairo · repeated arms {case}",
                    group="Two pentagons",
                    doc="research/lemmas/cairo-repeated.md",
                    details=(
                        "The four sides that touch right angles are the arms. "
                        "Pentagon B has at least two arms of equal length. " + repeated_notes[case]
                    ),
                )
            if path == cairo:
                case = record["id"].split("-")[-1]
                record.update(
                    name=f"Cairo ring · case {case}",
                    group="Two pentagons",
                    doc="research/lemmas/cairo-ring.md",
                    details=(
                        "Both pentagons have two right angles and three 120° angles. "
                        "Look for T-junctions where two right angles meet the interior "
                        "of a side. " + cairo_notes[case]
                    ),
                )
            if path == short:
                record.update(
                    name="Golden filler · tiny seventh side",
                    group="Pentagon + heptagon",
                    doc="research/searches/golden-filler-corona-extension.md",
                    details=(
                        "The heptagon can look like a hexagon. Its shortest side is "
                        "only 0.085% of its longest. The close-up shows the two corners "
                        "at the ends of that seventh side."
                    ),
                )
            if path == filler:
                length = {"golden-filler-2": "√5", "golden-filler-3": "2"}[record["id"]]
                record.update(
                    name=f"Golden filler · long side {length}",
                    group="Regular pentagon pairs",
                    doc="research/reviews/golden-filler-partial.md",
                    details=(
                        "Take a pentagon side as one unit. Look for the point where a "
                        "pentagon corner meets the long side of a heptagon. "
                        "The pentagon covers one unit of that side. A second heptagon "
                        f"shares the remaining {'√5 − 1 units' if length == '√5' else 'unit'}."
                    ),
                )
            if path == deformed:
                length = {"golden-filler-deformed-2": "√5 + 0.001",
                          "golden-filler-deformed-3": "2.001"}[record["id"]]
                record.update(
                    name=f"Deformed golden filler · {length}",
                    group="Pentagon + heptagon",
                    doc="research/reviews/golden-filler-deformation.md",
                    details=(
                        "The pentagon keeps all five angles at 108°, but its sides now "
                        "have three lengths. The difference is too small to see at this scale. "
                        "Take the shortest pentagon side as one unit. The longest heptagon "
                        f"side measures {length} units, up by 0.001 from the original golden filler."
                    ),
                )
            if path == binary:
                pentagon, heptagon = record["words"]
                minimum = (
                    "Every tiling with these shapes has a smallest repeat of 16 tiles."
                    if record["index"] == 45 else "A smaller repeat may exist."
                )
                long_sides = "one long side" if pentagon.count("1") == 1 else "two long sides"
                record.update(
                    id=f"obtuse-binary-{pentagon}-{heptagon}",
                    name=f"Two lengths · {pentagon} / {heptagon}",
                    group="Obtuse pentagons and heptagons",
                    doc="research/lemmas/obtuse-binary-closure.md",
                    details=(
                        "Read around the pentagon first, then the heptagon. "
                        "A 0 marks a short side and a 1 marks a long side. "
                        f"In row {record['index']} the pentagon has {long_sides}."
                        " This repeat works for the specific lengths and "
                        f"angles in the proof. {minimum}"
                    ),
                )
            if path in exhibits:
                exhibit_docs.add(record["doc"].split("#")[0])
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

    styles = "\n".join(map(read, ("style.css", "dashboard.css", "results.css", "explore.css", "experiments/style.css", "story.css")))
    scripts = "\n".join(map(read, ("fibonacci.js", "golden.js", "sphinx.js", "multiplier.js", "hat.js", "view.js", "zweistein.js", "../research/searches/infinite-hat.js", "../research/searches/hat-colors.js", "explore.js", "experiments/view.js", "attribution.js", "result-geometry.js", "results.js", "story-geometry.js", "story.js", "dashboard.js")))
    # Carry the actual proof text even when the research branch is unpublished.
    documents = {e["doc"].split("#")[0] for e in entries}
    documents.update(src["path"].split("#")[0] for e in experiments for src in e["sources"])
    documents.update(re.findall(r"arielelkin/zweistein/blob/main/([\w./-]+\.md)", scripts + read("dashboard.html") + read("explore.html")))
    documents.update("research/" + path for path in re.findall(
        r'"((?:lemmas|reviews|searches|literature|proofs)/[\w.-]+\.md)"', read("results.js")))
    # The search is a top-level article. Its relative research links use the
    # same saved proof reader as the rest of the site.
    story = papers.typeset(read("../writeup.md")).replace('href="https://zweistein.arivibes.com/#', 'href="#')
    docs = re.findall(r'href="(?:https://github.com/arielelkin/zweistein/blob/main/)?([\w./-]+\.md)(?=[#"])', story)
    documents.update(dashboard.source(path) for path in docs)
    story_figures = {path: (ROOT.parent / dashboard.source(path)).read_text()
                     for path in re.findall(r'src="(research/figures/trajectory-[\w-]+\.svg)"', story)}
    snapshot = dashboard.snapshot(ids)
    documents.add(snapshot["q6"]["review"])
    audit = dashboard.result_audit()
    for excerpt in audit["chapters"].values():
        documents.update(re.findall(r"arielelkin/zweistein/blob/main/([\w./-]+\.md)", excerpt))
    documents.update(re.findall(r'"(research/[\w./-]+\.md)"', scripts))
    documents.add("research/lemmas/obtuse-three.md")
    # Keep linked proof steps accessible offline.
    from posixpath import dirname, normpath
    frontier = {"research/lemmas/" + name + ".md" for name in (
        "eight-length-rank", "two-angle-pentagon-pairs", "three-angle-pentagon-finite-reduction",
        "opposite-mark-mixed", "zero-perimeter-perturbation", "finite-tileability-relations",
        "hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15",
        "pentagon-y-unrestricted-2026-10-15", "y-pentagon-parameter-family-2026-10-15")}
    frontier.update(exhibit_docs)
    visited = set()
    while frontier:
        documents.update(dashboard.source(path) for path in frontier)
        visited.update(frontier)
        frontier = {normpath(dirname(path)+"/"+target)
                    for path in frontier
                    for target in re.findall(r"\]\(([.\w/-]+\.md)", (ROOT.parent / path).read_text())} - visited
    texts = {path: (ROOT.parent / path).read_text() for path in sorted(documents) if path.endswith(".md")}
    motif = json.loads((ROOT.parent / "research/certificates/unrestricted-obtuse-motifs.json").read_text())["drawings"][0]
    witness = json.loads((ROOT.parent / "research/certificates/sphinx-periodic-approximants.json").read_text())
    html = (
        read("header.html").replace("<!-- ATLAS_CSS -->", styles)
        + read("dashboard.html")
        + read("results.html")
        + read("story.html")
        + read("explore.html")
        + '<div id="experiments" hidden>' + read("experiments/body.html") + '</div>'
        + '<div id="verified" hidden>' + read("body.html") + '</div></main>'
        + '<footer class="project-credit"><span>A project by <a href="https://arivibes.com/">Ariel Elkin</a> and his AI collaborators.</span></footer>'
        + embedded("data", entries) + embedded("experiments-data", experiments)
        + embedded("paper-digests", {path: hashlib.sha256(text.encode()).hexdigest() for path, text in texts.items()})
        + embedded("paper-pages", papers.render_all(texts))
        + embedded("proof-figures", {path: (ROOT.parent / path).read_text()
            for path in ["research/figures/multiplier-junctions.svg",
                         *("research/figures/zweistein-" + name + ".svg"
                           for name in ("parent", "contact", "coincidences", "window"))]})
        + embedded("heptagon-window", json.loads((ROOT.parent / "research/certificates/heptagon-window.json").read_text()))
        + embedded("hat-window", json.loads((ROOT.parent / "research/certificates/switch-drawing.json").read_text()))
        + embedded("story-page", story) + embedded("story-figures", story_figures)
        + embedded("snapshot", snapshot)
        + embedded("source-audit", audit)
        + embedded("length-motif", {k: motif[k] for k in ("basis", "faces")})
        + embedded("star-witness", dict(stars=witness["stars"], **witness["drawing"]))
        + "<script>\n" + scripts + "\n</script></body></html>"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    if not preview.exists() or not preview.samefile(source):
        if preview.is_symlink() or (preview.exists() and preview.stat().st_nlink > 1):
            raise ValueError("Preview output would overwrite a linked file")
        shutil.copyfile(source, preview)
    output.write_text(html)
    print(f"Built {len(ids)} verified tilings and {len(experiments)} experiments in {output}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with geometry assertions enabled")
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dist/index.html"))
