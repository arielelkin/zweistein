# A periodic alternative for binary fans on three regular maps

18 December 2026. **Computational evidence with a geometric reduction, independent review requested.** This rules out a particular compression of a Wang encoding, subject to the finite computations. No candidate pair or new concrete plane tiling is asserted.

## Claim and hypotheses

Suppose two unmarked convex polygons with at least five genuine sides each admit even one plane assembly of the following kind. Both species need not occur.

* The assembly is grouped into disks with designated corners and simple polygonal paths joining successive corners. Their coarse incidence map, including the cyclic orders, is the regular triangular, square or honeycomb tessellation. Thus two adjacent disks share the same entire boundary path traversed oppositely. No regularity of lengths or angles is assumed.
* In each disk there is one interior hub and one sector per corner. A sector is one polygon with its two sides at the hub glued in full to neighboring sectors as spokes. Its designated coarse corner is a genuine vertex separated from both spoke endpoints by at least one edge along the outside path. Consecutive sectors contribute the two arms meeting at the intervening spoke endpoint. All sides are genuine, without flat intermediate vertices.
* For each species the roles of hub and designated corner are fixed up to congruence, including reflections. The assembly may initially use either hand independently. In particular there is no assumption identifying the poses by a marking.

Then these polygon classes admit a periodic plane tiling. This conclusion needs no recognizability, since the one assembly provides enough information to create an escape. It does not cover changing which native vertices play the two roles, or sectors that cross the coarse corners, or extra interior pieces.

The motivating comparison is [Džuklevski, pp. 4–5 and Fig. 4](https://arxiv.org/pdf/2612.06357), consulted directly on arXiv on 18 December 2026 following the [literature record](../literature/fixed-cardinality-2026-12-18.md). The four-pentagon alternative there motivates replacing independently colored pieces by two species in many poses. No assertion about its precise incidence or its correctness is needed. The [row junction test](multiplier-junctions.md) concerns changing a square-grid vertex. Here the coarse cells themselves can bend and move. No external tiling classification or novelty claim is used.

## Geometry

Each coarse side has two convex arms joined at one spoke endpoint. Each internal arm vertex is a strictly positive turn in counterclockwise traversal. Every such turn must be a negative turn for the opposite disk, possible only at its spoke endpoint. Thus each side of each disk has at most one internal arm vertex. A sector with p sides contributes p−4 of these. In an n-sector disk each sector contributes at least one and there are at most n contributions, hence every sector is pentagonal and every side has exactly one such turn. Moreover every spoke endpoint is a negative turn since the opposite disk needs its one positive turn.

A pentagon has one two-edge arm and one one-edge arm. If the two-edge arm comes first on a side in counterclockwise traversal, the next sector ends that side with its one-edge arm, so starts the next with its two-edge arm. Thus this handedness is common throughout the disk. Opposite traversal negates turns and reverses order, preserving the sequence positive then negative. Connectedness makes the hand common to the plane. Reflect globally if necessary to put the two-edge arm first.

Write a binary letter at each corner for the species of its sector. Given the hand, the two fixed roles determine the sector up to direct isometry. A disk word can be used if adjacent letters have matching spoke lengths and the hub angles sum to one full turn. These conditions suffice. Place the sectors around the hub on successive wedges of their given angles. Each polygon lies within its wedge by convexity and matches both bounding spokes exactly. Different sectors have disjoint interiors, giving an embedded disk. The angular condition either imposes a fixed Hamming weight or is automatic, because each angle depends on just one letter. The spoke condition is a set of allowed consecutive pairs. All cyclic rotations are available.

For each allowed adjacent pair ij, the whole oriented side from i to j is determined by the two sectors glued along their spoke. Encode it by its three lengths and two signed turns in order. Opposite mating reverses the lengths and reverses and negates the turns. On the four tokens 00,01,10,11 this induces a symmetric relation M, with unusable tokens isolated. It satisfies

    i M j, j M k, k M h  imply  i M h

because reversal is an involution. The labels here stand for tokens. At a coarse vertex the angles depend only on the incident letters. If they differ, a fixed number of ones occurs there. A count of zero or full degree would imply only one species anywhere, so one may restrict to the words of that species and drop the count. Otherwise exchange species if necessary so the count is at most half the degree. If angles agree, the count constraint is absent. All asserted numerical angle sums follow from the starting assembly.

## Why a symbolic torus is sufficient

Glue one disk per face of the symbolic torus along the corresponding paths by arclength. The topological result is the indicated torus, since a boundary homeomorphism of each model face extends over its disk. The metric is locally Euclidean. At bends matching turns give complementary angles to a full turn. At coarse vertices the count rule gives a full turn, and the hubs and internal spokes were already flat. The lifted surface is complete by compactness of the base and the local isometry of the covering. It is the Euclidean plane by the standard complete simply connected flat surface theorem (equivalently develop local charts along paths, using simple connectivity for consistency and completeness to lift all straight segments, giving a covering of the plane). Deck transformations act freely by orientation-preserving isometries, so every nonidentity one is a translation. The lifted polygons therefore tile periodically. No extra matching rules are required on the resulting polygons.

## Finite checks

Use the locked Python 3.12.16 and Z3 4.16.0 with no seed, explicit resource cap or timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan_wang.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan_vertex.py
```

The [first attempt](fan_wang.py) tests fixed coarse corner angles. In fact for squares and triangles all nonempty rotation-closed binary languages (63 and 15) and all nonempty symmetric relations (1023 including arbitrary loops) have either an open obstruction or a torus at size at most six. No geometric restriction on the words or mates enters this stronger abstract check. The first square pass additionally reports the 115 relations satisfying the involution consequence. The empty language or empty matching relation plainly admits no plane. This first check is independent of the second conclusion.

The [second attempt](fan_vertex.py) includes the vertex condition and allows movable corners. It tests all 115 relations and all square languages. For triangles and hexagons use every language defined by a subset of consecutive pairs and an optional fixed weight, omitting empty languages. Counts of distinct languages are respectively 8 and 14. Order necklaces by their least binary rotation in lexicographic order and token pairs by lexicographic order of their sorted endpoints. Masks use least significant bit first. A zero vertex parameter below means no count rule.

| n | vertex parameter | systems | density exclusions | undecided (language, relation) |
|---|---|---:|---:|---|
| 3 | 0 | 920 | 0 | none |
| 3 | 1 | 920 | 11 | none |
| 3 | 2 | 920 | 16 | (15,518) |
| 3 | 3 | 920 | 14 | none |
| 4 | 0,1,2 | 7245 each | 0 | none |
| 6 | 0 | 1610 | 26 | (3328,321), (44,518) |
| 6 | 1 | 1610 | 20 | none |

Each board has L by L lattice cells, for L from 2 through 6. The square offsets start east then north. Hexagon offsets in a 60-degree basis start (1,0),(0,1),(−1,1). Complete both lists by their negatives in order. A triangle lattice cell has two triangles U,D. U at x meets D at x, x+(1,0), x+(0,1) in cyclic order. D indexes the opposite sides by the same numbers. Side d starts at corner d in all cases. Vertex lists follow by crossing a side, going to the opposite side's other endpoint, and repeating around that vertex. Open boards omit outward requirements. Tori use both coordinates modulo L. Tests start with the domain of allowed words at every face, propagate edge support deletions and any forced counts, then branch exhaustively on the surviving words of a smallest nonsingleton domain. Singletons after propagation satisfy every constraint. A torus solution persists for larger languages. Failure to tile the open board persists for smaller languages. Only those implications are used for skipping other languages.

In the second script for triangles and hexagons still open after size 3, Z3 tests a necessary real linear system before size 4. Take frequencies x of necklaces per face summing to one and frequencies y of unoriented matched token pairs per face, all nonnegative. For each token, count its occurrences in the words weighted by x, equated to its multiplicity in matched pairs weighted by y (loops count twice). For degree q and active count k the weighted mean word weight times q must equal nk. These conditions follow by counting on growing lattice squares and passing to a common convergent subsequence, since boundary effects are linear in the side and volume quadratic. Only exact UNSAT prunes. No frequency theorem or assumptions of ergodicity are required.

The three undecided systems cannot occur geometrically. Relation 518 permits exactly the unordered matches 00–01, 00–10 and 11–11. The first two imply that the oriented profiles 01 and 10 coincide. Their first two lengths and their first turn depend only on the first letter, their last length only on the second. Thus these data are the same in profile 00 as well. Since 00 mates 01, their second turns must each be the negative of that common first turn. This makes the profiles identical and forces the missing 00–00 match. Relation 321 exchanges the letters and gives the same contradiction.

An earlier enumeration of unrestricted hexagonal languages was interrupted and is unnecessary here. Initial solver probes and smaller window trials were superseded. No conclusions rely on them. The finite computations are reproducible exhaustive checks and do not produce separate proof traces. A route beyond this result needs additional local choices, for instance multiple inequivalent hub and corner assignments within one pentagon. No shape-only mechanism forcing such a variable-role assembly is known here.
