# Independent review of a common sharp gap

19 December 2026. **Verdict — valid** for the [common-corner implication](../lemmas/color-triangle-same.md).

## Claim and hypotheses

Each of two convex polygon species has three selected maximal sides,
with directed headings spaced by 120° in boundary order. Only 0 and
1 meet consecutively. If some plane tiling matches each selected side
whole to its own label, the unmarked pair admits a tiling with a
nonzero translation. I allowed reflections, omitted species, symmetric
models with specified placements and arbitrary partial contacts on the
other sides. The model cyclic orders can always be normalized to 012
by reflecting a model if needed and compensating in its placements.

## Testing the reduction to strips

I checked the [array and path argument](../lemmas/color-triangle.md#the-array-and-the-paths)
for loss of connectivity, excess winding and degeneracy of the gaps.
Unit increments on the selected sides and zero elsewhere integrate
on the subdivided plane, also if applied to just one component. A
finite component is impossible by cancellation of signed areas,
since every included boundary maps positively around an equilateral
triangle and a sufficiently distant boundary maps to a point.

In the clipped graph each component therefore meets a missing neighbor.
For a square of side R, packing bounds these losses by O(R). Euler
counting per component gives V/2 + O(R) full walks for V centroids,
since the walks touching reduced-degree vertices number O(R). Each
full walk advances around a developed corner in positive 60° steps.
Subtracting six per full walk from 3V thus bounds unused sectors and
excess lengths together by O(R). An excessive walk has length at
most twice its excess. Avoiding these exceptional centroids and
the boundary collar gives arbitrarily large clean disks. The six-step
returns persist in a placement limit by whole matches and positive
centroid separation. Gluing unit triangles now gives full links.
The integral is a local isometry and finite stars give completeness,
so each connected component develops onto the plane isometrically.

Even without invoking connectivity before this limit, the physical
six-cycles for one component are simple. Its other spokes leave each
cycle on the same side by cyclic order. This must be the unbounded
side by infinitude and local finiteness. No other infinite component
can enter the bounded disk either. These disks cover by the open and
closed union argument, using both sides of each edge and bounded disk
diameters. Thus there is just one component, and each disk has the
six indicated sectors.

The gap traversal is connected. A cycle in it would trap sector
interior points away from their spokes, impossible by connected
sector interiors. A leaf forces a constant gap, since reversal
within one positive arc violates simplicity and two successive
positive arcs cannot share a segment in addition to the selected
maximal side. A one-point tree costs six sharp gaps. Hence at least
two are required. The one sharp per triangle gives only O(N) excess
in an N by N array box, so a further clean array limit has exactly
two per vertex with all lists observed. They occupy distinct leaves
and cannot be consecutive. This uses no difference of sharp labels
between species.

Across either 0 or 1 the two sharps thus occupy opposite ends,
fixing equal hands and the half-turn indexing of the neighboring
triangle. Alternating these moves traverses an entire strip. Crossing
a base starts the adjacent strip with the same base direction even
if the hand changes. This proves the claimed strip hypothesis.

## Unequal lengths and possible loss of information at a seam

For unequal lengths at i, matching there preserves species. With
slot 2 directed and centered, let c,d be the first model midpoints
of i,j and u,v their changes. If u=v=0 then the two midpoint lines
with their fixed headings intersect in the same sharp corner, fixing
the length at i. Thus some change is nonzero.

I rederived the [fixed-slot test](../lemmas/heading-one-fixed-slot.md#midpoints).
Read successive upper bases with bits x,x′ across i then j.
The intervening bit is x. The physical displacement in the first
frame is 2(c−d)+(2u−v)x−vx′, by opposite consecutive frames.
For equal hands the lower bank reverses both the step order and
the frame, giving the same expression with y′,y. For opposite hands
it gives the reflection across slot 2 of the expression with y,y′.
Thus equal hands give a vector relation on x−y′,x′−y, and opposite
hands give a tangential relation on x−y,x′−y′. With one nonzero
coefficient this fixes a shifted copy. With both nonzero the two
differences vanish together, giving constant x+y modulo two along
the seam. If both tangential coefficients vanish for opposite hands,
the normal components give a nontrivial affine relation on x+y
and x′+y′. One coefficient fixes the sum directly. Otherwise a
real invertible affine map advances the sum on a finite orbit,
whose period divides two since its square is increasing.

Changing banks within a row only shifts the base sequence by the
fixed i rule. Shifts and masks of period dividing two compose, even
when a seam comparison reads both words backward. Up to horizontal
shift by whole bases there are finitely many rows including hands.
Two repeated rows can therefore be identified by a lattice
translation. Repeating the intervening stack retains each adjacent
pair of rows at the join and hence all oriented disks. This route
uses no extra formal heading hypothesis or straight physical seam.

## Equal lengths, finite cycles and physical transfer

I tested independent seam replacements that change both intervening
species at a vertex. The common corner and midpoints of 0,1 form a
nondegenerate triangle inside both aligned models. Its barycenter
has a neighborhood in both polygons by positive area and convexity.
Using it in place of each centroid preserves the spoke argument.
The full sharp sector, including the two spokes and both half-sides,
is then identical for both species in each fixed hand.

Each oriented vertex disk uses four base triangles from two consecutive
symbols and two intervening sharp sectors. The hands and slots repeat
under each unit horizontal shift. Thus each observed directed transition
supplies the entire disk even if the new intervening species differ.
Among five successive symbols two must agree, and the intervening
closed walk of length one through four includes its closing transition.
Repeating it uses only observed transitions on that seam. Doing this
on every seam assigns every triangle exactly once. The common multiple
12 preserves all oriented data.

I checked the geometry beyond equality of spoke lengths. At a 2
match both incident disks prescribe the same pair of species and
hands. At a 0 or 1 match the species read on the sharp side of
either tile may have changed, but the directed spoke relative to
the matched side and the complete half-side are unchanged. In
particular the two angles at a matched midpoint still total a full
turn. At each spoke center the two remaining sectors come from
the species assigned on its base seam, and its sharp sector is
exactly the missing piece of that model. Thus the
[disk gluing](../lemmas/heading-array-realization.md#gluing) applies
even if the six species together never occurred. Unselected contacts
stay internal to disks. The resulting flat surface is topologically
the dual plane and complete by the positive minimum exit distance
over finitely many closed disk stars. Development is globally
isometric. The oriented array period acts freely, so gives a nonzero
physical translation. The same transfer applies to the observed
lists used in the other branch and in the clean limit.

## Defects, repairs and limits

No mathematical repair required. The phrase “strict convexity of
the triangle” needs only nondegeneracy, since the barycenter is
strictly interior. No uncertainty remains for the stated implication.
Twelve is a combinatorial period in the equal-length branch. No
metric period bound, enforcement of the selected matches or general
two-polygon conclusion follows. The checks are analytic.
