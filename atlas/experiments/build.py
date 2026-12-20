"""Load documented experiments and project saved exact coordinates for display."""

import cmath
from collections import Counter
from fractions import Fraction
import json
from math import isfinite, pi, sqrt
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CERT = "research/certificates/"
SEARCH = "research/searches/"
PILOT = "research/discovery/runs/smith-pilot-2026-12-01/"


def read(path):
    return json.loads((REPO / path).read_text())


def real(value):
    return float(Fraction(value))


def power_basis(coefficients, root):
    return sum(real(coefficient) * root**i for i, coefficient in enumerate(coefficients))


def polynomial(expression, variables):
    """Project the short sums of monomials used in the certificates."""
    result = 0
    for term in re.findall(r"[+-]?[^+-]+", expression.replace(" ", "")):
        coefficient = 1
        if term.startswith(("+", "-")):
            coefficient = -1 if term[0] == "-" else 1
            term = term[1:]
        for factor in term.split("*"):
            match = re.fullmatch(r"([a-zA-Z0-9()]+)(?:\^(\d+))?(?:/(\d+))?", factor)
            if match and match[1] in variables:
                coefficient *= variables[match[1]] ** int(match[2] or 1) / int(match[3] or 1)
            else:
                coefficient *= real(factor)
        result += coefficient
    return result


def display_patch(name, faces, kinds, legend, note=""):
    return {
        "name": name,
        "faces": [[[round(x, 10), round(y, 10)] for x, y in face] for face in faces],
        "kinds": kinds,
        "legend": legend,
        "note": note,
    }


def xy(z):
    return (z.real, z.imag)


def crown_patches():
    rows = read(CERT + "regular-pentagon-three-length-second-coronas.json")
    witness = read(CERT + "regular-pentagon-three-length-base-4.json")
    row = rows[witness["row"] - 1]
    root = cmath.exp(pi * 1j / 10)

    def rays(angles):
        heading = 0
        result = [1]
        for angle in angles[1:]:
            heading = (heading + 10 - angle) % 20
            result.append(root**heading)
        return result

    def trace(headings, lengths):
        vertices = [0j]
        for ray, length in zip(headings, lengths):
            vertices.append(vertices[-1] + ray * length)
        if abs(vertices.pop()) > 1e-10:
            raise ValueError("unclosed crown prototile")
        return vertices

    headings = rays(row["angle_word"])
    classes = row["length_classes"]
    u, v, t = [sum(ray for ray, kind in zip(headings, classes) if kind == i) for i in range(3)]

    def det(x, y):
        return (x.conjugate() * y).imag

    lengths = [1, -det(u, t) / det(v, t), -det(v, u) / det(v, t)]
    native = [trace(rays([6] * 5), [1] * 5), trace(headings, [lengths[k] for k in classes])]

    def project(name, poses, note):
        placed = [native[0]]
        kinds = [0]
        for kind, mirror, heading, parent, corner, own in poses:
            face = native[kind]
            if mirror:
                face = [z.conjugate() for z in reversed(face)]
            anchor = placed[parent][corner]
            placed.append([anchor + (z - face[own]) * root**heading for z in face])
            kinds.append(kind)
        return display_patch(name, [list(map(xy, face)) for face in placed],
                             kinds, ["Regular pentagon", "Hexagon"], note)

    return [
        project("Single-contact growth", witness["anchored_poses"],
                "The run began with one hexagon on the root pentagon and reached 161 tiles."),
        project("Prescribed first crown", row["anchored_poses"][:5],
                "The originally prescribed first ring was independently excluded. "
                "Growing from one starting contact bypassed that ring."),
    ]


def sliding_patches():
    result = []
    for path, key, name, note in [
        ("voronoi-sliding-seam-angular-growth-2026-12-01.json", "placements",
         "Angularly admissible growth", "Seven tiles have all geometric corner stars closed."),
        ("voronoi-sliding-macro-seam-2026-12-01.json", "double",
         "Two six-tile parents", "Side-cover constraints force these parents in any plane extension."),
    ]:
        rows = read(CERT + path)[key]
        faces = [[(real(x), sqrt(3) * real(y)) for x, y in p["polygon"]] for p in rows]
        result.append(display_patch(name, faces, [p["tile"] for p in rows], ["Pentagon P", "Pentagon Q"], note))
    return result


def kite_outline(cells):
    """Follow the boundary of one connected kite-mesh mask, with inside edges removed."""
    # The mesh uses Euclidean points (x, sqrt(3)*y) with these six-fold lattice coordinates.
    counts = Counter()
    directed = []
    for i, j, orientation, corner in cells:
        x, y = 12 * i + 6 * j, 6 * j
        if orientation == 0:
            triangle = [(x, y), (x + 12, y), (x + 6, y + 6)]
        else:
            triangle = [(x + 12, y), (x + 18, y + 6), (x + 6, y + 6)]
        a = triangle[corner]
        b = triangle[(corner + 1) % 3]
        c = triangle[(corner - 1) % 3]
        polygon = [a, tuple((m + n) // 2 for m, n in zip(a, b)),
                   tuple((m + n + k) // 3 for m, n, k in zip(a, b, c)),
                   tuple((m + n) // 2 for m, n in zip(a, c))]
        for start, end in zip(polygon, polygon[1:] + polygon[:1]):
            directed.append((start, end))
            counts[tuple(sorted((start, end)))] += 1
    rim = {a: b for a, b in directed if counts[tuple(sorted((a, b)))] == 1}
    start = min(rim)
    point = rim[start]
    polygon = [start]
    while point != start and len(polygon) < len(rim):
        polygon.append(point)
        point = rim[point]
    if point != start or len(polygon) != len(rim):
        raise ValueError("kite mask has more than one boundary ring")
    return [(x, sqrt(3) * y) for x, y in polygon]


def mesh_patch(row, name, note):
    return display_patch(name, [kite_outline(p) for p in row["patch"]],
                         [0] * len(row["patch"]), [name], note)


def smith_patch(record, name, note):
    attempts = [attempt for stage in record["rounds"]
                for key in ("growth", "beam")
                for attempt in stage.get(key, {}).get("attempts", [])]
    best = max(attempts, key=lambda a: Fraction(a["depth_squared"]))
    posed = best["placements"]
    faces = [[(real(x), real(y)) for x, y in tile["polygon"]] for tile in posed]
    return display_patch(name, faces, [tile["tile"] for tile in posed],
                         ["Species 1", "Species 2"], note)


def pinwheel_patch():
    cells = read(SEARCH + "pinwheel-incenter-voronoi-sol-2026-10-19.json")["cells"]
    faces = [[tuple(polynomial(v, {"r": sqrt(5)}) for v in p) for p in cell["vertices"]] for cell in cells]
    return display_patch("Interior incenter Voronoi cells", faces,
                         [[4, 6, 7].index(cell["sides"]) for cell in cells],
                         ["Quadrilaterals", "Hexagons", "Heptagons"],
                         "Colors show side counts. The certificate distinguishes eleven congruence classes.")


def penrose_patch():
    witness = read(CERT + "penrose-kite-dart-patch4.json")
    points = [xy(power_basis(row, cmath.exp(pi * 1j / 5))) for row in witness["verts"]]
    return display_patch("Depth-four source", [[points[i] for i in indices] for _, indices, _ in witness["tiles"]],
                         [int(kind == "dart") for kind, _, _ in witness["tiles"]], ["Kite", "Dart"],
                         "The source omits twenty unpaired boundary halves. The diagram shows all complete tiles.")


def q6_patches():
    root = sqrt(2) + sqrt(3)
    result = []
    for name, tiles, note in [
        ("Row 10 closed collar", read(CERT + "changed-angle-q6-row10-collar.json")["collars"][0]["faces"],
         "The central pentagon has all five sides mated and all five corner disks filled."),
        ("Nine-tile adjacent interiors", read(CERT + "changed-angle-q6-adjacent-interiors.json")["patch"]["tiles"],
         "An earlier tied-side trial placed two adjacent tiles with their corner neighborhoods filled."),
    ]:
        faces = [[tuple(power_basis(coord, root) for coord in point) for point in tile["vertices"]] for tile in tiles]
        result.append(display_patch(name, faces, [p["spec"][0] for p in tiles], ["Pentagon", "Heptagon"], note))
    return result


def corona_patch():
    rows = read(CERT + "hexagon-thirtytwo-corona59-base-patch-sol-2026-10-19.json")["faces"]
    faces = [[xy(polynomial(z, {"sqrt(3)": sqrt(3), "I": 1j})) for z in p["vertices"]] for p in rows]
    return display_patch("Ten-face base embedding", faces, [p["polygon"] for p in rows],
                         ["A-word hexagon", "B-word hexagon"],
                         "At t = 0 both hexagons are congruent. Color preserves their distinct roles in the perturbed family.")


def dimer_patches():
    saved = read(CERT + "resonant-dimer-reflected-two-bank.json")
    r3 = sqrt(3)
    a = (15 - 5 * r3) / 2
    b = a / r3
    p = [-3 - 6 * b, 3 - 5j * r3, 3 * b - 1j * b * r3, 3 * b + 1j * b * r3, 5j * r3]
    q = [-a + 1j * a * r3, -15 + 2 * a, -5j * r3, 9 - 1j * r3, 6 - a + 1j * (6 - a) * r3]
    turn = cmath.exp(pi * 1j / 6)
    q = [z * turn**4 for z in q]
    shift = p[2] - q[3]
    q = [z + shift for z in q]
    result = []
    for name, kind in [("Repeated reflected successor", [7, 1, 1]), ("Direct successor", [9, 0, 2])]:
        leaves = [row for row in saved["leaves"] if row["successor"] == kind and row["reason"] == "buried"]
        witness = max(leaves, key=lambda row: len(row["poses"]))
        faces = []
        for k, mirror, point in witness["poses"]:
            translation = complex(*(polynomial(coord, {"u": r3 + sqrt(7)}) for coord in point))
            for poly in (p, q):
                faces.append([xy((z.conjugate() if mirror else z) * turn**k + translation) for z in poly])
        result.append(display_patch(name, faces, [0, 1] * len(witness["poses"]), ["Pentagon P", "Pentagon Q"],
                                    "Each native dimer is drawn as its two constituent pentagons."))
    return result


def sturmian_patch():
    # Coordinates are from the table in sturmian-four-cell-chord-gate-2026-11-21.md.
    vertices = [[(-6, 3), (-4, 2), (-5, 4), (-7, 5)], [(-3, 3), (-4, 5), (-5, 4), (-4, 2)],
                [(-4, 2), (0, 0), (1, 1), (-3, 3)], [(-2, -2), (2, -4), (0, 0), (-4, 2)]]
    # The coordinates above parametrize the Euclidean plane x + y + z = 0.
    return display_patch("The S–S–M–L source macro",
                         [[((x-y)/sqrt(2), (x+y)*sqrt(3/2)) for x, y in face] for face in vertices],
                         [0, 0, 1, 2], ["Short cell", "Medium cell", "Long cell"],
                         "Four reflex vertices constrain where a convexifying cut can end.")


def historical_patches():
    mesh = {r["id"]: r for r in read(PILOT + "blind.json")}
    smith = {r["id"]: r for r in read(PILOT + "candidates.json")}
    return {
        "regular-pentagon-deep-crown": crown_patches(),
        "voronoi-sliding-pentagons": sliding_patches(),
        "smith-hat-control": [mesh_patch(mesh["766d3eafdefa"], "Hat", "The largest confirmed disk is measured about the original mesh seed.")],
        "smith-hat-neighbors": [
            mesh_patch(mesh["1b6320b51161"], "One-kite addition 1b6320", "Its verified repeat has six tiles."),
            mesh_patch(mesh["1ed0eefa1d6d"], "One-kite addition 1ed0ee", "Its verified repeat has four tiles."),
        ],
        "smith-convex-hull-3638": [smith_patch(smith["free-0-3638"], "Deepest sampled patch", "Depth is measured using the larger of the two species diameters.")],
        "pinwheel-incenter-voronoi": [pinwheel_patch()],
        "penrose-kite-dart-recomposition": [penrose_patch()],
        "hexagon-corona-fifty-nine": [corona_patch()],
        "q6-changed-angle-collars": q6_patches(),
        "resonant-dimer-overlap": dimer_patches(),
        "sturmian-chord-resections": [sturmian_patch()],
    }


def validate(record):
    identity = record["id"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identity):
        raise ValueError(f"{identity}: invalid experimental ID")
    if record["status"] not in {"open", "retired", "control", "periodic-escape"}:
        raise ValueError(f"{identity}: invalid experiment status")
    if record["evidence"] not in {"exact", "heuristic", "mixed"}:
        raise ValueError(f"{identity}: invalid evidence")
    if not record["sources"] or not record["patches"]:
        raise ValueError(f"{identity}: missing source or geometry")
    for patch in record["patches"]:
        faces, kinds, legend = (patch[k] for k in ("faces", "kinds", "legend"))
        if not faces or len(faces) != len(kinds):
            raise ValueError(f"{identity}: missing face styles")
        for face, kind in zip(faces, kinds):
            if type(kind) is not int or not 0 <= kind < len(legend):
                raise ValueError(f"{identity}: invalid face kind")
            if len(face) < 3 or any(len(p) != 2 or not all(map(isfinite, p)) for p in face):
                raise ValueError(f"{identity}: invalid polygon coordinates")


def dimer_trial():
    saved = read(CERT + "dimer-inflation.json")
    samples = {tuple(s["pair"]): s for s in saved["samples"]}

    def decode(face):
        return [[(a+b*sqrt(3))/2, (c+d*sqrt(3))/2] for a,b,c,d in face]

    def series(pair):
        sample = samples[pair]
        seam = "Whole side" if sample["whole"] else "Partial side"
        names = ["Pentagon A", "Pentagon B" if sample["whole"] else "Hexagon B"]
        label = " / ".join(map(str, pair))
        start = display_patch(seam + " · original", list(map(decode, sample["unit"])),
                              [0, 1], names, f"Pair {label}. Only the outer boundary will be kept.")
        attempt = next(a for a in sample["inflations"] if a["area_factor"] == 9)
        kinds, faces = zip(*attempt["packed"])
        target = display_patch(seam + " · triple size", list(map(decode, faces)), list(kinds), names,
                               f"Pair {label}. Pink shows the space left in this eight-tile attempt.")
        lower, upper = map(decode, attempt["parent"])
        assert lower[0] == upper[0] and (lower[-1] == upper[1]) == sample["whole"]
        target["outline"] = lower + upper[2 if sample["whole"] else 1:]
        return [target, start]

    patches = series((37, 52)) + series((8, 174))
    for stage in saved["control"]["rectangles_in_grid_units"]:
        widths, faces = zip(*stage)
        patches.append(display_patch(f"Control · {len(stage)} rectangles",
                       [[[x, y*sqrt(3)] for x, y in f] for f in faces],
                       [w-1 for w in widths], ["Short rectangle", "Wide rectangle"],
                       "Four smaller chairs fill a doubled one. Both rectangles also tile alone."))
    return dict(id="dimer-inflation", name="Can a pair grow into its own outline?",
                mechanism="Substitution", date="2026-12-18", status="retired", evidence="exact",
                caption="Both eight-tile attempts leave gaps in the enlarged outline. Compare a chair that fills at every step.",
                summary="Join two tiles and erase their shared edge. Can the original pieces fill a larger copy of the outline, even if they cross the old seam?",
                outcome="The search reports no complete filling in 9,366 tests of 3,122 surviving joints at scales √3, 2 and 3. The saved branches illustrate the gaps. Independent review confirmed the exclusion for the tested joint hierarchy. Other scales and outlines remain open.",
                patches=patches, sources=[
                    dict(label="Independent review", path="research/reviews/dimer-inflation-hostile-2026-12-18.md"),
                    dict(label="Search report", path=SEARCH+"dimer-inflation.md"),
                    dict(label="Exact coordinates", path=CERT+"dimer-inflation.json"),
                    dict(label="Geometry checker", path=SEARCH+"check_dimer_geometry.py")])


def cairo_trial():
    source = CERT + "cairo-shared-connectors.json"
    polygons = read(source)["drawing"]["polygons"]
    patch = display_patch("All 24 tiles", [p["vertices"] for p in polygons],
                          [int(p["type"] == "B") for p in polygons], ["Pentagon", "Hexagon"],
                          "The upper row switches pentagon bases halfway along. The lower row reverses the order.")
    return dict(id="cairo-shared-connectors", name="One shared length across two rows",
                mechanism="Staggered seams", date="2026-12-18", status="retired", evidence="exact",
                caption="Replace the second pentagon with a hexagon. The two shapes now share one side length and form a 24-tile strip.",
                summary="Does replacing one pentagon with a hexagon let the staggered rows extend to the plane?",
                outcome="These two rows pack exactly. The shapes share one length, and the nine distinct lengths are rationally independent. The reviewed endpoint argument rules out every plane tiling for this pair.",
                patches=[patch], sources=[
                    dict(label="Coordinates", path=source),
                    dict(label="Construction", path=SEARCH+"cairo-shared-connectors.md"),
                    dict(label="Independent review", path="research/reviews/cairo-one-shared-side-fresh.md"),
                    dict(label="Endpoint argument", path="research/lemmas/cairo-one-shared-side.md")])


def oblique_trial():
    saved = read(CERT + "oblique-joint-frontier.json")["best"]
    early = read(CERT + "oblique-frontier-early-period.json")

    def patch(row):
        pair = " / ".join(map(str, row["pair"]))
        kinds, _, faces = zip(*row["pieces"])
        names = {5:"Pentagon", 7:"Heptagon"}
        labels = [names[len(row["unit"][i])] + " " + letter for i, letter in enumerate("AB")]
        slug = "oblique-frontier-" + ("2-" if row is saved else "3-") + "-".join(map(str,row["pair"]))
        note = ("Six tiles suffice to repeat this pair." if row is saved else
                f"Checking at 24 tiles stopped growth after {row['early_nodes']} states. "
                f"The same start without the check visited {row['late_nodes']} states.")
        return dict(display_patch(f"{len(faces)} tiles · pair {pair}", faces, kinds, labels, note),
                    repeat=slug, costs=None if row is saved else [row["early_nodes"], row["late_nodes"]])

    return dict(id="oblique-frontier", name="Spotting a repeat during growth",
                date="2026-12-18", mechanism="Patch growth", status="periodic-escape", evidence="exact",
                caption="A 66-tile patch gives away a six-tile repeat. Another 23 repeats appeared by tile 24.",
                summary="Do repeated displacements between matching tiles point to an entire cell? Test the suggested translations for overlap and full coverage.",
                outcome="The first example repeats with four pentagons and two heptagons. In a separate sweep, 23 pairs had verified periods at the first checkpoint. Failure to find a cell this way would leave the pair undecided.",
                patches=[patch(saved)] + [patch(row) for row in early["periods"]],
                sources=[dict(label="Growth report",path=SEARCH+"oblique-joint-frontier.md"),
                         dict(label="Growth certificate",path=CERT+"oblique-joint-frontier.json"),
                         dict(label="Early checks",path=CERT+"oblique-frontier-early-period.json"),
                         dict(label="Exact verifier",path="research/reviews/oblique-frontier-verify.py")])


def oblique_followup():
    report = dict(label="Growth and obstruction", path=SEARCH+"oblique-frontier-large.md")
    seed = read(CERT+"oblique-frontier-early-period.json")["deepest"]
    assert seed["pair"] == [1, 7]
    pieces = seed["pieces"]
    core = [pieces[i] for i in [13, 18, 22]]
    labels = ["Pentagon A", "Pentagon B"]
    failures = []
    collision = read(CERT+"oblique-frontier-exact-extension.json")["extension"]["first_empty"]
    for i, b in enumerate(collision["blockers"], 1):
        extra = [[real(a)+sqrt(5)*real(k) for a,k in p] for p in b["vertices"]]
        patch = display_patch(f"Attempt {i} of 8", [f for _,_,f in core]+[extra],
                              [j for j,_,_ in core]+[2], labels+["Proposed "+labels[b["species"]]],
                              "The purple pentagon fills the angle but overlaps the blocking tile at the red dot.")
        failures.append(dict(patch, conflict=[-9, 4.75]))
    failures.append(display_patch("The full 23-tile patch", [f for _,_,f in pieces],
                    [j for j,_,_ in pieces], labels, "The gap starts at (−7, 3)."))
    yield dict(id="oblique-blocker", name="Eight ways to hit the same tile",
               date="2026-12-18", mechanism="Patch growth", status="retired", evidence="exact",
               caption="Three pentagons already block a 23-tile patch. All eight candidate corners cover the same red point.",
               summary="Can another pentagon fit the right-angle gap between tiles 13 and 18?",
               outcome="Each possible placement along the first ray overlaps tile 22 at (−9, 19/4). This settles the saved arrangement only.",
               sources=[report,dict(label="Independent check",path="research/reviews/oblique-frontier-obstruction.py")],
               patches=failures)
    records = read(CERT+"oblique-frontier-atlas.json")
    ids = {e["name"].split()[-1]: e["id"] for e in records}
    controls = []
    for row in reversed(read(CERT+"oblique-frontier-shortlist.json")["positive_controls"]):
        pair = "/".join(map(str,row["pair"]))
        kinds,_,faces = zip(*row["pieces"])
        patch = display_patch(f"{len(faces)} tiles · pair {pair}", faces, list(kinds), labels,
                              "The same two pentagons also fill an eight-tile repeating cell.")
        controls.append(dict(patch, repeat=ids[pair]))
    yield dict(id="oblique-long-controls", name="A jagged edge can hide a repeat",
               date="2026-12-18", mechanism="Patch growth", status="periodic-escape", evidence="exact",
               caption="Three starts reached 180 tiles with early checks switched off. Their shapes repeat in cells of eight.",
               summary="What happens if we keep growing pairs after we know they can repeat?",
               outcome="All five controls have eight-tile repeats. The 180-tile example 29/31 uses twelve combinations of shape and orientation.",
               sources=[report,dict(label="Saved controls",path=CERT+"oblique-frontier-shortlist.json")],
               patches=controls)


def resonant_seam():
    file = CERT+"cairo-resonant-seam.json"
    d = read(file)

    def picture(name, faces, note):
        return display_patch(name, faces, [int(len(f)==8) for f in faces],
                             ["Pentagon", "Octagon"], note)

    faces = [block[t] for side in ["upper","lower"] for block in d[side] for t in "AB"]
    return dict(id="cairo-resonant-seam", name="Four ways to rest a pentagon",
                date="2026-12-18", mechanism="Staggered seams", status="retired", evidence="exact",
                caption="An octagon can host two pentagons and support a seam of any length. This pair still cannot cover the plane.",
                summary="Can a pentagon and an octagon extend past a straight seam if the pentagon can rest on any of four different base lengths?",
                outcome="The two rows can continue indefinitely along the line. Their side lengths have rational rank nine and neither shape tiles alone. The reviewed Cairo obstruction rules out a plane tiling. The two local fits are separate tests.",
                patches=[picture("One long side, two arms",d["host"],"The two pentagon sides together span the octagon’s base. Some edges of the octagon are extremely short."),
                         picture("Three corners",d["star"],"The three tiles meet at a point in a separate packing."),
                         picture("84 tiles along one seam",faces,"Each row has 21 pentagons alternating with 21 octagons.")],
                sources=[dict(label="Construction",path=SEARCH+"cairo-resonant-seam.md"),
                         dict(label="Coordinates",path=file),
                         dict(label="Independent review",path="research/reviews/cairo-bank-basis-fresh-2026-12-18.md")])


def a2_trials():
    # Project the two retained finite witnesses in the order of the producer.
    file = CERT + "a2-seam-exchange.json"
    d = read(file)
    seed, assignment = d["rank"], d["assignment"]
    g = sqrt((1+sqrt(5))/2)

    def xy(point):
        return tuple(power_basis(coefficients, g) for coefficients in point)

    def orient(frame, point):
        return tuple(point[abs(i)-1] * (1 if i > 0 else -1) for i in frame)

    def move(anchor, frame, point):
        return tuple(x+y for x, y in zip(anchor, orient(frame, point)))

    def face(pose):
        k, anchor, frame = pose
        return [move(anchor, frame, xy(point)) for point in seed["shapes"][k]]

    poses = [(k, xy(origin), frame) for k, origin, frame in seed["poses"]]
    start = display_patch("21 golden bees", list(map(face, poses)), [p[0] for p in poses],
                          ["Large", "Small"], "Each L is an unmarked outline. Remove the edge rules and even one size can repeat alone.")
    children = [[(0,(g**4,0),(-2,1)), (1,(0,g**5),(1,-2))], [(0,(0,0),(1,2))]]
    for _ in range(seed["order"], assignment["order"]):
        poses = [(i, move((g*x, g*y), frame, offset), orient(frame, child))
                 for k, (x,y), frame in poses for i, offset, child in children[k]]
    states = assignment["states"]
    indices = sorted(map(int, states))
    candidate = display_patch("169 proposed clusters", [face(poses[i]) for i in indices],
                              [len(states[str(i)])-4 for i in indices], ["PP", "PQ", "QQ"],
                              "Colors show proposed pairs on the original outlines. P is a pentagon and Q a hexagon. The labels agree along shared arcs. No geometric cut has been made.")
    source = dict(label="A2 experiment", path="research/lemmas/a2-seam-exchange.md")
    review = dict(label="Independent review", path="research/reviews/a2-seam-chord-independent.md")
    followup = dict(label="Acute angles", path=SEARCH+"a2-acute.md")
    yield dict(id="a2-labels", name="Can shapes replace edge markings?", date="2026-12-18",
               mechanism="Source recomposition", status="periodic-escape", evidence="exact",
               caption="An unmarked L can repeat alone. Could we force the pattern by replacing each L with a pair?",
               summary="The marked Ammann A2 tiles studied by Akiyama have strict rules for which edges can meet. We tried to encode those rules by moving the boundaries and dividing each L into two convex polygons.",
               outcome="In a larger patch, 169 proposed pairs agree on which cell sends or receives each cut. That checks the labels only. The proposed angles fail a separate test. The repeating alternative uses the original unmarked L.",
               sources=[source, review, dict(label="Data", path=file)], patches=[start,candidate],
               related="golden-bee-unmarked")
    file = CERT + "a2-chord-metrics.json"
    patches = []
    for label, patch in zip(["PP", "PQ", "QQ"], read(file)["local"]["patches"], strict=True):
        faces = [[[polynomial(x, {"r":sqrt(3)}) for x in point] for point in polygon]
                 for polygon in patch["faces"]]
        picture = display_patch(label+" · central pair", faces, patch["kinds"], ["Pentagon P","Hexagon Q"],
                                "The red segment is the shortest side of each central tile. Inspect which shape fits the gap at each end.")
        picture["joint"] = [[0,0],[1,0]]
        patches.append(picture)
    yield dict(id="a2-forced-neighbors", name="Two forced neighbors still leave a gap",
               date="2026-12-18", mechanism="Directed contacts", status="retired", evidence="exact",
               caption="Neither shape works alone. A short side forces a partner and two neighbors. A different side blocks further growth.",
               summary="Could a unique shortest side force pieces to form pairs in any tiling? Switch the two central shapes. Two pentagons need two hexagon neighbors, two hexagons need two pentagons, and a mixed pair needs one of each.",
               outcome="The short sides must match, so the pairs would be recognizable. But another pentagon side has no possible neighbor that completes the corners. The patches cannot extend to a plane tiling. This rules out these shapes before any larger hierarchy can be tested.",
               patches=patches, sources=[dict(label="Contact argument",path="research/lemmas/a2-chord-contacts.md"),
                                        source, review, followup,
                                        dict(label="Acute angle review", path="research/reviews/a2-acute-independent.md"),
                                        dict(label="Further test (provisional)", path=SEARCH+"a2-routing.md"),
                                        dict(label="Coordinates",path=file)])


def sliding_contact():
    # Choose nearby representatives by whole periods. The second grid step
    # is the difference of the original two periods, giving a rectangular array.
    cell, = read(CERT + "sphinx-sliding-slot-atlas.json")
    u, v = cell["basis"]
    faces = []
    for row in (0,-1,1):
        for col in (0,-1,1,-2,2):
            for i, face in enumerate(cell["faces"]):
                a, b = col-row-(i==4), row+(i==2)
                dx, dy = [a*x+b*y for x,y in zip(u,v)]
                faces.append([[x+dx,y+dy] for x,y in face])
    patch = display_patch("Fifteen copies of a six-tile repeat", faces, cell["kinds"]*15,
                          ["Pentagon H", "Pentagon G"],
                          "Two orange pentagons and four green ones make one group. Copies sit side by side and interlock vertically.")
    patch.update(motif=6, repeat=cell["id"])
    return dict(id="sliding-contact", name="Both shapes are needed. Can they still repeat?",
                date="2026-12-18", mechanism="Directed contacts", status="periodic-escape", evidence="exact",
                caption="Neither pentagon can tile the plane alone. Put two orange and four green tiles together and the group repeats.",
                summary="A proposed pair fails immediately if one shape can repeat alone. These two pentagons pass that test. Hide each shape in turn, then isolate one group and bring back its translated copies.",
                outcome="The gaps only tell us what happens in this arrangement. Separate corner and edge arguments rule out every tiling by either shape alone. Both shapes are necessary, yet the six-tile repeat rules out forced aperiodicity.",
                patches=[patch], sources=[dict(label="Why neither works alone",path=cell["doc"]),
                                          dict(label="Independent review",path="research/reviews/sphinx-slots-independent.md"),
                                          dict(label="Gap tests",path=SEARCH+"sphinx-gap-cliques.md"),
                                          dict(label="Gap review",path="research/reviews/sphinx-gap-cliques-independent.md"),
                                          dict(label="Four offsets (draft)",path="research/lemmas/sphinx-gap-supports.md"),
                                          dict(label="Exact coordinates",path=CERT+"sphinx-sliding-slot.json")])


def equilateral_partners():
    # Keep the first pentagon fixed while extracting its actual edge neighbors.
    cells = read(CERT+"unit-projection-beta.json") + read(CERT+"unit-projection-motif.json")
    patches = []
    for cell in cells:
        center = cell["faces"][0]
        u,v = cell["basis"]
        faces, kinds = [center], [0]

        def same(a,b):
            return all(abs(x-y)<1e-8 for x,y in zip(a,b))

        for a,b in zip(center,center[1:]+center[:1]):
            partners = []
            for face, kind in zip(cell["faces"],cell["kinds"]):
                for i in range(-2,3):
                    for j in range(-2,3):
                        moved = [[x+i*u[0]+j*v[0], y+i*u[1]+j*v[1]] for x,y in face]
                        if all(same(x,y) for x,y in zip(moved,center)):
                            continue
                        if all(any(same(p,q) for q in moved) for p in (a,b)):
                            partners.append((moved,kind))
            (neighbor,kind), = partners
            faces.append(neighbor)
            kinds.append(kind)
        n = len(cell["faces"])
        shared = center == cells[0]["faces"][0]
        title = f"{n}-tile repeat" if shared else "Different pentagon · 4 tiles"
        note = ("The center stays fixed." if shared else "Here the central pentagon changes too.")
        note += f" It touches {sum(kinds)} heptagons. The full pattern repeats with {n} tiles."
        patch = display_patch(title, faces, kinds, ["Pentagon","Heptagon"], note)
        patches.append(dict(patch,repeat=cell["id"]))
    # One common viewport prevents apparent motion of the shared pentagon.
    points = [p for patch in patches for face in patch["faces"] for p in face]
    box = [[min(axis),max(axis)] for axis in zip(*points)]
    for patch in patches:
        patch["bounds"] = box
    return dict(id="equilateral-partners", name="One pentagon, three heptagons",
                date="2026-12-18", mechanism="Directed contacts", status="periodic-escape", evidence="exact",
                caption="All the sides are equally long. Change the seven-sided tile to see groups of four, six or eight tiles repeat.",
                summary="What can fit around the same pentagon? Switch among the first three drawings. The central orange pentagon stays put. Each green partner has seven equal sides but different angles. The last drawing changes both shapes.",
                outcome="All four pairs repeat. Each drawing shows a pentagon and its five neighbors. Follow the repeat link to see how the whole plane fits together. A separate census shows that any strictly obtuse pentagon and heptagon with one common length across all sides admit a repeating alternative if they tile. These examples show possible repeat sizes without claiming minimality.",
                patches=patches, sources=[dict(label="Conditions and proof",path=cells[0]["doc"]),
                                          dict(label="Example review",path="research/reviews/unit-projection-independent.md"),
                                          dict(label="One-length census",path="research/lemmas/unit-census.md"),
                                          dict(label="Census review",path="research/reviews/unit-census-independent.md")])


def moving_chords():
    # The archived control illustrates the general angle test. The search
    # found angle sequences, not a simultaneous realization on the grid.
    control = next(e for e in read("atlas/catalog/december-controls.json")
                   if e["id"] == "split-hexagon-a-alone")
    faces = control["faces"]
    shared = [point for point in faces[0] if point in faces[1]]
    assert len(shared) == 2
    pair = display_patch("Comparison pentagon · Half-turn across the red side", faces, [0,1],
                         ["Original", "Half-turn"],
                         "At each end of the red side the two angles add to 180°. The six remaining corners make a hexagon with opposite sides parallel and equal.")
    pair["joint"] = shared
    u, v = control["basis"]
    tiles = [[[x+i*u[0]+j*v[0], y+i*u[1]+j*v[1]] for x,y in f]
             for i in range(-1,2) for j in range(-1,2) for f in faces]
    repeated = display_patch("Comparison pentagon · Translate the hexagon", tiles, [0,1]*9, pair["legend"],
                             "Both colors show the same pentagon. The hexagons translate. The pentagons can meet along parts of sides.")
    repeated["repeat"] = control["id"]
    certificate = CERT+"penrose-movable-chord-gate-sweep.json"
    d = read(certificate)
    assert len(d["primary"]["pairs"]) == 2 and all(all(p["periodic_singletons"])
                                                    for p in d["primary"]["pairs"])
    assert len(d["sweep"]) == 1023 and not any(m["star_pairs"] for m in d["sweep"])
    return dict(id="penrose-moving-chords", name="An angle test for Penrose cuts",
                date="2026-12-18", mechanism="Source recomposition", status="retired", evidence="exact",
                caption="This comparison pentagon repeats on its own because the angles at the ends of the red edge add to 180°. After excluding such angles, no candidate passed all the Penrose tests.",
                summary="Two pairs of pentagon angle sequences passed all 200 adjacent-site checks separately on the original vertices. Each pentagon has two neighboring angles adding to 180°. The drawings use a verified example of that same angle test, separate from the Penrose search.",
                outcome="A half-turn works for any side lengths with those angles. Once such pentagons were excluded, none of 1,023 tested point selections passed the local tests. Changing directions or using other point sets remains open.",
                patches=[pair,repeated], sources=[dict(label="Moving corners",path=SEARCH+"penrose-movable-chord-gate.md"),
                                                 dict(label="Fixed sites",path=SEARCH+"penrose-chord-cloud.md"),
                                                 dict(label="Fixed-site review",path="research/reviews/penrose-chord-cloud-movable-review.md"),
                                                 dict(label="Sweep data",path=certificate)])


def y_pentagons():
    """t=2. The two flanking copies turn halfway around the long sides."""
    p = [[0, 0], [2, 0], [3, 2], [2, 3], [0, 2]]
    q = [[2, 3], [1, 4], [-1, 4], [-2, 3], [0, 2]]
    turn = lambda tile, a, b: [[a-x, b-y] for x, y in tile]
    base = [p, turn(p, 5, 2), turn(p, 2, 5)]
    guest = turn(q, 4, 6)
    patches = []
    for title, extra, kind, angles, note in [
        ("Two corners to fill", [], [], [135, 135],
         "The orange pentagons leave 135° free at each end of the red side. Try each kind of side of length √2."),
        ("Try another P", [turn(p, 5, 5)], [0], [108.435, 108.435],
         "Both ends fall short. Each opening is about 26.6°, too narrow for any corner."),
        ("Try Q", [guest], [1], [135, 71.565],
         "One end fits. The other leaves about 63.4°, less than the smallest available angle of about 71.6°."),
        ("Flip Q", [[[y, x] for x, y in guest]], [1], [71.565, 135],
         "Reflection puts the same gap at the opposite end. All labels for noninteger angles are rounded.")
    ]:
        patch = display_patch(title, base+extra, [0, 0, 0]+kind,
                              ["Pentagon P", "Pentagon Q"] if kind == [1] else ["Pentagon P"], note)
        patch.update(joint=p[2:4], endpointAngles=angles, bounds=[[-1, 6], [-1, 6]])
        patches.append(patch)
    return dict(id="y-pentagons", name="A short side with no possible neighbor",
                date="2026-10-15", mechanism="Directed contacts", status="retired", evidence="exact",
                caption="Both ends need 135°. No side of the right length supplies both corners.",
                summary="The Y pentagons at t = 2 share a short side length of √2. Following the contacts from a Q forces two P neighbors around a third P. Here is one placement with those required angles. Choose a tile to fill the opening along the red side.",
                outcome="The proof shows that the red side must meet one whole side, even when partial contacts are allowed elsewhere. Two full sides would already be too long. Neither available kind fits. P alone also fails because its corners cannot fill a turn at every vertex. The family proof extends this obstruction to every rational t between (5 + 3√2)/7 and 1 + √2, excluding both endpoints.",
                patches=patches, sources=[
                    dict(label="Why the corners are forced", path="research/lemmas/pentagon-y-unrestricted-2026-10-15.md"),
                    dict(label="Why the short side has one mate", path="research/lemmas/pentagon-y-one-breakpoint-bb-obstruction-2026-10-14.md"),
                    dict(label="Parameter family", path="research/lemmas/y-pentagon-parameter-family-2026-10-15.md"),
                    dict(label="Independent review", path="research/reviews/y-unrestricted-and-family-hostile-2026-10-15.md"),
                    dict(label="Earlier work on pentagon contacts", path="research/literature/website-additions-2026-12-19.md")])


def records():
    geometry = historical_patches()
    geometry.update(read("atlas/experiments/historical-geometry.json"))
    result = read("atlas/experiments/history.json")
    for record in result:
        record["patches"] = geometry.pop(record["id"])
    if geometry:
        raise ValueError(f"Geometry has no experiment metadata: {sorted(geometry)}")
    for path in sorted((HERE / "catalog").glob("*.json")):
        result.extend(json.loads(path.read_text()))
    result.extend([moving_chords(), equilateral_partners(), sliding_contact(), y_pentagons()])
    result.extend(a2_trials())
    result.extend(oblique_followup())
    result.extend([resonant_seam(), dimer_trial(), cairo_trial(), oblique_trial()])
    ids = set()
    for record in result:
        validate(record)
        if record["id"] in ids:
            raise ValueError(f"Duplicate experimental ID: {record['id']}")
        ids.add(record["id"])
    return result


if __name__ == "__main__":
    json.dump(records(), sys.stdout, ensure_ascii=False)
