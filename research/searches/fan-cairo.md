# Changing hub assignments in Cairo pentagons

18 December 2026. **Computational evidence with geometric reduction, independent review requested.**

## Claim

Consider any two convex pentagons with interior angles 90,120,90,120,120 degrees in cyclic order. If they admit an edge-to-edge plane tiling under isometries, they admit a periodic one with at most 36 faces in a translation cell. Either species may be omitted. This leaves unrestricted partial contacts open. Compare the [two-angle reduction](../lemmas/two-angle-pentagon-pair-cairo-reduction.md) and [distinct-side exclusion](../lemmas/cairo-distinct-side-edge-obstruction.md). No priority claim is made.

This is a variable-role continuation of the [binary fan search](fan-wang.md). In this construction either of the two right angles of a species can play the hub independently in each occurrence. Both experiments test attempts to reduce a Wang assembly to two congruence classes. No numerical tiling is constructed here.

## Coarse map forced by a whole-edge assembly

Every vertex consists of three 120° angles or four 90° angles, by the angle sum. Call these vertices triples and crosses. Every pentagon has exactly one side joining two triples, called its base. Two bases cannot emanate from the same triple in distinct directions, since the incident pentagon between them would have adjacent bases. Thus bases are a matching. A triple missed by the matching is called a defect.

In a square of side R, if N tiles meet the square, the number of triples therein is N+O(R), since each tile has three such angles counted with multiplicity and each triple has three incidences. The number of base endpoints counted without repetition is also N+O(R), since each tile contributes two endpoints and they are counted twice. The errors come from tiles in a fixed-width boundary strip, O(R) by positive minimum area and bounded diameter. Consequently defects number O(R). For any fixed distance a, the disks of radius a around defects cannot cover arbitrarily large squares (count defects in the enlarged square). There are thus arbitrarily large defect-free patches.

For clarity, root such patches at whole tiles near their centers, normalize the root by an isometry and extract a diagonal subsequence of rooted edge-neighbor balls. Finite branching holds since each specified edge has finitely many whole-edge partners and poses. Every fixed graph ball eventually lies within the defect-free region. The stabilized union has disjoint interiors, all edges paired and no defects. It is locally finite by the area bound, hence closed. It is open since paired edges cover both sides and finite cyclic vertex stars are complete, so covers the plane.

In this limit contract every base to a point, making each pentagon a quadrilateral. This gives a topological plane with every vertex of degree four. Indeed the contraction replaces two triples by a vertex with four remaining rays. These replacements can be performed in disjoint disk neighborhoods of a locally finite matching (a disk modulo a closed interior straight segment is a disk, as seen by nested stadium curves). Each face has just the single contracted side and retains four distinct vertices. The two crosses and the two contracted vertices alternate on each face.

This map is the square grid. Replacing faces by unit squares gives a locally Euclidean simply connected surface with a complete metric. For example, from any point in a closed square a path of length less than 1/2 stays in its finite union of vertex stars, as can be checked in the ring of eight adjacent unit squares with any identifications. Thus Cauchy tails lie in compact sets. Development gives the Euclidean plane as in [the binary fan proof](fan-wang.md), and successive neighboring unit squares develop to the usual grid. Place crosses on the even coordinate-sum class. Use even-even crosses as hubs and odd-odd ones as corners.

Group each four squares about a hub and undo the contractions. At a contracted vertex the four rays split into two consecutive pairs, one at either end of the restored base. Thus opposite incident hub rays go to different ends, as do the opposite corner rays. Each hub disk boundary between successive corners follows three edges, the middle one the restored base. The four original pentagons form a fan with full spokes. Its two-edge arms have their convex turns on the outside boundary, and the spoke endpoint between sectors has angle 240°. As in the binary fan proof the two-edge arm occurs first in counterclockwise traversal throughout, after one possible global reflection. The resulting coarse squares have the ordinary square-grid incidences.

## Exact finite search

Traverse a sector counterclockwise in the order H,R,C,B,T, where H is hub, C corner, and BT the base. Write its edge lengths as

    HR=a, RC=b, CB=c, BT=g, TH=d.

The other possible role choice, with the same two-edge-first convention, traverses C,R,H,T,B after reflection. Its lengths are (b,a,d,g,c). Both choices are admitted per species. Two consecutive sectors x,y in a hub disk must have d(x)=a(y). The side they define has lengths (c(x),g(x),b(y)) and turns +60°,−60°. Exactly the reversed length triple mates it. No matching between a base and a nonbase is needed in this construction, so their possible numerical coincidences may be ignored.

The [script](fan_cairo.py) enumerates restricted-growth words for all 4,140 partitions of the eight nonbase slots and both equality choices for the two bases. No constraint of polygon closure is imposed on these abstract patterns. Any actual pair gives a pattern and all gluings licensed by that pattern work for those shapes. Generate every ordered four-sector word from the four roles, keep cyclic spoke compatibility and retain only the ordered four side profiles. Merging coincident records loses no constraint because every star at a coarse corner has four right angles and choices of disk with the same profiles are independent. Repeatedly remove disks missing a possible reverse mate on some side. This preserves any plane tiling. For each surviving system search L by L toroidal and open grids, in that order at each size, starting at two. Each face begins with all remaining disks. Delete neighbor options lacking support across any shared side, branching on individual disks at a smallest nonsingleton face domain until all singleton choices agree or all cases fail.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan_cairo.py
```

Locked Python 3.12.16 standard library, deterministic with no seed, timeout or resource cap. Completed result over 8,280 patterns:

| First outcome | Count |
|---|---:|
| Removal leaves no disk | 6,818 |
| Size 2 torus | 1,450 |
| Size 3 torus | 12 |

Any given whole-edge assembly survives removal, so it admits a torus by this finite check. The torus consists of 4L² sectors, hence at most 36. Matching profiles and the fixed angles make the glued metric flat and orientable. Development gives actual periodic plane coverage by the [flat torus argument](fan-wang.md). The search supplies no independent proof traces. Neither a witness for an unrealizable pattern nor a periodic alternative for a different metric sharing just some equalities is needed. The missing step for unrestricted contacts is a substitute for the matching and quadrangulation when edges are split.
