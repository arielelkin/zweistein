"""Simultaneous distal-fan design with exact overhang implications."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm
import json
from pathlib import Path

import z3

from . import preflight, smith_angles, smith_period, verify
from .staggered_seam_closure import CERT
from .staggered_seam_pilot import (
    Pose, X, conj, encoded, full_interiors, mate_end, native_directions,
    neg, plus, rays_at, remote_caps, rot, solve, strip_attempt,
)

CAP = 18


def primitive(p):
    a,b = p
    denominator = lcm(a.denominator,b.denominator)
    return smith_angles._primitive((int(a*denominator),int(b*denominator)))


def star_relations(words):
    types = sorted({primitive(angle) for word in words for angle in word})
    side_gate = preflight.helper("arbitrary-overhang-side-cover-2026-12-01.py")
    together, _, overhang = side_gate["angle_relations"](types)
    return together, overhang

def ray_pair(direction_words, a, i, b, j):
    """The two outer rays bounding a gap between adjacent sectors."""
    aa, bb = rays_at(direction_words, a, i), rays_at(direction_words, b, j)
    if aa[1][0] == bb[0][0]:
        return bb[1], aa[0]
    if bb[1][0] == aa[0][0]:
        return aa[1], bb[0]
    raise ValueError("the designated distal sectors do not share their fixed ray")


def distal_site(directions, placed, body, cap):
    first, face = placed[body]
    part, _ = placed[cap]
    # The remote cap and the original central tile share native side 2.
    along = first.ray(directions[first.species][2])
    first_ray, last_ray = rays_at(directions, part, part.corner)
    match = next(edge for ray,edge in (first_ray,last_ray) if ray == along)
    other = mate_end(part, match, directions)
    lo, hi = ray_pair(directions, first, 3, part, other)

    first_sectors = rays_at(directions, first, 3)
    owners = []
    for ray in (lo, hi):
        rule, vertex = (first,3) if ray in first_sectors else (part,other)
        owners.append((rule, vertex, ray[1], None))
    return (face[3], lo[0], hi[0], *owners)


def overrun_sites(directions, lengths, d, placed, solver):
    p, face_p = placed[0]
    q, face_q = placed[1]
    r, _ = placed[2]
    s, _ = placed[3]
    side_r = rays_at(directions,r,r.corner)[0][1]
    side_s = rays_at(directions,s,s.corner)[0][1]
    over_left = lengths[r.species][side_r] - d
    over_right = lengths[s.species][side_s] + lengths[0][0] - d - lengths[1][0]
    solver.add(over_left >= 1, over_right >= 1)
    left = rays_at(directions,p,0)[1]
    right = rays_at(directions,q,0)[1]
    return [
        (face_p[0], left[0], neg(X), (p,0,left[1],None), (r,r.corner,side_r,over_left)),
        (face_q[0], right[0], X, (q,0,right[1],None), (s,s.corner,side_s,over_right)),
    ]


def fan_words(directions, first, last):
    if first == last:
        yield ()
        return
    if verify.cross(first,last) <= 0:
        return
    for species, word in enumerate(directions):
        for index in range(len(word)):
            for reflected in (False,True):
                bare = Pose(species,index,X,reflected)
                (a,_),(b,_) = rays_at(directions,bare,index)
                turn = rot(first,conj(a))
                end = rot(turn,b)
                pose = Pose(species,index,turn,reflected)
                for suffix in fan_words(directions,end,last):
                    yield pose, *suffix


def attach_fans(mode, solver, words, directions, lengths, d, placed, native, separation):
    """Attach alternative full angular fans using shared length variables."""
    together, overhang = star_relations(words)
    sites = [distal_site(directions,placed,0,5), distal_site(directions,placed,1,4)]
    if mode == "distal-and-overruns":
        sites += overrun_sites(directions,lengths,d,placed,solver)
    domain = {"mode":mode, "sites":[]}

    def face(pose, anchor):
        source = native[pose.species]
        return pose, [plus(anchor,pose.ray(verify.sub(v,source[pose.corner]))) for v in source]

    def shares(a,b):
        pa, fa = a
        pb, fb = b
        if pa.species != pb.species:
            return False
        n = len(fa)
        direction = 1 if pa.reflected == pb.reflected else -1
        axes_a = [pa.ray(v) for v in directions[pa.species]]
        axes_b = [pb.ray(v) for v in directions[pb.species]]
        equalities = []
        for start in range(n):
            if all(axes_a[i] == (axes_b[(start+i)%n] if direction == 1
                                  else neg(axes_b[(start-i-1)%n])) for i in range(n)):
                equalities.append(z3.And(*(v == w for i in range(n)
                    for v,w in zip(fa[i],fb[(start+direction*i)%n]))))
        return z3.Or(*equalities)

    def at_far_end(owner):
        pose, vertex, side, override = owner
        length = lengths[pose.species][side] if override is None else override
        other = (side+1)%len(words[pose.species]) if vertex == side else side
        return length, primitive(words[pose.species][other])

    def ray_condition(owner, neighbor):
        length_a, far_a = at_far_end(owner)
        length_b, far_b = at_far_end(neighbor)
        feasible = []
        if far_a in overhang:
            feasible.append(length_a < length_b)
        if far_b in overhang:
            feasible.append(length_b < length_a)
        if (far_a,far_b) in together:
            feasible.append(length_a == length_b)
        return feasible

    previous = []
    for idx, (anchor, first, last, before, after) in enumerate(sites):
        alternatives = []
        designs = list(fan_words(directions,first,last))
        record = {"rays":[encoded(first),encoded(last)],"angular_fans":len(designs),"far_end_compatible":0}
        domain["sites"].append(record)
        for option,fan in enumerate(designs):
            ends = [(p,p.corner,*rays_at(directions,p,p.corner)) for p in fan]
            owners = [before]+[(p,i,end[1],None) for p,i,_,end in ends]
            guests = [(p,i,start[1],None) for p,i,start,_ in ends]+[after]
            conditions = [ray_condition(owner,guest) for owner,guest in zip(owners,guests)]
            if not all(conditions):
                continue
            record["far_end_compatible"] += 1
            selector = z3.Bool(f"fan_{idx}_{option}")
            members = [face(p,anchor) for p in fan]
            solver.add(z3.Implies(selector,z3.And(*(z3.Or(*opts) for opts in conditions))))
            for member in members:
                for core in placed:
                    solver.add(z3.Implies(selector,z3.Or(separation(member,core),shares(member,core))))
                for other_selector,other in previous:
                    solver.add(z3.Implies(z3.And(selector,other_selector),
                                         z3.Or(separation(member,other),shares(member,other))))
            alternatives.append((selector,members))
        if not alternatives:
            return domain,[]
        solver.add(z3.PbEq([(selector,1) for selector,_ in alternatives],1))
        previous.extend((selector,member) for selector,members in alternatives for member in members)
    return domain,[(selector,rule,p) for selector,(rule,p) in previous]


def run(*, maximum=None, screen=True, output=None):
    saved = json.loads(CERT.read_text())
    witnesses = []
    systems = []

    def make_report(screened, phase):
        return {"schema":"arisearch-staggered-fans-v1","source":str(CERT.relative_to(preflight.REPO)),
                "remote_options_per_seed_cap":CAP,"maximum_systems":maximum,"phase":phase,
                "counts":dict(Counter(s["status"] for s in systems)),"systems":systems,
                "candidates":witnesses,"preflight":screened}

    for mode in ("distal","distal-and-overruns"):
        selected = [r for r in saved["candidates"] if r["id"] in {"staggered-013","staggered-015"}]
        for seed in selected:
            words = tuple(tuple(tuple(map(Fraction,a)) for a in word) for word in seed["angles"])
            directions = tuple(map(native_directions,words))
            flanks = tuple(Pose(p["species"],p["corner"],tuple(map(Fraction,p["turn"])),p["reflected"])
                           for p in seed["pose"][2:4])
            q = Pose(1,1,neg(X))
            p = Pose(0,1,X)
            r,s = flanks
            r_side = rays_at(directions,r,r.corner)[1][1]
            s_side = rays_at(directions,s,s.corner)[1][1]
            for option, remotes in enumerate(product(remote_caps(directions,q,1,r,r_side),
                                                     remote_caps(directions,p,1,s,s_side))):
                if option >= CAP:
                    break
                status, result = solve(words,flanks,remotes,forced_sites=mode)
                label = f"{seed['id']}-{mode}-{option+1:02d}"
                state = {"id":label,"source":seed["id"],"mode":mode,"status":status,
                         "remote_corners":[[p[0].species,p[0].corner,p[0].reflected] for p in remotes],
                         "site_census":result["forced_fans"] if status=="sat" else result}
                if status=="sat":
                    result["id"] = label
                    result["provenance"] = {"pilot":"staggered inverse extension","source":seed["id"]}
                    result["interior_species"] = full_interiors(result)
                    state["faces"] = result["measurements"]["tile_count"]
                    candidate, scale = preflight.normalized_candidate(result)
                    supplied, = preflight.supplied_patches(result,scale,candidate["polygons"])
                    result["strip_periods"] = strip_attempt(candidate,supplied)
                    witnesses.append(result)
                systems.append(state)
                if output:
                    state_report = make_report(None, "in-progress")
                    output.write_text(json.dumps(state_report,separators=(",",":"))+"\n")
                if maximum is not None and len(systems) >= maximum:
                    return make_report(None,"system-limit")
    screened = preflight.preflight([w for w in witnesses if w["strip_periods"]["status"] != "PERIODIC_WITNESS"],
                                   period_triples=32) if screen else None
    return make_report(screened,"complete")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--max-systems",type=int)
    parser.add_argument("--skip-preflight",action="store_true")
    args = parser.parse_args()
    result = run(maximum=args.max_systems, screen=not args.skip_preflight, output=args.output)
    args.output.write_text(json.dumps(result,separators=(",",":"))+"\n")
    print(result["counts"],[r["measurements"]["tile_count"] for r in result["candidates"]])
