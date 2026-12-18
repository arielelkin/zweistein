"""Inverse-design pilot for two differently hosted endpoints on one partial seam."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
import argparse
import json
from pathlib import Path
from random import Random

import z3

from . import preflight, smith_angles, smith_growth, smith_period, verify
from .smith_refinement_run import frozen_pairs

X = (Fraction(1), Fraction(0))
Y = (Fraction(0), Fraction(1))
Z = (Fraction(3, 5), Fraction(4, 5))
SEED = 101
WORD_SAMPLES = 11520
METRIC_SYSTEMS = 72
MAX_PATCHES = 24
LENGTH_RATIO = 24
SOLVER_LIMIT = 500_000


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(p):
    return (-p[0], -p[1])


def conj(p):
    return (p[0], -p[1])


def rot(a, b):
    return smith_angles.multiply_angles(a, b)


def power(z, n):
    result = X
    for _ in range(abs(n)):
        result = rot(result, z if n >= 0 else conj(z))
    return result


def angle_map(size, rays):
    """Enumerate exactly closed words in the finite native angle palette."""
    by_value = {v: i for i, v in enumerate(rays)}
    words = []
    target = X if size % 2 == 0 else neg(X)
    for indices in product(range(len(rays)), repeat=size-1):
        phase, half_turns = X, 0
        for i in indices:
            new = rot(phase, rays[i])
            half_turns += smith_angles._half(phase) != smith_angles._half(new)
            phase = new
        last = by_value.get(rot(target, conj(phase)))
        if last is not None and half_turns + (smith_angles._half(phase) != smith_angles._half(target)) == size-2:
            words.append(tuple(rays[i] for i in (*indices, last)))
    return words


def native_directions(word):
    directions = [X]
    for angle in word[1:]:
        directions.append(rot(directions[-1], neg(conj(angle))))
    return directions


@dataclass(frozen=True)
class Pose:
    species: int
    corner: int
    turn: tuple
    reflected: bool = False

    def ray(self, v):
        return rot(self.turn, conj(v) if self.reflected else v)


def rays_at(directions, pose, vertex):
    sides = (vertex, (vertex-1) % len(directions[pose.species]))
    outgoing = pose.ray(directions[pose.species][sides[0]])
    incoming = neg(pose.ray(directions[pose.species][sides[1]]))
    return ((incoming, sides[1]), (outgoing, sides[0])) if pose.reflected else (
        (outgoing, sides[0]), (incoming, sides[1]))


def fillers(directions, species, first, last):
    if verify.cross(first, last) <= 0:
        return
    for index in range(len(directions[species])):
        for reflected in (False, True):
            unrotated = Pose(species, index, X, reflected)
            (left, _), (right, _) = rays_at(directions, unrotated, index)
            factor = rot(first, conj(left))
            if rot(factor, right) == last:
                yield Pose(species, index, factor, reflected)


def mate_end(pose, side, directions):
    n = len(directions[pose.species])
    return (side + 1) % n if side == pose.corner else side


def remote_caps(directions, first, first_side, last, last_side):
    """List single corners filling the remaining sector at a whole radial seam."""
    a = mate_end(first, first_side, directions)
    b = mate_end(last, last_side, directions)
    a_rays, b_rays = rays_at(directions, first, a), rays_at(directions, last, b)
    if a_rays[1][0] == b_rays[0][0]:
        outer = (a_rays[0], first.species), (b_rays[1], last.species)
    elif b_rays[1][0] == a_rays[0][0]:
        outer = (b_rays[0], last.species), (a_rays[1], first.species)
    else:
        raise ValueError("two radial seam endpoint fans do not share a ray")
    (lo, lo_type), (hi, hi_type) = outer
    for species in (0, 1):
        for cap in fillers(directions, species, hi[0], lo[0]):
            left, right = rays_at(directions, cap, cap.corner)
            yield cap, a, (((species, left[1]), (hi_type, hi[1])),
                           ((species, right[1]), (lo_type, lo[1])))


def value(model, expr):
    exact = model.eval(expr, model_completion=True) if isinstance(expr, z3.ArithRef) else z3.RealVal(expr)
    return Fraction(exact.numerator_as_long(), exact.denominator_as_long())


def encoded(point):
    return [preflight.compact(v) for v in point]


def solve(words, flanks, remotes=(), *, forced_sites=None):
    directions = tuple(map(native_directions, words))
    lengths = [[z3.Real(f"l_{species}_{i}") for i in range(len(w))] for species, w in enumerate(words)]
    d = z3.Real("offset")
    solver = z3.SolverFor("QF_LRA")
    solver.set(rlimit=SOLVER_LIMIT, random_seed=SEED)
    native = []
    for ds, row in zip(directions, lengths):
        vertices = [(0, 0)]
        for direction, length in zip(ds, row):
            vertices.append(plus(vertices[-1], smith_period.mul(length, direction)))
            solver.add(length >= 1, length <= LENGTH_RATIO)
        solver.add(*(v == 0 for v in vertices.pop()))
        native.append(vertices)
    p0, q0 = lengths[0][0], lengths[1][0]
    solver.add(d >= 1, p0-d >= 1, d+q0-p0 >= 1)

    p, q = Pose(0, 0, X), Pose(1, 1, neg(X))
    r, s = flanks
    _, r_side = rays_at(directions, r, r.corner)[1]
    _, s_side = rays_at(directions, s, s.corner)[1]
    solver.add(lengths[r.species][r_side] == lengths[q.species][1],
               lengths[s.species][s_side] == lengths[p.species][1])

    placed = []

    def place(rule, anchor):
        face = [plus(anchor, rule.ray(verify.sub(v, native[rule.species][rule.corner])))
                for v in native[rule.species]]
        placed.append((rule, face))
        return face

    p_face = place(p, (0, 0))
    q_face = place(q, (d, 0))
    place(r, (d, 0))
    place(s, (p0, 0))
    for (cap, vertex, equalities), central in zip(remotes, (q_face, p_face)):
        for (i, j), (k, m) in equalities:
            solver.add(lengths[i][j] == lengths[k][m])
        place(cap, central[vertex])

    def separation(a, b):
        _, fa = a
        _, fb = b
        axes = []
        for current, other in ((a, fb), (b, fa)):
            rule, face = current
            sense = -1 if rule.reflected else 1
            for point, direction in zip(face, directions[rule.species]):
                axis = rule.ray(direction)
                axes.append(z3.And(*(sense * verify.cross(axis, verify.sub(v, point)) <= 0 for v in other)))
        return z3.Or(*axes)

    if remotes:
        solver.add(*(separation(a, b) for a, b in combinations(placed, 2)))
    optional = []
    domain = None
    if forced_sites:
        from .staggered_seam_inverse import attach_fans
        domain, optional = attach_fans(forced_sites, solver, words, directions, lengths, d,
                                       placed, native, separation)
        if not optional:
            return "impossible-angular-template", domain
    status = solver.check()
    if status != z3.sat:
        return str(status), domain
    model = solver.model()
    staged = [*placed, *((rule, face) for select, rule, face in optional
                        if z3.is_true(model.eval(select, model_completion=True)))]
    polygons = [[encoded(value(model, v) for v in p) for p in poly] for poly in native]
    faces = []
    pose_rows = []
    seen = set()
    for rule, poly in staged:
        region = [tuple(value(model, v) for v in p) for p in (poly[::-1] if rule.reflected else poly)]
        identity = rule.species, tuple(sorted(region))
        if identity in seen:
            continue
        seen.add(identity)
        faces.append({"tile": rule.species, "polygon": [encoded(p) for p in region]})
        pose_rows.append({"species": rule.species, "corner": rule.corner, "turn": encoded(rule.turn),
                          "reflected": rule.reflected})
    report = smith_growth.verify_patch(polygons, faces, frame="cartesian")
    result = {"polygons": polygons, "patches": [{"placements": faces}], "pose": pose_rows,
              "lengths": [[preflight.compact(value(model, v)) for v in row] for row in lengths],
              "offset": preflight.compact(value(model, d)), "measurements": report,
              "angles": [[encoded(r) for r in word] for word in words]}
    if domain is not None:
        result["forced_fans"] = domain
    return "sat", result


def full_interiors(patch):
    verified = patch["measurements"]
    boundary = [(tuple(map(Fraction, a)), tuple(map(Fraction, b)))
                for a, b in (row["edge"] for row in verified["exposed_segments"])]
    def on(p, a, b):
        ap, bp = verify.sub(p, a), verify.sub(p, b)
        return verify.cross(verify.sub(b, a), ap) == 0 and sum(x*y for x,y in zip(ap,bp)) <= 0

    interior = set()
    for row in patch["patches"][0]["placements"]:
        poly = [tuple(map(Fraction,p)) for p in row["polygon"]]
        touches = any(any(on(p,a,b) for p in poly) or
                      any(on(a,v,w) or on(b,v,w) for v,w in smith_period.edges(poly))
                      for a,b in boundary)
        if not touches:
            interior.add(row["tile"])
    return sorted(interior)


def strip_attempt(candidate, patch):
    """Check full straight-strip gluing using vertex-difference translations."""
    placements = [(row["tile"], verify.hull([tuple(map(Fraction, p)) for p in row["polygon"]]))
                  for row in patch["placements"]]
    points = sorted({point for _, poly in placements for point in poly})
    vectors = sorted({verify.sub(q, p) for p, q in combinations(points, 2)})
    basis_checks = 0
    area = sum(verify.area2(poly) for _, poly in placements) / 2
    for u in vectors:
        projections = [verify.cross(u, p) for p in points]
        span = max(projections) - min(projections)
        if span != area:
            continue
        x, y = u
        v = smith_period.mul(span / (x*x+y*y), (-y, x))
        boxes = [smith_period.lattice_coordinates(poly, u, v, span) for _, poly in placements]
        basis_checks += 1
        if all(not smith_period.translate_overlaps(poly, placements[j][1], boxes[i], boxes[j], u, v, same=i==j)
               for i, (_, poly) in enumerate(placements) for j in range(i, len(placements))):
            return {"bases_checked": basis_checks, **smith_period.witness_for(
                candidate, placements, (u, v), "whole staggered patch as straight strip")}
    return {"bases_checked": basis_checks, "status": "NO_WITNESS_WITHIN_BOUNDS"}


def pilot():
    rays = sorted({rot(power(Y, q), power(Z, k)) for q in range(4) for k in range(-2,3)},
                  key=lambda p: (-p[0], p[1]))
    rays = [p for p in rays if p[1] > 0 and p[0] <= Fraction(3,5)]
    words5, words6 = angle_map(5, rays), angle_map(6, rays)
    rng = Random(SEED)
    funnel = Counter()
    witnesses = []
    decisions = []
    tested = set()
    for _ in range(WORD_SAMPLES):
        words = rng.choice(words5), rng.choice(words6)
        funnel["angle_word_draws"] += 1
        if words[0][1] == words[1][1] or Y in (words[0][1], words[1][1]):
            continue
        directions = tuple(map(native_directions, words))
        p, q = Pose(0, 1, X), Pose(1, 1, neg(X))
        p_ray = rays_at(directions, p, 1)[0][0]
        q_ray = rays_at(directions, q, 1)[0][0]
        for r,s in product(fillers(directions, 0, neg(X), q_ray), fillers(directions, 1, X, p_ray)):
            r_side = rays_at(directions, r, r.corner)[1][1]
            s_side = rays_at(directions, s, s.corner)[1][1]
            key = (words, r, s)
            if key in tested:
                continue
            tested.add(key)
            funnel["two_staggered_junctions"] += 1
            q_caps = list(remote_caps(directions, q, 1, r, r_side))
            p_caps = list(remote_caps(directions, p, 1, s, s_side))
            found = False
            for remotes in product(q_caps, p_caps):
                funnel["six_tile_systems"] += 1
                status, patch = solve(words, (r,s), remotes)
                funnel["six_tile_" + status] += 1
                if patch:
                    found = True
                    break
            if not found:
                status, patch = solve(words, (r,s))
                funnel["four_tile_" + status] += 1
            decisions.append({"angles": [[encoded(v) for v in w] for w in words], "flanks": [
                {"corner": e.corner, "turn": encoded(e.turn), "reflected": e.reflected} for e in (r,s)],
                "two_remote_pose_options": [len(q_caps), len(p_caps)], "terminal_status": status,
                "terminal_tiles": patch["measurements"]["tile_count"] if patch else None})
            if patch:
                patch["id"] = f"staggered-{len(tested):03d}"
                patch["provenance"] = {"pilot": "staggered seam", "seed": SEED, "metric_system": len(tested)}
                patch["interior_species"] = full_interiors(patch)
                candidate, scale = preflight.normalized_candidate(patch)
                supplied, = preflight.supplied_patches(patch, scale, candidate["polygons"])
                patch["strip_periods"] = strip_attempt(candidate, supplied)
                witnesses.append(patch)
                funnel["drawing_witnesses"] += 1
                if patch["interior_species"] == [0,1]:
                    funnel["both_species_interior"] += 1
            if len(tested) >= METRIC_SYSTEMS or len(witnesses) >= MAX_PATCHES:
                break
        if len(tested) >= METRIC_SYSTEMS or len(witnesses) >= MAX_PATCHES:
            break

    earlier = {preflight.pair_signature(preflight.normalized_candidate(r)[0]["polygons"]): r["id"]
               for r in frozen_pairs()}
    unknown = []
    for patch in witnesses:
        shape, _ = preflight.normalized_candidate(patch)
        duplicate = earlier.get(preflight.pair_signature(shape["polygons"]))
        if duplicate:
            patch["earlier_smith_duplicate"] = duplicate
            funnel["earlier_smith_duplicates"] += 1
        elif patch["strip_periods"]["status"] == "PERIODIC_WITNESS":
            funnel["whole_patch_strips"] += 1
        else:
            unknown.append(patch)
    screened = preflight.preflight(unknown, period_triples=32)
    return {"schema": "arisearch-staggered-seam-pilot-v1",
            "domain": {"seed": SEED, "angle_word_draw_cap": WORD_SAMPLES,
                       "angular_stage_system_cap": METRIC_SYSTEMS, "witness_cap": MAX_PATCHES,
                       "length_ratio_cap": LENGTH_RATIO, "z3_rlimit": SOLVER_LIMIT,
                       "exact_angle_pool": [encoded(v) for v in rays],
                       "pentagon_words": len(words5), "hexagon_words": len(words6),
                       "z3": z3.get_version_string()},
            "funnel": dict(funnel), "scanned_systems": decisions, "candidates": witnesses,
            "preflight": screened}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    fixed = parser.parse_args()
    result = pilot()
    fixed.output.write_text(json.dumps(result, indent=2) + "\n")
    print(result["funnel"])
