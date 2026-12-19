# Finite local complexity at a straight boundary

18 December 2026. **Item 2 revised after [independent review](../reviews/straight-run-purification.md), awaiting fresh review.** Analytic, no computation or priority claim.

Let F be a finite family of genuine positive-area compact convex polygons under the problem conventions. Let H be y ≥ 0. A tiling of H uses whole tiles contained in H. A periodic band of depth h is a horizontally periodic interior-disjoint packing by whole tiles in H covering 0 ≤ y ≤ h, all tiles meeting that band. Its upper edge may be irregular.

**Theorem.** A tiled half-plane exists iff periodic bands exist to arbitrarily large depth. In the absence of a periodic plane alternative, the following also hold.

1. For each fixed h, normalize a half-plane tiling at the left endpoint of any native side along y=0 by horizontal translation. Across all such tilings there are only finitely many exact windows of tiles meeting [−h,h] × [0,h].
2. If a tiled half-plane exists, there is a half-plane tiling in which every finite patch recurs by horizontal translation with bounded gaps along x and every interior straight run is finite. Here a run is a maximal connected segment on a line in the boundary union, with simultaneous endpoints allowed internally. Exclude the line y=0 itself.
3. The least possible horizontal period of periodic bands tends to infinity with depth, in the sense that all periods exceed any fixed bound eventually.

## Proof

Use the constants D (maximum diameter), r (minimum positive inradius), s (minimum side length), and the compactness and contact arguments of [the strip theorem](unrestricted-one-to-two-periods.md). Tiled half-planes have the same placement compactness using bounded disks intersected with H, by packing and coverage. If some half-plane tiling contains a full interior horizontal boundary line, between that line and y=0 there is a tiled strip. The minimum-width strip proof in the cited theorem supplies a horizontally periodic tiled strip, which stacks to arbitrary depth. If F admits a tiled strip independently of this particular half-plane, the same construction applies. For the remaining forward implication assume no tiled strip exists.

For fixed h there is B(h) such that at every interior boundary contact at height ≤ h at least one endpoint of its run is within arclength B(h). Otherwise take contact points with both run extents tending to infinity. Shift horizontally to x=0 and take limits of heights, headings and half-plane tilings. The limiting complete line in H is horizontal by containment. Positive height gives a tiled strip. Height zero is impossible because the segments over |x| ≤ 2D then lie strictly above zero and below r for large indices. A tile with an interior point below the segment and |x| < D/2 lies wholly below the segment by diameter and convexity, contradicting inradius. Such points exist by local finiteness. This argument allows the distant end to be at infinity.

Each run has two whole-side subdivisions up to a finite endpoint, including when that endpoint lies on y=0. Thus a relative displacement at the contact is a difference of two sums of at most 2+B(h)/s lengths measured from the **same near end**. There are finitely many relative isometries including hands, with no bound needed on the rest of the run. Join the normalized anchor tile by positive-contact walks to each tile in the window, at heights at most h+3D. A slightly perturbed interior path near a straight segment and local packing give a uniform bound on the number of steps. The anchor has finitely many absolute frames and positions. This proves assertion 1. In particular every tile at bounded height has one of finitely many headings, by using a boundary anchor within D horizontally below it and enlarging the window.

Choose h>0 and retain all whole tiles meeting the closed band of height h. At two anchors with horizontal positions a,b more than 10D apart the windows of radius h+5D agree exactly in some half-plane tiling, by finiteness and infinitely many boundary sides. Repeat the retained tiles with centroid abscissae in [a,b) by the shift b−a, taking b>a. All tiles affecting the D-neighborhood of a vertical cut have centroids within 2D horizontally and lie below h+D, so at each cut the two selections fit into a single original packing. Equality at the cuts includes centroid ties by the half-open convention. This gives a periodic band. Conversely take bands with depths tending to infinity. On each bounded window eventual coverage and the same packing compactness give a limiting half-plane tiling. Bounded horizontal periods along a subsequence would limit to a period (length at least 2r by the inscribed disks). Reflect across y=0 to give a periodic plane tiling. This proves the equivalence and assertion 3.

For assertion 2 assume F tiles H and admits no periodic plane tiling. Choose a minimal nonempty closed horizontally invariant subset of the orbit closure of such a half-plane tiling and take a horizontally stationary probability law on it as in [straight run purification](straight-run-purification.md), averaging over horizontal intervals. There are no interior complete lines. For each fixed integer height bound only finitely many ray directions occur at starts below it by assertion 1. Two rays in the same oriented direction on distinct lines give a strip by translating far ahead along them and taking a limit. For this step first reflect the half-plane tiling to cover the plane. On a common line two co-directed rays already belong to a single run. Thus the number of ray starts in each bounded-height region is bounded independently of horizontal extent. Horizontal stationarity gives almost surely none by the same averaging and countability argument as for plane ray ends.

Finally a normalized finite patch in a half-plane tiling including a boundary anchor persists exactly up to horizontal translation in nearby half-plane tilings. The anchor still has a side on y=0. Indeed around an interior point of that side away from other tiles only the anchor can cover a small boundary interval under convergence. Its left endpoint therefore varies continuously. After normalization the larger finite window has finitely many possibilities by assertion 1, forcing all specified tiles strictly inside its horizontal and upper limits to persist. Include an anchor for each patch and use compactness of the minimal set as in the plane argument to get bounded horizontal gaps.

## A sufficient bound to force periods

A useful narrower test uses just the vertical windows of retained tiles meeting
the depth-h band with centroid abscissa in [−2D,2D] after anchor
normalization. A horizontally periodic half-plane exists iff for unbounded
depths h one can find a half-plane tiling (allowed to vary) with a uniformly
bounded number C of distinct such windows along its boundary. Necessity follows
from the finitely many anchors per period. For sufficiency, start at an anchor
and repeatedly select the next one strictly more than 10D to the right,
skipping at most 11D of horizontal distance each step. Among C+1 selected
anchors two windows coincide, yielding a band period at most 11DC by the
cut construction. Compactness gives the result. Even a single repeated pair
at bounded separation exceeding 10D for each of unboundedly many depths
would suffice. Thus a possible further attack is to bound the number of
vertical completions from a fixed-width boundary word, uniformly over depth,
in one chosen half-plane. Horizontal recurrence gives no such control.

## Scope

Unbounded run lengths over plane tilings imply a tiled half-plane by centering long segments. Consequently an aperiodic family with unbounded runs must have these finite exact collars at every height. Repetition only supplies packings whose exposed upper boundaries need not match anything. The period growth in assertion 3 is precisely an obstruction to taking a periodic limit. No upper bound on the required depth for a finite obstruction, or uniform bank bound in the plane, follows.
