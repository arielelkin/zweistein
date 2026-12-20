"""Small projections of retained runs, never solver replays or live status."""
from datetime import date
from fractions import Fraction
import json
import math
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RUNS = REPO / "research/discovery/runs"
SMITH = RUNS / "smith-refinement-2026-12-01"
PILOT = RUNS / "smith-pilot-2026-12-01"
Q6_REVIEW = "research/reviews/slot-034-q6-row10-and-triple-cut-hostile.md"


def read(path):
    return json.loads(path.read_text())


def source(path):
    file = (REPO / path.split("#")[0]).resolve()
    if not file.is_relative_to(REPO) or not file.is_file():
        raise ValueError(f"Unknown evidence path: {path}")
    return path


def check_experiments(records, verified):
    for entry in records:
        slug = entry["id"]
        date.fromisoformat(entry["date"])
        if entry.get("related") and entry["related"] not in verified:
            raise ValueError(f"{slug}: missing verified entry")
        for link in entry["sources"]:
            source(link["path"])


def growth_row(file, label):
    run = read(file)
    attempts = run["attempts"]
    if len(attempts) != 4 or any(Fraction(a["target_depth_squared"]) != Fraction(9, 4)
                                 for a in attempts):
        raise ValueError(f"Unexpected growth benchmark: {file}")
    return dict(name=label, path=source(file.relative_to(REPO).as_posix()),
                depths=[math.sqrt(Fraction(a["depth_squared"])) for a in attempts])


def snapshot(verified):
    # 'survives' can also mean only ONE shape survived. Require both.
    sample = read(PILOT / "angle-screen.json")
    joint = [s for s in sample if s["remaining"] == [0, 1]]
    candidates = [s["id"] for s in joint if all(s["solo_excluded"])]
    rows = [growth_row(SMITH / "candidates" / f"{slug}.json", slug) for slug in candidates]
    rows.sort(key=lambda r: max(r["depths"]), reverse=True)
    controls = [
        growth_row(SMITH / "holdout/059dd2ba3149.json", "Split hexagon"),
        growth_row(SMITH / "holdout/b48195ee4603.json", "Staggered strip"),
        growth_row(SMITH / "holdout/844ef332f391.json", "Voronoi · 3 sites"),
        growth_row(SMITH / "transfer/0c113651750b.json", "Voronoi · 4 sites"),
    ]
    # Reviewed classifications, not conclusions inferred from growth depths.
    if len(rows) != 14 or "free-0-2743" not in candidates:
        raise ValueError("Recheck side-cover exclusions for this cohort")
    q6 = read(REPO / "research/certificates/changed-angle-q6-double-charge.json")["packings"]
    repeats = [8, 10, 13, 15, 16, 37]  # zero-based indices per slot 034
    if len(q6) != 45 or not all(f"record-{i}" in verified for i in repeats):
        raise ValueError("Recheck the reviewed Q6 classification and atlas links")
    return dict(trials=seam_trials(), sample=len(sample), joint=len(joint), candidates=rows, controls=controls,
                q6=dict(total=len(q6), repeats=repeats, review=source(Q6_REVIEW)))


def seam_trials():
    """Recover parent links from the ordered poses retained by the exact replay."""
    rows = read(REPO / "research/certificates/staggered-seam-closure-2026-12-18.json")["rows"]
    trials = []
    for row in rows:
        closure = row["closure"]
        if closure["status"] != "EXCLUDED_FIXED_PATCH" or closure["pending"] or closure["retained"]:
            raise ValueError("Revisit the staggered-seam conclusions")
        scale = int(row["coordinate_multiplier"])

        def point(pair):
            return [float(Fraction(t) / scale) for t in pair]

        states = []
        nodes = closure["nodes"]
        for i, node in enumerate(nodes):
            gap = node["gap"]
            poses = node["patch"]
            states.append(dict(faces=[[point(p) for p in pose["polygon"]] for pose in poses],
                               kinds=[pose["tile"] for pose in poses], vertex=point(gap["vertex"]),
                               rays=[[float(Fraction(t)) for t in ray] for ray in gap["rays"]],
                               children=[]))
            if i:
                parents = [j for j in range(i) if nodes[j]["status"] == "BRANCHED"
                           and nodes[j]["tiles"] < len(poses)
                           and nodes[j]["patch"] == poses[:nodes[j]["tiles"]]]
                states[max(parents, key=lambda j: nodes[j]["tiles"])]["children"].append(i)
        for node, state in zip(nodes, states):
            if len(state["children"]) != node.get("compatible_fans", 0):
                raise ValueError("Fan counts disagree with recovered tree")
        trials.append(dict(name=row["id"].split("-")[-1], states=states))
    return trials


def result_audit():
    """Embed the original source audit and a readable excerpt for each chapter."""
    import re
    from html import escape
    from urllib.parse import urljoin

    path = source("research/literature/results-priority-2026-12-18.md")
    raw = (REPO / path).read_text()
    base = "https://github.com/arielelkin/zweistein/blob/main/" + path

    def inline(text):
        text = escape(" ".join(text.splitlines()))
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                      lambda m: f'<a href="{urljoin(base,m[2])}">{m[1]}</a>', text)

    def block(text):
        if text.startswith("|"):
            rows = []
            for i, row in enumerate(text.splitlines()):
                if i == 1:
                    continue
                tag = "th" if i == 0 else "td"
                cells = [f"<{tag}>{inline(s.strip())}</{tag}>" for s in row.strip("|").split("|")]
                rows.append("<tr>" + "".join(cells) + "</tr>")
            return "<table>" + "".join(rows) + "</table>"
        return "<p>" + inline(text) + "</p>"

    update = (REPO / source("research/literature/website-2026-12-19.md")).read_text()
    files = {key: (REPO / source(f"research/literature/priority-{key}-2026-12-19.md")).read_text()
             for key in ("structural", "constructions")}
    files["additions"] = (REPO / source("research/literature/website-additions-2026-12-19.md")).read_text()
    chapters = {}
    sections = {
        "Regular pentagons": ["Regular pentagons"],
        "Hexagon lengths": ["Hexagons"],
        "Finite tests": ["Finite tests"],
        "Minimum repeats": ["Minimum repeats"],
        "One period": ["One period implies two"],
        "Rank and rational perimeters": ["Nine independent lengths"],
        "Signed area and pentagon seams": ["Nine independent lengths"],
        "Sphinx": ["Cutting the Sphinx"],
        "Pentagons and hexagons": ["Pentagons", "Hexagons"],
    }
    for text in files.values():
        for section in text.split("\n## ")[1:]:
            title, body = section.split("\n", 1)
            # The full source notes remain downloadable. Use the mathematical
            # comparisons without editorial instructions in the reader.
            body = re.sub(r"^\*\*(?:Keep|Retire) .*?\*\*\s*", "", body.strip())
            body = body.replace("Keep the [long staggered seams](../searches/fault-bank-words.md)\nas finite packings illustrating", "The [long staggered seams](../searches/fault-bank-words.md) are finite packings illustrating")
            for name in sections.get(title, []):
                if title == "Pentagons and hexagons":
                    parts = body.split("* **Keep the ")[1:]
                    excerpt = "\n\n".join("**" + part for part in parts
                                          if ("opposite right angle" in part.split("]")[0]) == (name == "Hexagons"))
                else:
                    excerpt = body
                chapters[name] = chapters.get(name, "") + "<h4>" + escape(title) + " · 19 December 2026</h4>" + "".join(
                    block(t) for t in excerpt.strip().split("\n\n"))
    boundary = (REPO / source("research/literature/two-convex-primary-boundary-2026-10-19.md")).read_text()
    comparison = (REPO / source("research/literature/zweistein-2026-12-20.md")).read_text()
    chapters["Pentagon + heptagon"] = "".join(block(t) for t in comparison.split("## What was already public", 1)[1]
                                    .split("## Exact identification", 1)[0].strip().split("\n\n"))
    chapters["Lengths and contacts"] = "<h4>Whole sides · 19 December 2026</h4>" + "".join(
        block(t) for t in boundary.split("\n\n") if t.startswith((
            "The closest unrestricted in-project", "For partial contacts the", "Rechecked [Sugimoto,")))
    for chapter, heading in (("Forced squares", "Forced assemblies and two minimum repeats"),
                             ("Cutting the Hat", "Five-piece Hat dissection")):
        title, body = boundary.split("### " + heading + ", ", 1)[1].split("\n", 1)
        chapters[chapter] = "<h4>" + escape(heading + " · " + title) + "</h4>" + "".join(
            block(t) for t in body.split("\n#", 1)[0].strip().split("\n\n"))
    return dict(raw=raw, update=update, chapters=chapters, **files)
