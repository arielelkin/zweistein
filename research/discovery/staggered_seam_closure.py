"""Exact forced-sector extension of the two unresolved staggered-seam patches."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cmp_to_key
from itertools import product
import json
from pathlib import Path

from . import preflight, smith_angles, smith_growth, smith_period, verify

CERT = preflight.REPO / "research/certificates/staggered-seam-pilot-2026-12-18.json"
FOCUS = ("staggered-013", "staggered-015")
NODE_CAP = 144
ADDITION_CAP = 5
FAN_CAP = 20_000
ORIGIN = (Fraction(0), Fraction(0))


def scale(a, factor):
    return tuple(v * factor for v in a)


def unit(direction):
    squared = sum(v*v for v in direction)
    magnitude = smith_growth._rational_sqrt(squared)
    if magnitude is None:
        raise ValueError("the forced fan requires exact rational unit directions")
    return scale(direction, 1/magnitude)


def conj(a):
    return (a[0], -a[1])


def rotate(a, b):
    return smith_angles.multiply_angles(a, b)


def on_segment(p, a, b):
    return verify.cross(verify.sub(b,a), verify.sub(p,a)) == 0 and sum(
        x*y for x,y in zip(verify.sub(p,a), verify.sub(p,b))) <= 0


def sector(poly, point):
    for i, (a, b) in enumerate(smith_period.edges(poly)):
        if point == a:
            return unit(verify.sub(b,a)), unit(verify.sub(poly[i-1],a))
        if point != b and on_segment(point, a, b):
            direction = unit(verify.sub(b,a))
            return direction, scale(direction,-1)
    return None


def angular_order(a, b):
    first, last = smith_angles._half(a), smith_angles._half(b)
    if first != last:
        return int(first) - int(last)
    sine = verify.cross(a,b)
    return int(sine < 0) - int(sine > 0)


def gaps(polygons, point, *, proper_only=True):
    occupied = [s for p in polygons if (s := sector(p, point))]
    rays = sorted({r for pair in occupied for r in pair}, key=cmp_to_key(angular_order))
    offsets = {r:i for i,r in enumerate(rays)}
    count = len(rays)
    covered = set()
    for a,b in occupied:
        i,j = offsets[a],offsets[b]
        steps = {(i+k)%count for k in range((j-i)%count)}
        if steps & covered:
            raise ValueError("overlapping sectors in an exact patch")
        covered.update(steps)
    for i in covered:
        start = (i+1) % count
        if start in covered:
            continue
        end = start
        while end not in covered:
            end = (end+1)%count
        if not proper_only or verify.cross(rays[start],rays[end]) > 0:
            yield rays[start],rays[end]


def corner_poses(polygons):
    result = []
    for i, polygon in enumerate(polygons):
        for reflected in (False, True):
            oriented = tuple(conj(p) for p in polygon[::-1]) if reflected else polygon
            for j, p in enumerate(oriented):
                relative = tuple(verify.sub(q,p) for q in oriented)
                a, b = unit(relative[(j+1)%len(relative)]), unit(relative[j-1])
                result.append((i, relative, a, b))
    return result


def pack_fan(corners, patch, point, first, last, budget):
    """Fill a proper sub-pi sector in exact cyclic order by anchored native corners."""
    if first == last:
        yield patch
        return
    used = set()
    for species, relative, native_a, native_b in corners:
        budget[0] += 1
        if budget[0] > FAN_CAP:
            raise TimeoutError("forced fan placement cap")
        transform = rotate(first,conj(native_a))
        end = rotate(transform,native_b)
        if end != last and verify.cross(end,last) <= 0:
            continue
        placed = verify.hull([smith_period.add(point,rotate(transform,p)) for p in relative])
        identity = (species, placed)
        if identity in used or any(verify.interiors_overlap(placed,p) for _,p in patch):
            continue
        used.add(identity)
        yield from pack_fan(corners, (*patch,identity), point, end, last,budget)


def encode(p):
    return [preflight.compact(v) for v in p]


def placements(patch):
    return [{"tile":i,"polygon":[encode(p) for p in poly]} for i,poly in patch]


def buried_roots(candidate, patch):
    coords = placements(patch)
    checked = smith_growth.verify_patch(candidate["polygons"], coords, frame="cartesian")
    boundary = [(tuple(map(Fraction,a)),tuple(map(Fraction,b)))
                for a,b in (row["edge"] for row in checked["exposed_segments"])]
    return [i for i, (_,poly) in enumerate(patch[:2]) if not any(
        any(on_segment(p,a,b) for p in poly) or
        any(on_segment(a,v,w) or on_segment(b,v,w) for v,w in smith_period.edges(poly))
        for a,b in boundary)]


def extend(candidate, seed):
    polygons = tuple(tuple(tuple(map(Fraction, p)) for p in poly) for poly in candidate["polygons"])
    corners = corner_poses(polygons)
    roots = [p for _,p in seed[:2]]
    root_sizes = len(seed)
    nodes = []
    pending = [seed]
    visited = set()
    checks = Counter()
    retained = []
    while pending and len(nodes) < NODE_CAP:
        patch = pending.pop()
        signature = tuple(sorted(patch))
        if signature in visited:
            continue
        visited.add(signature)
        figures = [p for _,p in patch]
        node = {"patch": placements(patch), "tiles": len(patch)}
        nodes.append(node)
        buried = buried_roots(candidate, patch)
        if buried == [0,1]:
            node["status"] = "BURIED_ROOTS"
            retained.append(node)
            continue
        if len(patch) - root_sizes >= ADDITION_CAP:
            node["status"] = "ADDITION_CAP"
            retained.append(node)
            continue
        vertices = sorted({p for poly in figures for p in poly})
        angular = [(0 if any(sector(p,v) for p in roots) else 1, v, a, b)
                   for v in vertices for a,b in gaps(figures,v)]
        # Necessary tests on every proper angular gap may kill this occurrence.
        # If all have a fan, branch on the smallest domain at a root first.
        eligible = []
        budget = [0]
        for rank, point, start, end in angular:
            try:
                allowed = list(pack_fan(corners, patch, point, start, end,budget))
            except TimeoutError:
                node["status"] = "FAN_CAP"
                retained.append(node)
                break
            checks["angular_gaps"] += 1
            if not allowed:
                node.update(status="NO_DISJOINT_FAN", gap={"vertex":encode(point),
                            "rays":[encode(start),encode(end)],"touches_root":rank == 0})
                break
            eligible.append((rank,len(allowed),point,start,end,allowed))
        else:
            if eligible:
                rank, size, point, start, end, allowed = min(eligible, key=lambda row: row[:5])
                node.update(status="BRANCHED", gap={"vertex":encode(point),
                        "rays":[encode(start),encode(end)],"touches_root":rank == 0},
                        compatible_fans=size)
                pending.extend(allowed)
            else:
                node["status"] = "NO_PROPER_SECTOR_TO_FORCE"
                retained.append(node)
    return {"nodes":nodes, "retained":len(retained), "pending":len(pending),
            "checks":dict(checks), "terminal_counts":dict(Counter(n["status"] for n in nodes)),
            "status":"UNRESOLVED" if retained or pending else "EXCLUDED_FIXED_PATCH"}


def challenge(row):
    candidate, factor = preflight.normalized_candidate(row)
    exact, = preflight.supplied_patches(row,factor,candidate["polygons"])
    seed = tuple((item["tile"],verify.hull([tuple(map(Fraction,p)) for p in item["polygon"]]))
                 for item in exact["placements"])
    closure = extend(candidate,seed)
    period = preflight.periods.search_periods(candidate,max_three_tile_motifs=384)
    checks, witness = preflight.detect_patch_period(candidate,[exact])
    return {"id":row["id"], "coordinate_multiplier":str(factor), "candidate":candidate,
            "closure":closure,"periods":period,"patch_periods":checks,"patch_witness":witness}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    saved = json.loads(CERT.read_text())
    rows = [challenge(row) for row in saved["candidates"] if row["id"] in FOCUS]
    result = {"source":str(CERT.relative_to(preflight.REPO)),
              "domain":{"node_cap":NODE_CAP,"additions":ADDITION_CAP,"fan_pose_cap":FAN_CAP},
              "rows":rows}
    args.output.write_text(json.dumps(result,separators=(",",":")) + "\n")
    for row in rows:
        print(row["id"], row["closure"]["status"], row["closure"]["terminal_counts"],
              [r["status"] for r in row["periods"]["runs"]])
