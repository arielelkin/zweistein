# Independent hostile review of the 78-side bound

## Claim and assumptions

[Partner bound](../lemmas/partner-bound.md), with L = 39. In an unrestricted
tiling by a fixed convex pentagon P and convex n-gon Q, positive upper
area frequency of Q along growing squares implies n ≤ 78. In particular
this holds if P cannot tile alone. Corners are genuine. Reflections, ties
in angles, unrestricted partial contacts and arbitrary area ratios are
allowed. This review concerns the classification-free statement.

## Attempts to invalidate the local estimate

* I tested for a missing case when a flat sector belongs to P or Q.
  A geometric vertex has some native corner and hence at most one flat
  sector. The native P angle sum h and native Q angles b_j obey
  h + f + sum b_j = 2. Thus h + k + f − 2 is precisely the sum of
  1 − b_j, even if the sector supplying f belongs to Q. For k + f = 2
  we must have k ≥ 1 and h > 0. With r P corners, r + 2 ≤ 3r,
  so the weight floor absorbs every possible negative ray. For
  k + f ≥ 3 the only possibly negative rays touch P or the flat,
  at most 2r + 2 of them. The residual constant is at least
  39(k + f − 2) − 36 ≥ k. With zero ray scores the same arguments
  use M = 0.
* For smaller k + f the only cases are h = 2, h = 1 with a flat, or
  1 < h < 2 with one Q. All require nonempty P words. In the zero
  score proof the strict test on h > 1 can impose excess conditions
  even at h ≥ 2 without dropping any actual case.
* I tested reversal of just one tile, a contact with several subdivision
  points and a T-junction where the flat tile switches sides. Label each
  occurrence consistently by an arbitrary allowed isometry of its
  reference polygon. A ray continues along a segment with the same two
  adjacent tiles until the next geometric vertex. If both tiles end in
  native corners at both ends, both codes reverse even for reflected
  tiles, and symmetry removes ambiguity in their order. Otherwise at
  least one end is charged −M and the other at most M. This accounts
  for both rays of each flat. No minimum segment length is required.

## Exact independent computation

The original checker reproduced 14,894 cells with maximum first-visit
depth 11, eight exceptions and 96 tables. I checked the strict integer
budget against the ceiling of 40 times the trial denominator divided by
39. The second budget is exactly twice the denominator. The original
intersection routine uses all defining inequalities, with any equality
common to the whole region. A minimal face contains a third vertex
precisely when its dimension exceeds one for the two distinct endpoints
tested. Homogeneous intersection weights cancel the signed gaps and
keep the denominator positive.

I also wrote [a separate checker](partner-bound.py) using the locked
environment and PPL via pplpy 0.8.10. It reads only the
[ray certificate](../certificates/partner-bound-rays.jsonl) as data.
Replay both checks with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/partner-bound-check.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/partner-bound.py
```

The independent check builds the ordered angle domain directly from
constraints and keeps strict inequalities in a non-necessarily-closed
polyhedron. PPL tests feasibility and computes closure vertices. It
provides both section and trial computations without using the original
root list, clipping routine or strict-feasibility shortcut. The trial is
chosen among closure vertices after strict sum branches are strengthened
to at least 40/39, subject to minimum coordinate at least 2/39. If none
is available, the original feasible closure must be a singleton, checked
explicitly. The cache uses that closure and the strict sum rows. The
original strict coordinate bounds are fixed, so these data recover the
actual region, including lower-dimensional faces.

At each trial the checker grows sorted index words of total trial angle
below 2, hence length at most 38. Every potentially violated row occurs
because weights are positive. Closure maxima only discard impossible
violations. Every region where an inequality fails enters a recursive
call, allowing overlapping regions, including the case where the same
word needs both a strict and an equality branch. An equality cuts
dimension because it excludes the trial in the original closure. Strict
rows cannot repeat and there are finitely many. This handles arbitrarily
small positive actual angles and ties, without a lower bound on them.

For the resulting exceptions the checker starts with all 120 permutations
per point. Each table removes its ten rotations and reversals exactly
once. It checks all ordered code pairs including zeros, the weight and
cap bounds, and directly enumerates every handed word through angle 2
without merging states. The sum of internal ray scores is updated as
each corner is appended. At every applicable total it tests closing the
cycle, adding the flat or inserting Q. In particular it checks all mixed
prefixes and continuations. Exact exhaustive output, with no sampling,
seed, solver cutoff or time limit, was

```text
14894 cells, 8 exceptions
96 tables, 1251024 handed words at totals in [1,2]
```

## Attempts to invalidate the limiting step

Let D be the larger tile diameter. A segment with exactly one endpoint
counted in the square has that endpoint within D of its boundary.
Every such vertex is the corner of at least one tile contained in the
strip of width 2D on each side of the boundary. This strip has area
O(R), and disjoint interiors of fixed positive areas bound the number
of those tiles and hence their native corners by O(R). For this fixed
pair, positive minimum angle bounds ray valence, so even arbitrarily
short segments cost at most O(R) in aggregate. Segments with both ends
inside contribute a nonpositive total.

The same strip estimate bounds discrepancies between counts by corner
and by centroid, uniformly in the square center. Replacing P charges by
39 times the native angles costs O(R) because their total difference per
complete tile is zero. Each complete Q contributes 78 in scaled exterior
angles and n in corner count. Therefore (n − 78)q ≤ O(R), where q
counts Q centroids. Q area inside the square differs from q times its
tile area by O(R), giving q ≥ cR² on a subsequence under the upper
frequency assumption. For an unavoidable Q the
[uniform occurrence proof](../lemmas/two-type-uniform-density.md)
already gives this for all sufficiently large squares. Its compactness
argument uses separated interior anchors and a uniformly bounded prefix
of distance-ordered anchors covering any fixed point. Thus a sequence
of growing Q-free disks would yield a P-only plane tiling even with
continuous orientations and sliding contacts.

## Findings and scope

No defect found. No repairs made. The independent computation supplements
the evidence. There is no remaining objection to the stated implication.
Sharpness, existence at exceptional angles, the imported monohedral
classification and priority were outside the review. The bound leaves
the smaller partner cases open.

**Verdict: valid.**
