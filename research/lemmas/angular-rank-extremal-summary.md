# Extremal angle rank across all side counts

18 December 2026. **Internal synthesis.** Let two genuine convex polygons
with m,n ≥ 5 sides tile under arbitrary isometries and unrestricted
contacts, neither tiling alone. Put N=m+n and let d be the rational
rank of all indexed interior angles together. Then

    d ≤ floor(N/2)+2.

Equality requires N in {10,11,12} and yields a doubly periodic
alternative with at most eight native tiles per translation cell.
Consequently any aperiodic pair under these hypotheses has
d ≤ floor(N/2)+1.

The [general bound](high-angular-rank-pairs.md) uses positive density
of [unequal mixed points](species-angle-intersection.md), limiting
corner incidences and minimum support. It rules out equality above
12 and gives the periodic alternative for 12, with
[ten slots](pentagon-angle-rank-seven.md) handled separately.
For 11 the [partition theorem](angular-rank-seven-eleven.md) gives
three occurring triples and a supplementary pair. Apply the
[pure triple argument](angular-rank-seven-eleven-pure-triple.md)
if applicable. Otherwise use the [mixed seam](angular-rank-seven-eleven-seam.md)
or [pure pair](angular-rank-seven-eleven-pure-pair.md) according
to the pair. See the [general review](../reviews/high-angular-rank-pairs.md)
and [seam reviews](../reviews/angular-rank-seven-eleven.md).
These implications establish no example attaining equality.

Triangles and quadrilaterals always give a periodic singleton by
half-turn pairing. Applying the rank restriction to all aperiodic
pairs additionally requires the external result that every convex
polygon tiling alone admits a periodic tiling, including the
pentagon classification. The eight-face bound is asserted only
under the displayed theorem's hypotheses. Cases below the extremal
rank remain open here.

A direct next test is [rank six with four mixed rows](pentagon-angle-rank-six-mixed.md).
When the two half-weight rows have disjoint support, there are two
supplementary pairs and exactly two unit triples. Compute all
mass-one and mass-two rows from their span with the P indicator,
then test whether seam endpoints can themselves be in the other
pair. If such chains are bounded, suppress both pairs and check
consistency of the resulting end matchings. The one-pair proof does
not supply that bound or ensure consistency.
