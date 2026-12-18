"""Export drawing coordinates from three exact historical research replays.

Run from the repository root in the arisearch environment. The atlas build
only reads the generated JSON, so its dependencies remain unchanged.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import runpy
import sys

from build import CERT, REPO, SEARCH, display_patch, read


def sage_scope(name):
    # These .sage files are also valid Python and use Sage's exact arithmetic.
    return runpy.run_path(str(REPO / SEARCH / name))


def project(poly, embedding):
    result = []
    for z in poly:
        v = embedding(z)
        result.append((float(v.real()), float(v.imag())))
    return result


def four_right_cross():
    s = sage_scope("p5q7-four-right-cross-return-2026-11-21.sage")
    first = s["canonical"]
    second = [p for p in s["second"] if not any(s["coincident"](p, q) for q in first)]
    patch = first + second
    assert len(patch) == 14
    return [display_patch("Aligned two-cross patch", [project(poly, s["embedding"]) for poly in patch],
                          [int(len(p) == 7) for p in patch], ["Pentagon", "Heptagon"],
                          "The two four-right crosses share two heptagons. Each heptagon is drawn once.")]


def hosted_caps():
    s = sage_scope("p5q7-hosted-three-pentagon-cap-gate-2026-11-21.sage")
    p, q, seed, place = (s[k] for k in ("p", "q", "seed", "place"))
    left = place(p, 2, seed[1][1], False, 64)
    tip = place(p, 2, seed[0][4], False, 50)
    result = []
    for name, right_spec, extra_spec in [
        ("Outward heptagon cap", (p, 2, False, 36), (q, 4, False, 36)),
        ("Outward pentagon cap", (p, 3, True, 58), (p, 4, False, 22)),
    ]:
        native, vertex, reflected, turn = right_spec
        right = place(native, vertex, seed[0][1], reflected, turn)
        native, vertex, reflected, turn = extra_spec
        extra = place(native, vertex, seed[0][2], reflected, turn)
        patch = seed + (right, left, tip, extra)
        assert len(patch) == 7
        result.append(display_patch(name, [project(poly, lambda v: v) for poly in patch],
                                    [int(len(t) == 7) for t in patch], ["Pentagon", "Heptagon"],
                                    "The two seven-tile witnesses differ at one outward site."))
    return result


def q14_rings():
    s = runpy.run_path(str(REPO / "research/reviews/construction-adversary-2026-10-14-p5q14-independent.py"))
    rows = read(CERT + "construction-adversary-2026-10-14-p5q14-palette.json")["patches"]
    chosen = [r for r in rows if r["status"] == "no_obstruction_in_this_patch"
              and "".join("v" if bit else "u" for bit in r["word"][:7]) == "vvuvvuu"]
    assert len(chosen) == 4
    result = []
    for i, row in enumerate(chosen, 1):
        word = row["word"]
        q = s["polygon"]([(s["v"] if bit else 1) * s["z"]**(2*k) for k, bit in enumerate(word)])
        opts = [s["options"](q, k, word) for k in range(14)]
        faces = [q] + [opts[k][c]["face"] for k, c in enumerate(row["cycle"])]
        for face in faces[1:]:
            mate = s["mate"](face)
            if set(mate) not in [set(other) for other in faces]:
                faces.append(mate)
        assert len(faces) == 21
        result.append(display_patch(f"Local ring {i}", [project(face, s["embedding"]) for face in faces],
                                    [1] + [0] * 20, ["Pentagon", "14-gon"],
                                    "The ring includes the required reflected pentagon mates."))
    return result


def macro_shells():
    s = runpy.run_path(str(REPO / SEARCH / "voronoi-regularized-mixed-macros-2026-12-01.py"))
    aa = s["D"]["AA"]
    k = s["K"]
    saved = read(CERT + "voronoi-regularized-mixed-macros-2026-12-01.json")
    groups = s["generators"]()
    project_face = lambda face: [(float(aa(x)), float(aa(y))) for x, y in face]
    result = []
    for i, shell in enumerate(saved["shells"], 1):
        tiles = list(groups[0][1])
        for angle, reflected, position in shell["H_plus_three_T"]:
            # Parse a native field element using the field's own string conversion.
            pose = (angle, reflected, tuple(k(coord) for coord in position))
            tiles.extend(s["transform"](poly, pose) for poly in groups[1][1])
        assert len(tiles) == 30
        result.append(display_patch(f"Mixed macro shell {i}", [project_face(poly) for poly in tiles],
                                    [0] * 6 + [1] * 24, ["Central H macro", "Surrounding T macros"],
                                    "Colors identify parent roles. Every polygon drawn is a constituent pentagon."))
    return result


if __name__ == "__main__":
    with redirect_stdout(sys.stderr):
        patches = {
            "directed-four-right-crosses": four_right_cross(),
            "hosted-three-pentagon-caps": hosted_caps(),
            "equiangular-fourteen-gon-rings": q14_rings(),
            "resonant-square-hole-macro-shells": macro_shells(),
        }
    output = Path(__file__).with_name("historical-geometry.json")
    output.write_text(json.dumps(patches, ensure_ascii=False, separators=(",", ":")) + "\n")
