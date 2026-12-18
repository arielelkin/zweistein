# From one translation to two with partial side contacts

18 December 2026. **[Reviewed by an independent project agent](../reviews/unrestricted-one-to-two-periods-review.md).**
This is a structural reduction for the unrestricted problem. It does
not prove that every tileable pair has a periodic tiling.

## Theorem

Let F be a finite family of compact convex polygons of positive area.
Allow arbitrary isometries, partial side contacts, and omission of
prototiles. Suppose some F-tiling of the Euclidean plane is invariant
under translation by a nonzero vector T. Then F admits a plane tiling
invariant under two independent translations.

We also prove that tiling even one complete strip between two distinct
parallel lines implies existence of a doubly periodic plane tiling.
The entire strip must be tiled by whole tiles contained in it.
A strip with jagged outer boundaries is outside this hypothesis.

The conclusion concerns the family. For instance, rows of unit squares
may be shifted by arbitrary horizontal offsets. Shifting only row zero
by half a unit gives just one independent translation in that tiling.
The unshifted grid has two. Our construction need not preserve T or
all the original tiles.

## 1. Straight runs convert sliding offsets into finite choices

Write D for an upper bound on the diameters, r > 0 for a common lower
bound on inradii and s > 0 for a common lower bound on side lengths.
Use genuine polygon sides, suppressing extra collinear vertices.
Disjoint interior disks of radius r give a uniform bound on the number
of tiles meeting a ball of any fixed radius R. Their centers lie in the
concentric ball of radius R+D. This applies both on the plane and in a
strip.

Write E for the union of tile boundaries. It is closed by local
finiteness, and no point of E is interior to a tile. A **run** on a
line is a nontrivial connected component of the intersection of that
line with E. Runs may be segments, rays or complete lines. In a strip
we count only runs containing points interior to the strip.

Consider any positive-length contact between two tiles on a run of
length at most B. The two sides of the run each give a subdivision of
the entire run by **whole** native tile sides. Indeed, except at
finitely many vertices, every interior point of the run is on a side
in its supporting line from each side of the line, by local coverage
and disjoint interiors. The full native side lies in E and hence in
the same component. Overlapping interiors of side intervals on the
same side would imply overlapping tile interiors. Closure covers the
remaining points, including the two ends of the run. This also applies
if a run ends at the boundary of the strip. Each subdivision contains
at most B/s sides.

Consequently, in coordinates fixed to one tile, the other has only
finitely many possible placements. Each endpoint coordinate along
the run is measured from the same end by a sum of at most B/s
native side lengths. The offset is a difference of two such sums.
Choose the two indexed sides, the directions along the run, the
offset and the hands. These determine the relative isometry.
No commensurability of lengths is required.

We will use two elementary consequences.

* Tiles with interior points at distance at most R can be joined
  by a bounded number of positive-length contacts in a bounded
  neighborhood of the segment joining the points. Perturb the path
  slightly inside the plane or open strip, avoiding vertices and
  crossing sides transversely. Erase loops in its tile walk and
  use the packing bound. If all the crossed runs have bounded
  lengths, the relative placements belong to a finite set of
  products of the preceding isometries.
* In a sequence of tilings of the plane or of a fixed strip,
  a subsequence converges on bounded regions to another tiling
  of the same domain. To see this, list tiles by increasing distance
  of their centroids to the origin, breaking ties arbitrarily. Each
  fixed index has bounded distance by coverage of sufficiently large
  bounded regions and bounded tile area. Extract diagonally by type,
  centroid and orthogonal frame. There is a uniform finite bound on
  the indices of all tiles meeting any fixed ball, by packing.
  Limits have disjoint interiors, since overlap would persist, and
  cover every point by the same uniform index bound. Membership of
  converging points in E passes to the limit, because one may extract
  a single incident tile index and polygon boundaries converge.
  A fixed translational symmetry persists, since the translate of
  each tile also has bounded index on bounded regions. Apply this
  to both signs of the translation.

## 2. A complete strip forces a periodic alternative

Among widths of strips tileable by F take the infimum W. Widths are
at least 2r. Align the strips to have lower boundary y=0 and widths
decreasing to W. The compactness argument above applies unchanged.
All limit tiles lie in the closed strip 0 ≤ y ≤ W, each point of
which was covered throughout. For the index bounds use a common
positive-width substrip. Thus this minimum width is attained.

Fix a tiling of the minimum-width strip. Its internal straight runs
have uniformly bounded length. Otherwise take segments in them of
length tending to infinity. Their directions approach horizontal
since the strip has fixed width. Translate horizontally so the
midpoints have x=0, pass to a subsequence of midpoint heights and
take a tiling limit. The limit has a complete horizontal line in E
at the limiting height.

This line cannot have collapsed against a strip boundary. For example,
if midpoint heights tend to zero, over the whole interval |x| ≤ 2D
the segments eventually have heights strictly between 0 and r.
Choose an interior point of some tile in the open region below the
segment with |x| < D/2, possible by local finiteness. The entire
tile lies in |x| < 2D by diameter. Its connected interior cannot cross
the segment, so the tile lies between the lower boundary and height r.
This contradicts the inscribed disk. The upper boundary is identical.
Thus the limit line splits the strip into two positive-width tiled
strips, either contradicting minimality. The splitting uses that
interiors cannot meet E and each tile is the closure of its interior.
Coverage of the new boundaries follows from local finiteness.

With internal runs bounded, fix an anchor tile having an entire side
on y=0. There are arbitrarily many such tiles tending to the right,
since the lower boundary is covered by sides and vertices. Normalize
each by placing the left endpoint of that side at the origin.
Its absolute placement is one of finitely many, including all hands.
Keep the complete tiles meeting |x| ≤ 2D in the normalized strip.
The bounded contact walks in §1 give only finitely many relative
positions for every one of them. Therefore only finitely many exact
collars occur.

Two anchors more than 10D apart have the same collar. Let their
horizontal coordinates be a < b. Keep precisely the tiles whose
centroid x-coordinate is in [a,b) and repeat by integer multiples of
(b−a,0). At a seam, tiles affecting the D-neighborhood of the cut
have centroids at distance at most 2D horizontally from the cut.
The equality of complete collars makes the two selections on the
opposite sides complementary in one original collar, including
centroid ties by the half-open convention. Away from the seams the
tiling agrees locally with the old one up to translation. This tiles
the strip periodically in its long direction. Translating the strip
tiling by all integer multiples of (0,W) tiles the plane. No matching
of the two outer boundary words is necessary because both are
straight lines and arbitrary partial contacts are allowed.

## 3. Long runs in a singly periodic tiling

Now take a plane tiling with period T. Suppose first that nonparallel
runs, meaning those whose supporting lines are not parallel to T,
contain segments of arbitrarily large length. No such sequence can
approach the direction of T modulo π. Otherwise a segment and its
T-translate lie on distinct parallel lines at distance tending to
zero. Their projections on the segment direction overlap in length
at least the segment length minus |T|. Once the overlap exceeds 4D,
a tile with an interior point between the segments near its center
cannot pass around either end, by diameter, or cross either segment.
It fits between the two lines, impossible when their separation
is less than 2r.

Translate the midpoints to the origin and extract a limiting direction
and a limiting tiling. The resulting line in E is transverse to T.
Its translate by T is another parallel line in E. The whole tiles
between them tile a complete positive-width strip. Section 2 applies.

Otherwise all runs transverse to T have bounded length. Any run
parallel to T of length at least |T| lies on a complete boundary
line, by translating its segment along itself. Two distinct such
lines again give a tiled strip. In the case left to consider there is
at most one complete boundary line, parallel to T, and every other
run has a common finite length bound.

## 4. Repetition on the cylinder

Rotate coordinates so T=(t,0), t>0. Choose tile centroids with heights
going to positive infinity, successive heights separated by more than
10D. Use translations by T to place their x-coordinates in [0,t).
We can choose all anchors high enough that the bounded walks below
avoid the possible exceptional horizontal line.

The orientation of an anchor tile is one of finitely many. In fact,
join it to its T-translate by a bounded walk as in §1. In coordinates
of the first tile the displacement w between the two centroids is
therefore in a finite set. For the anchor's orthogonal frame g,
gw=T. A fixed nonzero w allows at most two such frames.
This argument includes reference tile symmetries.

At each anchor height y take the complete tiles meeting the horizontal
collar |height−y| ≤ 2D, modulo translation by T. Normalize relative
to the anchor. Every retained tile has a lift within bounded distance
of the anchor, for example choose its centroid within t horizontally
and 3D vertically. Bounded contact walks and the finite anchor
orientations give only finitely many exact normalized collars.
Consequently translation by some vector U between two anchors
identifies their entire collars, including every T-translate.
Its vertical component exceeds 10D.

Keep the tiles with centroid heights in the half-open interval between
these two levels, taking all T-translates. Repeat by integer multiples
of U. The same complementary collar argument as in §2 proves coverage
and disjoint interiors at every seam, including a possible horizontal
shift. T and U are independent periods. This completes the proof.

## Scope and literature

For finite convex F with these rules, exclusion of every rank-two
periodic tiling suffices to exclude even a single translational period.
The theorem supplies no universal upper bound on that first period.
A bounded failure to find tori still does not establish aperiodicity.

The [earlier edge-to-edge proof](edge-to-edge-single-period-double-period-escape-2026-10-19.md)
contains the cylinder argument for whole-side matching. The present
argument bounds relative offsets along both sides of finite straight
runs and treats the possible unbounded runs separately. The
[repository source audit](../literature/2026-10-11-convex-aperiodic-boundary.md#4-the-one-translation-implies-periodic-statement-in-tilings-and-patterns)
records the edge-to-edge hypothesis of Grünbaum and Shephard,
*Tilings and Patterns*, Statement 3.7.1, and Exercise 2 in §3.7.
The [later literature audit](../literature/2026-12-18-one-period-priority.md)
distinguishes the exercise from Statement 3.7.2 and discusses Conjecture 5
in Brass, Moser & Pach. We address convex polygons only.

Web and arXiv searches on 18 December 2026 included “weakly periodic
strongly periodic tiling polygon non-edge-to-edge theorem Goodman-Strauss
3.7.1”, “singly periodic doubly periodic polygon tilings theorem single
period Euclidean tiling”, “tiling of a strip periodic polygons finite
prototiles strip theorem periodicity” and “Theorem 3.7.1 Tilings and
Patterns periodic tilings prototiles”. Smith, Myers, Kaplan and
Goodman-Strauss, [An aperiodic monotile](https://arxiv.org/pdf/2303.10798),
p. 9, explicitly treat the edge-to-edge result and aligned polyforms,
while p. 4 uses a broader informal statement. Their Appendix A uses
maximal straight boundary segments for the separate question of
alignment under special length and angle hypotheses.
Kaplan, [Periodic Strips from Aperiodic Tiles](https://archive.bridgesmathart.org/2024/bridges2024-131.pdf),
allows a strip of tiles to extend past the two sides of a slab. Such
strips need not satisfy the exact straight boundary hypothesis in §2.
No priority claim or external theorem is needed for this proof.
