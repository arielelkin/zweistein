"""Screen pairs of exact rational Cartesian polygons before patch growth."""

from argparse import ArgumentParser
from fractions import Fraction
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import gcd, lcm
from pathlib import Path
import platform
import runpy
import sys

from ortools import __version__ as ortools_version
from sage.all import AA, ZZ
from sage.version import version as sage_version

from . import area_signature, clipped_boxes, smith_angles, smith_generate, smith_growth, smith_period, verify
from . import smith_refinement_audit as periods
from . import smith_refinement_diagnose as patch_periods
from .screen import monohedral_theorem

DISCOVERY = Path(__file__).resolve().parent
REPO = DISCOVERY.parents[1]
SEARCH = REPO / "research/searches"
SMITH_RUN = DISCOVERY / "runs/smith-refinement-2026-12-01"
PROOF = "research/lemmas/native-side-cover-with-arbitrary-overhangs-2026-12-01.md"
FAMILY_SOURCE = "research/literature/pentagrid-monohedral-source-audit.md"
SCHEMA = "arisearch-exact-pair-preflight-v1"
DEFAULT_OPTIONS = {"grow": False, "seed": 11, "star_nodes": 100_000, "side_nodes": 250_000,
                   "edge_ratio": 64, "period_triples": 384}


@cache
def helper(name):
    return runpy.run_path(str(SEARCH / name))


def rational(value):
    if type(value) not in (int, str, Fraction):
        raise ValueError("use exact Cartesian integers or rational strings, not floats")
    return Fraction(value)


def exact_point(raw, multiplier=1):
    if len(raw) != 2:
        raise ValueError("expected two coordinates per Cartesian point")
    return tuple(rational(v) * multiplier for v in raw)


def normalized_candidate(raw):
    if not isinstance(raw, dict):
        raise ValueError("each candidate must be an object")
    if not isinstance(raw.get("id"), str) or not raw["id"]:
        raise ValueError("candidate needs a nonempty string ID")
    if raw.get("frame", "cartesian") != "cartesian":
        raise ValueError("only exact rational Cartesian coordinates are supported")
    if len(raw["polygons"]) != 2 or any(len(poly) < 3 for poly in raw["polygons"]):
        raise ValueError("expected two polygons with at least three vertices")
    exact = [[exact_point(p) for p in poly] for poly in raw["polygons"]]
    relative = [[verify.sub(p, poly[0]) for p in poly] for poly in exact]
    denominator = lcm(*(v.denominator for poly in relative for p in poly for v in p))
    grid = [[tuple(int(v * denominator) for v in p) for p in poly] for poly in relative]
    unit = gcd(*(v for poly in grid for p in poly for v in p))
    if not unit:
        raise ValueError("degenerate input polygons")
    polygons = tuple(verify.convex_polygon([[v // unit for v in p] for p in poly])
                     for poly in grid)
    return {"id": raw["id"], "frame": "cartesian", "polygons": polygons}, Fraction(denominator, unit)


def distances(poly):
    """Absolute squared-distance word, canonical under cyclic order and reflection."""
    return min(tuple(smith_period.squared_distance(a, b)
                     for i, a in enumerate(order) for b in order[i+1:])
               for loop in (poly, poly[::-1])
               for i in range(len(loop)) for order in [loop[i:]+loop[:i]])


def pair_signature(polygons):
    absolute = sorted(map(distances, polygons))
    unit = gcd(*(v for row in absolute for v in row))
    return tuple(tuple(v // unit for v in row) for row in absolute)


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def verified_known(candidate, witness, source):
    inventory = {p["species"] for p in witness["placements"]}
    smith_period.verify_witness(candidate, witness, inventory)
    key = pair_signature(candidate["polygons"])
    return key, {"candidate": candidate, "witness": witness, "source": source}


def known_periods(report_paths=(), *, defaults=True):
    entries = {}
    if defaults:
        from .smith_refinement_controls import controls
        from .smith_transfer_control import transfer_control

        candidates = {c["id"]: c for c in (*controls(), transfer_control())}
        original = [
            ("reference.json", False),
            ("transfer-reference.json", True),
        ]
        for name, single in original:
            file = SMITH_RUN / name
            data = json.loads(file.read_text())
            for row in ([data] if single else data):
                if "witness" not in row:
                    continue
                key, reference = verified_known(candidates[row["id"]], row["witness"],
                                                str(file.relative_to(REPO)))
                entries[key] = reference

    for source in report_paths:
        report = json.loads(Path(source).read_text())
        if report["schema"] != SCHEMA:
            raise ValueError(f"{source}: expected an exact pair preflight report")
        for row in report["results"]:
            if row["status"] == "PERIODIC_WITNESS":
                key, record = verified_known(row["candidate"], row["witness"], str(source))
                entries[key] = record
    return entries


def angle_word(poly):
    return tuple(map(smith_angles._primitive, smith_generate.corner_angles(poly)))


def angle_equation(word, coefficients, target):
    phase, turns = (1, 0), 0
    for angle, count in zip(word, coefficients):
        for _ in range(count):
            next_phase = smith_angles._primitive(smith_generate.multiply_angles(phase, angle))
            turns += smith_angles._half(phase) != smith_angles._half(next_phase)
            phase = next_phase
    return turns == target // 5 and phase[1] == 0


@cache
def length_radical(squared):
    coefficient = radicand = 1
    for prime, exponent in ZZ(squared).factor(proof=True):
        coefficient *= int(prime) ** (int(exponent) // 2)
        if exponent % 2:
            radicand *= int(prime)
    return coefficient, radicand


def edge_squares(poly):
    return [smith_period.squared_distance(x, y) for x, y in smith_period.edges(poly)]


def pentagon_families(poly):
    """Test sufficient family memberships using the reviewed Table 2 equations."""
    families = helper("pentagrid_monohedral_family_filter.py")["FAMILIES"]
    word = angle_word(poly)
    lengths = [AA(n).sqrt() for n in edge_squares(poly)]
    matches = []
    for family, (angle_eqs, length_eqs) in families.items():
        for direction in (1, -1):
            for offset in range(5):
                corner_map = [(offset + direction*i) % 5 for i in range(5)]
                side_map = [(offset+i if direction == 1 else offset-i-1) % 5 for i in range(5)]
                corners = [word[i] for i in corner_map]
                if not all(angle_equation(corners, row, target) for row, target in angle_eqs):
                    continue
                if all(sum(c*lengths[i] for c, i in zip(row, side_map)) == 0 for row in length_eqs):
                    matches.append({"family": family, "corner_order": corner_map, "side_order": side_map})
    return matches


def omission_matches(polygons):
    records = []
    for i, p in enumerate(polygons):
        theorem = monohedral_theorem({"polygon": p})
        if theorem:
            records.append({"species": i, "theorem": theorem,
                            "source": "research/lemmas/side-count-and-monohedral-obstructions.md"})
        elif len(p) == 5:
            families = pentagon_families(p)
            if families:
                records.append({"species": i, "pentagon_families": families, "source": FAMILY_SOURCE})
    return records


def side_screen(polygons, active, *, star_nodes, side_nodes, edge_ratio, both_required=False):
    """Apply necessary side and cyclic tests to the current allowed inventory."""
    side = helper("arbitrary-overhang-side-cover-2026-12-01.py")
    words = [angle_word(polygons[i]) for i in active]
    squares = [edge_squares(polygons[i]) for i in active]
    shortest, longest = min(map(min, squares)), max(map(max, squares))
    if longest > edge_ratio**2 * shortest:
        return {"unknown": "native edge length ratio exceeds configured bound"}
    types = sorted(set(angle for word in words for angle in word))
    if any(x > 0 and 16*y < x for x, y in types):
        return {"unknown": "native angle below arctan(1/16)"}
    try:
        stars = side["helpers"]["star_counts"](types, node_cap=star_nodes)
    except TimeoutError as error:
        return {"unknown": str(error)}
    together, at_split, overhang = side["angle_relations"](types, stars)
    radicals = [list(map(length_radical, values)) for values in squares]

    def rows(lengths):
        return [list(zip(lengths_i, w, w[1:] + w[:1])) for lengths_i, w in zip(lengths, words)]

    record = {"angle_multisets": len(stars), "source": PROOF}
    try:
        uncovered = side["examine_sides"](rows(radicals), together, at_split, overhang, node_cap=side_nodes)
    except TimeoutError as error:
        record["unknown"] = str(error)
        return record
    record["uncovered_sides"] = dict(zip(active, uncovered))
    failed = [i for i, indices in zip(active, uncovered) if indices]
    if failed:
        record["excluded_species"] = failed
        return record

    cyclic = helper("cyclic-side-cover-2026-12-01.py")
    allowed = set()
    for star in stars:
        counts = Counter(types[i] for i in star)
        allowed.update(triple for triple in product(counts, repeat=3) if Counter(triple) <= counts)
    for a, b in at_split:
        allowed.update(((None, a, b), (b, a, None)))
    algebraic = [[m * AA(n).sqrt() for m, n in values] for values in radicals]
    try:
        result = cyclic["examine_sides"](rows(algebraic), together, at_split, overhang,
                                         allowed, node_cap=side_nodes)
    except TimeoutError as error:
        record["unknown"] = str(error)
        return record
    record["cyclic"] = dict(zip(active, result))
    record["excluded_species"] = [i for i, item in zip(active, result) if not item["closing_endpoint_pairs"]]
    if both_required and len(active) == 2 and not record["excluded_species"]:
        area = area_signature.signature_gate(polygons, words, at_split, radicals)
        if area["excluded"]:
            record["area_signature"] = area
            record["excluded_species"] = list(active)
    return record


def compact(value):
    return value.numerator if value.denominator == 1 else str(value)


def supplied_patches(raw, scale, polygons):
    source = raw.get("patches", [])
    result = []
    for i, patch in enumerate(source):
        placed = [{"tile": item["tile"], "polygon": [[compact(v) for v in exact_point(p, scale)]
                                                     for p in item["polygon"]]}
                  for item in patch["placements"]]
        checked = smith_growth.verify_patch(polygons, placed, frame="cartesian")
        result.append({"seed_tile": placed[0]["tile"], "rng_seed": None, "source_patch": i,
                       "placements": placed, "verification": checked})
    return result


def detect_patch_period(candidate, patches):
    checks = []
    for patch in patches:
        result = patch_periods.patch_period(candidate, patch)
        checks.append(result)
        if "witness" in result:
            return checks, result
    return checks, {}


def screen_pair(raw, candidate, scale, *, grow=False, seed=11, star_nodes=100_000,
                side_nodes=250_000, edge_ratio=64, period_triples=384):
    polygons = candidate["polygons"]
    record = {
        "id": candidate["id"], "candidate": candidate, "input_sha256": digest(raw),
        "coordinate_multiplier": str(scale), "provenance": raw.get("provenance"),
    }
    if distances(polygons[0]) == distances(polygons[1]):
        return {**record, "status": "ONE_CONGRUENCE_CLASS"}
    if all(len(p) >= 7 for p in polygons):
        return {**record, "status": "UNTILEABLE_BY_SIDE_COUNT",
                "source": "research/lemmas/side-count-and-monohedral-obstructions.md"}

    omissions = omission_matches(polygons)
    if omissions:
        return {**record, "status": "KNOWN_SINGLETON_FAMILY", "omission_matches": omissions}
    family = clipped_boxes.screen_pair(candidate)
    if family:
        return {**record, **family}
    angles = smith_angles.screen_angles(polygons, node_cap=star_nodes)
    active = list(angles["remaining_species"])
    solo_excluded = {i for i, item in enumerate(angles["omissions"]) if item["excluded_species"]}
    solo_excluded.update(i for i, poly in enumerate(polygons) if len(poly) >= 7)
    record.update(angles=angles, side_rounds=[], solo_species_excluded=sorted(solo_excluded))
    while active and not (len(active) == 1 and active[0] in solo_excluded):
        report = side_screen(polygons, active, star_nodes=star_nodes, side_nodes=side_nodes,
                             edge_ratio=edge_ratio, both_required=solo_excluded == {0, 1})
        record["side_rounds"].append({"active_species": active, **report})
        excluded = report.get("excluded_species", [])
        if not excluded:
            break
        active = [i for i in active if i not in excluded]
    inventories = [(i,) for i in active if i not in solo_excluded]
    if len(active) == 2:
        inventories.append(tuple(active))
    if not inventories:
        return {**record, "status": "UNTILEABLE_BY_NECESSARY_TESTS"}

    period_run = periods.search_periods(candidate, inventories=inventories,
                                        max_three_tile_motifs=period_triples)
    record["prototype_period_search"] = period_run
    for result in period_run["runs"]:
        if "witness" in result:
            return {**record, **{k: result[k] for k in ("witness", "verification", "status")}}

    patches = supplied_patches(raw, scale, polygons)
    record["supplied_patches"] = patches
    checks, result = detect_patch_period(candidate, patches)
    record["patch_period_search"] = checks
    if result:
        return {**record, **{k: result[k] for k in ("witness", "verification", "status")}}
    if grow and len(active) == 2:
        trials = smith_growth.grow_patches(polygons, attempts=4, max_tiles=22, random_seed=seed,
                                           frame="cartesian", edge_budget=5, strategy="beam",
                                           node_budget=240, beam_width=6)
        for patch in trials["attempts"]:
            patch["seed_tile"] = patch["placements"][0]["tile"]
            patch["rng_seed"] = patch["random_seed"]
        record["growth"] = trials
        checks, result = detect_patch_period(candidate, trials["attempts"])
        record["patch_period_search"].extend(checks)
        if result:
            return {**record, **{k: result[k] for k in ("witness", "verification", "status")}}
    return {**record, "status": "UNRESOLVED"}


def preflight(raw_rows, *, known=None, **options):
    options = {**DEFAULT_OPTIONS, **options}
    results = []
    seen = {}
    ids = set()
    known = known if known is not None else known_periods()
    for raw in raw_rows:
        name = raw.get("id") if isinstance(raw, dict) else None
        try:
            candidate, scale = normalized_candidate(raw)
            if candidate["id"] in ids:
                raise ValueError("duplicate candidate ID")
            ids.add(candidate["id"])
            key = pair_signature(candidate["polygons"])
            identity = {"id": name, "input_sha256": digest(raw), "similarity_sha256": digest(key)}
            if key in known:
                result = {"status": "KNOWN_PERIODIC_EQUIVALENT", "known_period": known[key],
                          "candidate": candidate, "coordinate_multiplier": str(scale)}
            elif key in seen and (seen[key]["status"] != "UNRESOLVED" or not raw.get("patches")):
                result = {"status": "DUPLICATE_SIMILARITY", "equivalent_to": seen[key]["id"],
                          "first_result": seen[key]["status"]}
            else:
                result = screen_pair(raw, candidate, scale, **options)
                # An undecided pair can be retried if another record supplies a patch.
                seen[key] = result
            results.append({**result, **identity})
        except (ValueError, KeyError, TypeError, ZeroDivisionError) as error:
            results.append({"id": name, "input_sha256": digest(raw), "status": "INVALID_INPUT",
                            "message": str(error)})
    return {"schema": SCHEMA, "software": {"python": platform.python_version(),
            "sage": sage_version, "ortools": ortools_version}, "options": options,
            "patch_period_limits": {"vectors": patch_periods.MAX_VECTORS,
                                    "bases": patch_periods.MAX_BASES,
                                    "tiles": patch_periods.MAX_TORUS_TILES,
                                    "deterministic_solve_time": patch_periods.SOLVE_TIME},
            "results": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    parser.add_argument("--known", type=Path, action="append", default=[], help="replay an exact prior report")
    parser.add_argument("--ignore-builtins", action="store_true", help="run blind to the archived Cartesian controls")
    parser.add_argument("--grow", action="store_true", help="attempt bounded growth for undecided mixed pairs")
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--star-nodes", type=int, default=100_000)
    parser.add_argument("--side-nodes", type=int, default=250_000)
    parser.add_argument("--edge-ratio", type=int, default=64)
    parser.add_argument("--period-triples", type=int, default=384)
    args = parser.parse_args()
    if min(args.star_nodes, args.side_nodes, args.edge_ratio) < 1 or args.period_triples < 0:
        parser.error("search bounds must be positive (period triples may be zero)")
    text = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
    raw = json.loads(text)
    if not isinstance(raw, (list, dict)):
        parser.error("expect a candidate object or list of candidates")
    report = preflight(raw if isinstance(raw, list) else [raw], grow=args.grow, seed=args.seed,
                       star_nodes=args.star_nodes, side_nodes=args.side_nodes, edge_ratio=args.edge_ratio,
                       period_triples=args.period_triples,
                       known=known_periods(args.known, defaults=not args.ignore_builtins))
    report["input"] = args.input
    report["known_reports"] = [str(path) for path in args.known]
    report["built_in_known_periods"] = not args.ignore_builtins
    print(json.dumps(report, indent=2))
    return any(row["status"] == "INVALID_INPUT" for row in report["results"])


if __name__ == "__main__":
    raise SystemExit(main())
