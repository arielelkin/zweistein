# Inflating a joint across an erased seam

18 December 2026. **Computational evidence. [Independent project review](../reviews/dimer-inflation-hostile-2026-12-18.md) passed.**
[Producer](dimer_inflation.py), [certificate](../certificates/dimer-inflation.json),
[independent check of the saved geometry](check_dimer_geometry.py).

## Target and result

A local reason to group two bare tiles would be a corner arm with only one allowed
partner in either direction. A hierarchy might then scale the *union*, with no
requirement that the seam persist in the next dissection. The experiment also
tests ambiguous pairings, since a larger neighborhood could settle the choices.
Both hands, native vertices on open sides and folded or straight continuations at
seam endpoints enter the test.

The target here is a hierarchy in a plane tiling using both atoms. At least one
nonconvex dimer type must occur at unit scale as a union of one A and one B
sharing a side segment from a common endpoint. Its outline must also occur as
a union of whole tiles at arbitrarily large scales and at one of the tested
scales √3, 2 or 3. Congruent copies suffice. The occurrences can use different
frames and tilings. These conditions hold for a recurrent polygonal inflation
of such dimers at one of the three scales. No conditions are placed on
the child counts, seam location or regrouping inside the enlarged polygon.

* Of 67,110 shape pairs, 28,567 fail the local star test and 33,405 more
  lack an infinite boundary walk. In the 5,138 remaining, no elementary
  mutually unique A–B pairing appears in the relaxed test.
* The remaining pairs supply 306,353 directed nonconvex joints, including
  60,502 whole-side contacts. Half-plane growth removes 3,511 pairs.
  Wedge failures finish another 197 at 60°, 1,261 at 90°, 36 at 120°
  and three at 150°. Some other wedges eliminated individual joints.
* This leaves 130 pairs and 3,122 directed joints, 572 whole-side.
  None of these joints balances opposite parallel lengths as required
  for a pure translation tiling by that dimer. This is only a cheap
  period screen, with mixed cells, other orientations and other assemblies
  untested.
* Every one of the 9,366 enlarged-parent tests fails. At scale 3 there
  were 418 first-pass caps. All were settled by the second pass.

The negative conclusion only concerns the joint hierarchy above and the
specified catalogue. Neither general nontileability nor absence of other
hierarchies follows. No periodicity or aperiodicity claim is made for a
candidate. No new plane example is asserted.

## Catalogue and local support

Coordinates (u,v) mean u+v exp(iπ/3). Use directions dπ/6 with primitive
vectors D[d] in the script and take 1 through 4 steps per edge. Even directions
have step length 1 and odd directions √3. Enumerate cyclic interior angle
words of pentagons and hexagons in units of π/6 from 1 through 5, summing
to 6(n−2). Omit pentagons with supplementary neighbors. Start in direction
0 or 1, choose all but the first two step counts, and solve those two by
the determinant. The positive closed directed cycles are strictly convex
since the edge directions turn positively once. Deduplicate by angle and
*actual* outgoing-length words up to rotation or reversal, shifting lengths
on reversal. Different common scales remain separate. From 1,850 classes,
deprioritize 701 matching the literal singleton routines of
[the existing shape search](convex-substitution-shapes.py), including its
conservative extra hexagon convention. No completeness or exclusion
claim depends on those routines. Take all unordered pairs from 60 retained
pentagons and all their pairings with 1,089 retained hexagons.

Here is the relaxation in `prune`. A slot is a vertex plus a designated
edge from it. Its other edge has index i XOR 1, denoted i*. Reversing along
the edge gives slot f(i). Read corner i counterclockwise from arm i* to
arm i. This allows either hand. A directed arc i→j says arm i meets arm
j* at their common origin. A star is a cyclic walk of weight 12 or an
open chain of weight 6, weighted by interior angles. The latter accounts
for one flat sector, including at a T. An unfillable angle remainder at
a shared endpoint rules out the arc. If it is a half-star then 6 is a sum
of native angles, so testing a weight-12 remainder allowing repetition
still admits it.

Iteratively require each arc to participate in a star and require all
corner slots to occur. At equal arm lengths require the reversed arc
f(j*)→f(i)*. If unequal, the shorter arm s ends on the open longer one.
Require a chain of weight 6 starting at f(s)* after reflecting if needed.
All requirements hold in any plane tiling containing both species, since
a reflected local configuration is also allowed. Weighted walk reachability
uses bitsets. For example paths[i][k] records reachable final slots for
weight k *after* i. For a half-chain with final slot j the next chain along
the straight boundary starts at f(j)*. Remove states without infinite
successors. The diagnostic of mutual uniqueness asks whether the outgoing
arc of i and the reversed reading of j are each forced, with no possible
flat across their common ray.

## Dimer geometry and scale tests

For each retained A→B arc glue the two convex pieces in opposite
half-planes along their common ray. At the near end add the two angles.
If lengths tie, also add the two far angles. Otherwise the shorter far end
is reflex and the longer far end keeps its own angle. Keep nonconvex
unions. Two directed descriptions of one union may be counted separately.

Arbitrarily large copies of a fixed polygon in plane tilings imply a
limiting plane tiling containing a half-plane of whole tiles along any
edge, and a wedge of whole tiles at each convex corner. Translate the
edge midpoint or corner to the origin and fix the frame. The copied
polygon agrees with the desired sector on every fixed ball eventually.
Extract a limit of the plane tilings, retaining membership in the copy
as a binary label. Uniform diameter and positive inradius bound local
tile counts, so the usual diagonal argument applies as in
[the strip lemma](../lemmas/unrestricted-one-to-two-periods.md).
Closed containment, disjoint interiors and coverage on bounded open
subsets pass to the limit. The limit need not contain both species. A shared ray arising by
coincidence in the limit could have had a small offset before taking
limits. For the finite tests avoid relying on persistence of indexed
contacts by embedding the finite search tree inside a sufficiently
large actual copy. Every chosen gap and every child examined lies in a
fixed ball when the tree is finite. For a half-plane start at a native
boundary joint with a surviving boundary state, which exists on arbitrarily
long straight portions since a finite graph without a cycle has bounded
walks and tile diameters are bounded. For a wedge start at the actual apex.

In `wedge`, a proper gap is an uncovered angular interval strictly below
180° at an existing vertex. Along its first ray the next covering piece
must have a genuine corner there. Try all oriented slots, including
reflections, rejecting impossible angular remainders, incompatible arcs,
overlaps and containment failures. The half-plane seed is one entire
side along the horizontal boundary with a surviving start slot.
Whenever a new vertex lies on an open side add its half-plane mask.
A finite packing in the unbounded sector has a proper gap at the end of a
covered boundary interval. In a bounded parent a positive area uncovered
polygonal region has a convex corner on its outer boundary, necessarily
a tracked vertex. The first wedge pass stops at 14 children or 150 visited
states. Both stops are inconclusive and keep the case.

For the bounded tests put the original seam on the horizontal axis
and erase it. A convex child in both half-planes is contained exactly
when its vertices lie in the appropriate enlarged halves and every chord
endpoint on the seam belongs to *both* halves. This follows by cutting
the child there. For transverse edge crossings test the projections of
the two seam ends against the edge line. A child in just one half uses
that convex half's inequalities. Overlaps are tested by six normal axes.
The first pass chooses a shortest angular gap and stops at 300 nodes or
64 pieces. The retry chooses a gap with fewest fitting placements and
stops at 3,000 nodes or 64 pieces. Neither bound remains active at a
final rejection. A deeper exploratory wedge run was interrupted and
discarded. It contributes no evidence.

For exact arithmetic project onto the left normals of directions 0 through
5, doubling lengths. A coordinate a+b√3 is stored as Pa+3Qb where
P+Q√3=(2+√3)^10. This integer equals half the sum of the coordinate
times P+Q√3 and its conjugate times P−Q√3. For nonzero integral a+b√3
the norm has absolute value at least one. Its sign is therefore preserved
whenever the absolute conjugate is less than P+Q√3. Each doubled edge
projection and its conjugate have magnitude below 14. Even comparing
two points reached by 64 placements of six sides and two parent offsets
at scale at most 4 costs below 2(64+8)·6·14, safely below P.
All operations used here are sums, signs, permutations and integer
scalings, with √3 multiplication given by adding rotations of ±30°.
The saved points decode by modular inversion.

## Replay and drawings

Use the repository's locked environment, Python with assertions on.
No random seed, solver or wall timeout is used.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/dimer_inflation.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/check_dimer_geometry.py
```

The first command recomputes and compares the entire file. The trace
digest also covers the intermediate arc masks and joint lists. Results
rows give shape indices, wedge history and remaining cases. Each case
lists the joint, whole-side flag and attempts at area factors 3,4,9 in
that order. Attempts give status, visited states and deepest prefix.

In `samples`, every [a,b,c,d] means ((a+b√3)/2,(c+d√3)/2).
The two `parent` polygons give the enlarged outline. Their internal
seam is free to cross. Each entry of `packed` is a zero-based species
and its vertices. The saved unsuccessful branches need not be maximal
or connected. Pairs 37/52 and 8/174 compare a whole seam and a partial
one, both reaching eight children at scale 3. Pair 21/60 exhibits the
tempting fan of narrow copies of the hexagon alone. The Sage checker
independently tests congruence by all squared distances, convexity and
exact containment and disjointness by polygon clipping. It does not
verify the negative search independently.

The positive control intentionally uses rectangles with obvious
single-species escapes. With cell dimensions 1 by √3, join a 2 by 1
cell block to one cell above its left end. At scale 2 place four copies
with origins (0,0), (4,0), (0,4), (1,1) and respective coordinate
signs (++), (−+), (+−), (++). They partition the enlarged chair by
cell inspection. Iterate three times for 2,8,32,128 rectangles.
`control.rectangles_in_grid_units` records each [width,vertices],
with coordinates (x,y) denoting (x,y√3). The producer also finds an
unconstrained filling of the doubled control. These are calibration
patches only.

A changed mechanism would replace straight parental outlines with
nonstationary stepped boundaries, or use seams whose two native
intervals have no common endpoint. The current enumeration does not
test these. Simply increasing the node cap on the completed cases
cannot change the conclusion.
