# Fresh review of the revised zero-perimeter bound

18 December 2026. **Verdict — valid.** Analytic. Reviewed
[the revised perturbation proof](../lemmas/zero-perimeter-perturbation.md),
including its stronger sign lemma. Assume genuine convex polygons, plane
tilability with reflections and arbitrary contacts, and neither species
tiling alone. The target is dim S ≤ 2 under the two nonzero rank-at-most-two
four-change restrictions, hence dim U ≤ 2 and dim W ≤ 4 for the indicated
closed assignments. I found no defect requiring a repair.

## Can the chosen tiling escape the count?

I tried taking one tiling with no lines but a translate limit containing
a tiled strip. The revision splits on existence of a strip anywhere.
Placement compactness applies by area packing, with finitely many indices
relevant on each compact window after ordering by centroid distance.
Boundary membership survives since an incident index can be fixed on a
subsequence. Parallel complete lines in the limit would enclose a strip
of whole tiles by connected interiors and local finiteness. Thus this
escape falls into the second branch.

In the strip-free branch the geometric part of
[mixed walks](../lemmas/zero-perimeter-mixed.md) is independent of d.
A species absent in growing disks gives a singleton limit. Both species
therefore occur uniformly nearby, with a transverse path between them
through a uniformly enlarged disk forcing positive mixed contact.
Subquadratic block counts give empty disks for the endpoints of mixed
blocks by the union bound at each fixed radius before taking a diagonal
sequence. Interior crossings of distinct blocks would cross a native
side interior with a boundary passing into the tile. Thus the three lines
through the fixed test disks in the limit cannot cross transversely.
Nor can they all coincide by the two coordinate bounds on their unit
normal. This rules out subquadratic counts. Going from the inner to
outer square only costs O(R) blocks since sides in a fixed collar charge
to boundedly many slots per tile and each side belongs to just one block.
There is no bound assumed on the number of sides per block.

In the other branch I checked [the strip construction, §§1–2](../lemmas/unrestricted-one-to-two-periods.md).
Widths stay above twice the minimum inradius and compactness works
with the fixed common substrip. An unbounded sequence of internal
segments forces a horizontal limit line after recentering. Collapse
against a boundary would trap a whole tile within an inradius of it
by the diameter estimate at the midpoint. An interior line contradicts
minimality. Thus internal runs are uniformly bounded in any fixed tiling
of minimum width. Bounded runs determine finitely many offsets from
sums on the two banks. Bounded paths from bottom anchors then give
finitely many complete collars. Repeating between equal collars works
with the half-open centroid cut, since all seam-relevant tiles meet
the retained collar. The resulting tiling still has minimum width so
the run argument applies anew. Either species alone in this strip
would tile the plane by stacking. An internal transverse path supplies
mixed contact. A nonparallel supporting line can continue after stacking
but a side straddling a seam would belong to no one strip. Consequently
continuation there always splits the block. A parallel internal line
never reaches a seam. The chosen block is bounded, so its lattice
translates are distinct and the same fixed margin suffices to include
all incident centroids. There are quadratically many such translates.

## Can degeneracies evade the sign tests?

* For rank two, killing a line of evaluations leaves some slot alive.
  A negative proportional consecutive visible pair sits in one new
  gap. Between like endpoints either reinsertion forces extra changes.
  Between unlike endpoints one order of the opposite pair forces three
  changes instead of one. No other gap loses changes. This argument
  survives additional coincident zeros and cyclic wraparound.
* Small physical perturbations of either sign preserve all visible
  signs, fill invisible slots uniformly, and balance complete blocks.
  Positive lower quadratic counts of both species follow from the
  same singleton exclusion. The [block inequality](../lemmas/block-sign-variation.md)
  precludes any gain over four since neither species can lose.
  Hence invisible runs force opposite endpoints on every generic
  test, or negative proportionality, impossible on rank two. For rank
  one the single shared auxiliary coordinate is sufficient since the
  proof only tests signs. No block identity for the augmented vectors
  is used.
* On the common graph the walk parity uses outward normals and fixed
  bank factors even with reflections and repeated incidences. With t
  tiles, m blocks, e edges, h components and b exceptional blocks the
  baseline is 2(e−t−m+2h)−2t. Subtracting from 2e−4t−2(m−b) gives
  2b−4h as an upper bound on total nonnegative walk excess. Collar
  packing gives b = O(R). Finitely many patterns suffice and the sum
  of turns on their union of bad walks is O(R) by the excess estimate
  on any single test plus twice the bad walk count in units of π.
  Positive minimum turn and alternation bound all bad incidences.
* Three independent evaluations allow arbitrary signs at their ordered
  occurrences. The all-changing prescription along each consecutive
  arc fixes the next sign. Violating both prescriptions forces two
  agreements regardless of intermediate repetitions. A permanent
  agreement forces collinearity along the complementary path since
  every independent pair could agree even with the bank factors.
  A mixed block gives a change of species in the full cyclic order.
  Distinct blocks give distinct gaps, too many to lose to bad walks.
  On a surviving mixed walk a rank-two A gap spans E or always agrees
  by positive proportionality. Thus all B evaluations there belong to
  E, excluding the auxiliary coordinate. Nonzero intersection and joint
  dimension at least three force two planes intersecting in a line.
  A B gap then always agrees, forcing collinearity and hence a second
  agreement at A. This also accounts for the possibility of a rank-one
  B, excluded already by the intersection dimension.

For U the [four-change proof](../lemmas/zero-perimeter.md) needs no
dimension assumption for its first step. Closure and zero perimeter
exclude ≤2 changes by trigonometric separation, and active restrictions
cannot exceed four by the block inequality. Rank three would permit
also killing the two second harmonics, excluding four changes by the
same separation. Joint injectivity then ensures both restrictions are
nonzero if dim U ≥ 3. The later d ≥ 5 hypothesis in that source is
unneeded for the counting identity above. Two scalar perimeter
constraints cost at most two dimensions. No unresolved qualification
within this scope, and no implication of periodicity for d ≤ 4.
