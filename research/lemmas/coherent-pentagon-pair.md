# A private side count for coherently oriented pentagons

18 December 2026. **Proved internally, awaiting hostile review.** Analytic.
Suppose A,B are convex genuine pentagons, each with five distinct
native lengths. Suppose neither tiles alone. Any plane tiling using
one fixed hand per indexed species with all full stars triples and all
T's having two native corners, and with uniformly bounded block diameter,
requires at least two shared lengths. If no native length is a sum of
two native lengths (repetitions allowed) it requires at least three.

In particular **two rank-five pentagons of joint rational length rank
eight cannot tile together unless one tiles alone**. Indeed the
[winding theorem](winding-and-blocks.md) supplies just such a tiling.
The intersection of the rational length spans has dimension two, so
at most two independent lengths are shared. If two are shared, the
eight distinct lengths form a basis, excluding every such sum.

## Proof

Use large squares of side R, allowing O(R) error throughout by bounded
tile and block diameter and positive tile area. Let N be the total
number of tiles by centroid, F the number of full stars and H the
number of T's. Native corner counts and angles in units of π give

    3F + 2H = 5N,       2F + H = 3N,

hence F = H = N. Compare the lengths across each ray between native
corners (one at a T and three at a full star). There are 4N comparisons.
Each unequal comparison is an end of a block with at least one internal
T. Every T lies inside only one block. Thus at most 2N comparisons
are unequal. When no length is the sum of two, at least two internal
T's are needed per such block and at most N comparisons are unequal.

Equal comparisons match entire sides, since the two equal lengths
begin at the same vertex. With s shared lengths, at most sN comparisons
match across species, by counting both endpoints of shared sides and
dividing by two incidences per comparison.

Now mark every side matched to its own species. Distinct lengths
and fixed hands force a half-turn mate on that very index. Thus the
two native corners on either end ray are consecutive prototype corners.
A T is impossible there, since consecutive supplementary corners give
a singleton tiling by the [half-turn construction](pentagrid-pentagon-angular-reduction.md).
At a full star two such comparisons would give three consecutive
corners of one prototype. Indeed the middle tile sees its two adjacent
indexed sides matched to the same indices with endpoints swapped.
Three consecutive corners summing to 2π again leave consecutive
supplementary corners. Therefore there is at most one such comparison
at each full star. Also no tile has adjacent marked sides.

If a tile has j marked sides, exactly 2j distinct native corners of it
must lie on full stars. Summing yields at most 3F/2 marked sides in
total. Their number equals the number of same-species equal comparisons,
by counting two endpoints per side and two sides per comparison.
Consequently

    4N ≤ 2N + sN + 3N/2 + O(R),

with 2N replaced by N under the no-sum hypothesis. Since N grows
quadratically these give the asserted integer thresholds.

This does not treat arbitrary hands outside the winding hypotheses,
pentagons with internal repeats, or other side counts. No computation
or priority claim.
