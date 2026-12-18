"""Enumerate convex carriers in fixed triangular-lattice Sphinx supertiles."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import itertools
import json
from pathlib import Path
import platform

from ortools.sat.python import cp_model
import ortools


SPHINX = ((0, 0), (3, 0), (2, 1), (1, 1), (0, 2))
SPLITS = {
    "x": (((0, 0), (1, 0), (1, 1), (0, 2)),
          ((1, 0), (3, 0), (2, 1), (1, 1))),
    "y": (((0, 0), (3, 0), (2, 1), (0, 1)),
          ((0, 1), (1, 1), (0, 2))),
    "s": (((0, 0), (2, 0), (0, 2)),
          ((2, 0), (3, 0), (2, 1), (1, 1))),
}
ACTIONS = tuple(itertools.product(range(2), range(6)))
UNIT = ((0, 0), (1, 0), (0, 1))
CERTIFICATE = Path("research/certificates/sphinx-fusion-sweep-2026-12-18.json")


def image(point, action):
    x, y = point
    mirror, turns = action
    if mirror:
        x, y = y, x
    for _ in range(turns):
        x, y = -y, x + y
    return x, y


def move(polygon, action, offset):
    dx, dy = offset
    return tuple((x + dx, y + dy) for x, y in (image(p, action) for p in polygon))


def bounds(points):
    x, y = zip(*points)
    diagonal = [a + b for a, b in points]
    return min(x), max(x), min(y), max(y), min(diagonal), max(diagonal)


def merge_bounds(a, b):
    return min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3]), min(a[4], b[4]), max(a[5], b[5])


def box_triangles(box):
    xl, xh, yl, yh, sl, sh = box
    for x in range(xl, xh):
        for d in (0, 1):
            for y in range(max(yl, sl - x - d), min(yh, sh - x - d)):
                yield x, y, d


def vertices(atom):
    x, y, d = atom
    if d:
        return (x + 1, y + 1), (x, y + 1), (x + 1, y)
    return (x, y), (x + 1, y), (x, y + 1)


def cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def area(polygon):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(polygon, polygon[1:] + polygon[:1])))


def polygon_atoms(polygon):
    # All source pieces are convex except Sphinx, which is the disjoint union
    # of the two x-split polygons. Centroids of unit triangles are never on a
    # supporting lattice line, so the strict winding test is exact.
    xl, xh, yl, yh, sl, sh = bounds(polygon)
    edges = list(zip(polygon, polygon[1:] + polygon[:1]))
    atoms = set()
    for atom in box_triangles((xl, xh, yl, yh, sl, sh)):
        x, y, d = atom
        px, py = 3 * x + 1 + d, 3 * y + 1 + d
        inside = False
        for (ax, ay), (bx, by) in edges:
            if (3 * ay > py) != (3 * by > py):
                delta = (3 * bx - 3 * ax) * (py - 3 * ay) - (px - 3 * ax) * (3 * by - 3 * ay)
                if (delta > 0) == (by > ay):
                    inside = not inside
        if inside:
            atoms.add(atom)
    return frozenset(atoms)


def dissection():
    parent = polygon_atoms(tuple((2 * x, 2 * y) for x, y in SPHINX))
    placements = {}
    for action in ACTIONS:
        for i, j in itertools.product(range(-3, 7), range(-3, 7)):
            occupancy = polygon_atoms(move(SPHINX, action, (i, j)))
            if occupancy <= parent:
                assert len(occupancy) == 6
                placements[occupancy] = (action, (i, j))
    by_atom = [tuple(p for p in placements if atom in p) for atom in sorted(parent)]
    by_atom = dict(zip(sorted(parent), by_atom))

    def cover(todo):
        if not todo:
            yield ()
            return
        for p in by_atom[min(todo)]:
            if p <= todo:
                for rest in cover(todo - p):
                    yield (placements[p],) + rest

    solutions = list(cover(parent))
    assert len(parent) == 24 and len(solutions) == 1
    return solutions[0]


def source_patch(order, rule, mode):
    if order == 0:
        return (SPHINX,) if mode == "whole" else SPLITS[mode]
    previous = source_patch(order - 1, rule, mode)
    scale = 2 ** (order - 1)
    return tuple(
        move(p, action, (scale * dx, scale * dy))
        for action, (dx, dy) in rule for p in previous
    )


def hull(points):
    points = sorted(set(points))
    if len(points) < 3:
        return tuple(points)
    halves = []
    for ordered in (points, reversed(points)):
        half = []
        for p in ordered:
            while len(half) >= 2 and cross(*half[-2:], p) <= 0:
                half.pop()
            half.append(p)
        halves.extend(half[:-1])
    return tuple(halves)


def box_polygon(box):
    xl, xh, yl, yh, sl, sh = box
    points = {(x, y) for x in (xl, xh) for y in (yl, yh)}
    points.update((x, s - x) for x in (xl, xh) for s in (sl, sh))
    points.update((s - y, y) for y in (yl, yh) for s in (sl, sh))
    return hull((x, y) for x, y in points if xl <= x <= xh and yl <= y <= yh and sl <= x + y <= sh)


def normalize(polygon):
    anchor = min(polygon)
    return tuple(sorted((x - anchor[0], y - anchor[1]) for x, y in polygon))


@lru_cache(maxsize=16384)
def signature(polygon):
    return min(normalize(move(polygon, action, (0, 0))) for action in ACTIONS)


def neighbors(atom):
    x, y, d = atom
    shift = 2 * d - 1
    return (x, y, 1 - d), (x + shift, y, 1 - d), (x, y + shift, 1 - d)


def polygon_by_key(key):
    return hull(key)


def side_counts(key):
    return len(key)


def enumerate_fusions(polygons, cap):
    owner = {}
    adjacent = [set() for _ in polygons]
    supports = [bounds(p) for p in polygons]
    for i, polygon in enumerate(polygons):
        atoms = polygon_atoms(polygon)
        assert len(atoms) == area(polygon)
        for t in atoms:
            assert t not in owner
            owner[t] = i
    for t, i in owner.items():
        for u in neighbors(t):
            j = owner.get(u, i)
            if j != i:
                adjacent[i].add(j)
    seen_boxes = set()
    pending = []
    stats = Counter()
    fusion_polygons = {}

    def add_closure(box):
        while box not in seen_boxes:
            seen_boxes.add(box)
            members = set()
            enlarged = box
            for t in box_triangles(box):
                i = owner.get(t)
                if i is None:
                    stats["outside"] += 1
                    return
                if i not in members:
                    members.add(i)
                    if len(members) > cap:
                        stats["over_cap"] += 1
                        return
                    enlarged = merge_bounds(enlarged, supports[i])
            if enlarged == box:
                cluster = tuple(sorted(members))
                assert cluster not in fusion_polygons
                pending.append(cluster)
                fusion_polygons[cluster] = box_polygon(box)
                stats["closed"] += 1
                return
            stats["expanded"] += 1
            box = enlarged
        stats["reused_box"] += 1

    for source_bounds in supports:
        add_closure(source_bounds)
    for cluster in pending:
        frontier = set().union(*(adjacent[i] for i in cluster)).difference(cluster)
        box = bounds(fusion_polygons[cluster])
        if len(cluster) < cap:
            for j in sorted(frontier):
                add_closure(merge_bounds(box, supports[j]))
    assert len(pending) == len(fusion_polygons)
    return fusion_polygons, owner, dict(sorted(stats.items()))


@lru_cache(maxsize=16384)
def escape(key):
    p = polygon_by_key(key)
    if side_counts(key) <= 4:
        return "triangle-or-quadrilateral"
    center = p[0][0] + p[len(p) // 2][0], p[0][1] + p[len(p) // 2][1]
    if all((center[0] - x, center[1] - y) in p for x, y in p):
        return "centrally-symmetric-hexagon"
    return None


def boundary_layers(owner, n):
    edge = {t for t in owner if any(u not in owner for u in neighbors(t))}
    band = set(edge)
    for _ in range(n - 1):
        edge = {u for t in edge for u in neighbors(t) if u in owner and u not in band}
        band.update(edge)
    return frozenset(owner[t] for t in set(owner) - band)


def pair_domains(fusions, core, screened):
    by_tile = {t: set() for t in core}
    shapes = set()
    for cluster, key in fusions.items():
        if screened and escape(key):
            continue
        shapes.add(key)
        for t in cluster:
            if t in by_tile:
                by_tile[t].add(key)
    if not by_tile or not all(by_tile.values()):
        return set()
    first = min((sorted(v) for v in by_tile.values()), key=lambda v: (len(v), v))
    pairs = {tuple(sorted((a, b))) for a in first for b in shapes if a != b}
    for options in by_tile.values():
        pairs = {p for p in pairs if p[0] in options or p[1] in options}
    return pairs


def solver():
    engine = cp_model.CpSolver()
    engine.parameters.num_search_workers = 1
    engine.parameters.random_seed = 0
    engine.parameters.max_deterministic_time = 2.0
    return engine


def solve_pairs(fusions, core, pairs):
    counts = Counter()
    examples = []
    classes = defaultdict(list)
    for cluster, key in fusions.items():
        classes[key].append(cluster)
    for keys in sorted(pairs):
        model = cp_model.CpModel()
        incidence = defaultdict(list)
        options = [(cluster, j) for j, key in enumerate(keys) for cluster in classes[key]]
        variables = [model.new_bool_var(str(i)) for i in range(len(options))]
        for variable, (cluster, _) in zip(variables, options):
            for tile in cluster:
                incidence[tile].append(variable)
        for tile, covering in sorted(incidence.items()):
            if tile in core:
                model.add_exactly_one(covering)
            else:
                model.add_at_most_one(covering)
        for j in (0, 1):
            model.add_bool_or(v for v, (_, k) in zip(variables, options) if j == k)
        engine = solver()
        status = engine.solve(model)
        counts[engine.status_name(status)] += 1
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            solution = [c for v, (c, _) in zip(variables, options) if engine.value(v)]
            occupation = Counter(t for cluster in solution for t in cluster)
            assert all(v == 1 for v in occupation.values()) and core <= occupation.keys()
            examples.append({"classes": keys, "cover": solution})
    return dict(sorted(counts.items())), examples


def small_lattice_torus(keys, widths=(4, 6, 8, 10, 12)):
    # True torus model on independent lattice translations (w, 0), (0, h).
    # At most 144 rhombic lattice cells and at least one tile of each species.
    candidates = []
    for w in widths:
        for h in widths:
            if h > w:
                continue
            if len(keys) == 1:
                if 2 * w * h % area(hull(keys[0])):
                    continue
            elif not any(
                n * area(hull(keys[0])) < 2 * w * h
                and (2 * w * h - n * area(hull(keys[0]))) % area(hull(keys[1])) == 0
                for n in range(1, 2 * w * h // area(hull(keys[0])) + 1)
            ):
                continue
            candidates.append((w, h))
    for w, h in sorted(candidates, key=lambda p: (p[0] * p[1], p)):
        universe = set(itertools.product(range(w), range(h), range(2)))
        lookup = {}
        for j, key in enumerate(keys):
            orientations = sorted({normalize(move(key, a, (0, 0))) for a in ACTIONS})
            for polygon in orientations:
                atoms = polygon_atoms(hull(polygon))
                for i, k in itertools.product(range(w), range(h)):
                    occurrence = frozenset(((x + i) % w, (y + k) % h, d) for x, y, d in atoms)
                    if len(occurrence) == len(atoms):
                        lookup[(j, occurrence)] = ((i, k), polygon)
        model = cp_model.CpModel()
        incidence = defaultdict(list)
        species = defaultdict(list)
        variables = {}
        for j, occurrence in lookup:
            v = model.new_bool_var(str(len(variables)))
            variables[(j, occurrence)] = v
            species[j].append(v)
            for atom in occurrence:
                incidence[atom].append(v)
        if set(incidence) != universe:
            continue
        for t in sorted(universe):
            model.add_exactly_one(incidence[t])
        for j in range(len(keys)):
            model.add_bool_or(species[j])
        engine = solver()
        status = engine.solve(model)
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            placed = [
                (j, *lookup[j, occurrence])
                for (j, occurrence), v in variables.items() if engine.value(v)
            ]
            return {"periods": ((w, 0), (0, h)), "placements": placed}
    return None


def report(order, cap, rule, mode, torus_cache, full=False, sample=False):
    polygons = source_patch(order, rule, mode)
    fusions, owner, stats = enumerate_fusions(polygons, cap)
    by_cluster = {cluster: signature(polygon) for cluster, polygon in fusions.items()}
    keys = sorted(set(by_cluster.values()))
    tally = Counter((len(cluster), len(polygon)) for cluster, polygon in fusions.items())
    by_site = [sum(i in k for k in by_cluster) for i in range(len(polygons))] if sample else None
    h = {"order": order, "cap": cap, "mode": mode, "pieces": len(polygons), "atoms": len(owner),
         "classes": len(keys), "placements": len(fusions),
         "sizes_and_sides": [[*k, v] for k, v in sorted(tally.items())], "closure": stats,
         "class_counts_by_sides": dict(sorted(Counter(map(len, keys)).items())),
         "easy_singletons": dict(sorted(Counter(escape(k) for k in keys if escape(k)).items())),
         "variants": []}
    witnesses = []
    for depth in (2, 4):
        core = boundary_layers(owner, depth)
        missing = core - {i for k in fusions for i in k}
        unscreened = pair_domains(by_cluster, core, screened=False)
        screened = pair_domains(by_cluster, core, screened=True)
        for k in sorted({k for pair in screened for k in pair}):
            if k not in torus_cache:
                torus_cache[k] = small_lattice_torus((k,))
        remaining = {pair for pair in screened if all(torus_cache[k] is None for k in pair)}
        all_status, unscreened_examples = solve_pairs(by_cluster, core, unscreened) if full else ({}, [])
        status, examples = solve_pairs(by_cluster, core, remaining)
        cert = {"depth": depth, "core_pieces": len(core), "uncoverable": len(missing),
                "pairs_before_screen": len(unscreened), "all_pair_cover_solver": all_status,
                "after_easy_singletons": len(screened), "after_lattice_singletons": len(remaining),
                "cover_solver": status}
        for e in examples:
            cert.setdefault("surviving_pairs", []).append(e["classes"])
            e["small_mixed_torus"] = small_lattice_torus(e["classes"])
            witnesses.append(e)
        if sample:
            cert["geometry"] = {"uncoverable": sorted(missing), "core": sorted(core),
                                "all_pair_covers": unscreened_examples}
        h["variants"].append(cert)
    if sample:
        # Keep bounded drawing geometry. Every source piece is retained; example
        # macrotile polygons are restricted to the strongest uncovered core.
        h["geometry"] = {"source": polygons, "fusions": [{"pieces": c, "polygon": p} for c, p in fusions.items()],
                         "coverage_count": by_site, "surviving_covers": witnesses}
    return h


def write_json(path, payload):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")
    temp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=CERTIFICATE)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rule = dissection()
    payload = {"schema": 1, "basis": ["(1,0)", "(1/2,sqrt(3)/2)"], "sphinx": SPHINX,
               "rule": rule, "splits": SPLITS, "versions": {"python": platform.python_version(), "ortools": ortools.__version__},
               "completed": []}
    # Orders 3–6 are 64, 256, 1,024 and 4,096 Sphinxes. Split order 5 has
    # 2,048 source pieces. Order 3 retains the full finite geometry.
    domains = [(n, 64, "whole", n == 3, n == 3) for n in range(3, 7)]
    domains.extend((n, 16, cut, n == 3, n == 3) for cut in SPLITS for n in range(3, 6))
    payload["domains"] = [(n, cap, cut) for n, cap, cut, _, _ in domains]
    torus_cache = {}
    for order, cap, cut, full, sample in domains:
        result = report(order, cap, rule, cut, torus_cache, full, sample)
        payload["completed"].append(result)
        if not args.check:
            write_json(args.out, payload)
        print(f"{cut:>5} order {order}: {result['pieces']} pieces, {result['placements']} convex placements,"
              f" {result['classes']} classes, pairs "
              f"{[(v['pairs_before_screen'], v['after_lattice_singletons']) for v in result['variants']]}", flush=True)
    if args.check:
        assert json.loads(args.out.read_text()) == json.loads(json.dumps(payload))


if __name__ == "__main__":
    main()
