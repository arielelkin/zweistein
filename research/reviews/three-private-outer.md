# Independent review of three prescribed sides and the outer reflections

19 December 2026. **Verdict — valid.** This review is analytic.

## Claim and assumptions

I checked [the outer sides lemma](../lemmas/three-private-outer.md) on
its own, without using the later wedge argument. It assumes a whole-edge
plane tiling by finitely many convex polygon types, with a genuine
pentagon ABCDE uniformly present, one placement isometry per occurrence
in either hand, and each of AB, BC, CD meeting the same indexed side.
It gives an unmarked alternative with a nonzero translation if either
both outer matches always reflect, at most one of the first three
adjacent sums is below π, or, up to reversal, C+D exceeds π and the
B fan size at every marked AB is the same. In the last condition
A+2B above π suffices for the fan requirement. I use π as the angle
unit below.

## Checks and attempted counterexamples

* A symmetric shape could have multiple intrinsic indexings. Keeping
  one per occurrence is essential. Across a prescribed side the
  endpoint bijection and opposite half-plane give exactly the line
  reflection or the half-turn in the chosen coordinates. I separated
  EA and DE into two distinct stops on a path of five side labels.
  A passage from one stop to the other costs A+B+C+D > 2. A passage
  returning to the same stop, or a full cycle with neither stop,
  uses each path edge evenly. Three distinct letters would therefore
  cost more than 2. This also handles vertices at which several
  unrelated passages meet. An adjacent supplement allows the
  [two-copy hexagon construction](../lemmas/pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape)
  independently of the side lengths.
* With outer reflections, B and C sectors are closed under crossing
  either incident side. In a square of side L their individual counts
  are each N+O(L), for N the pentagon centroid count. Packing bounds
  the boundary loss and uniform presence gives N of order L² by
  covering the square by fixed-radius disks about those centroids.
  If B > 1/2 each B star has exactly two B's and at least four C's,
  impossible on summing. The exchange of B and C works verbatim.
  With V the number of these stars the identities give
  V=(B+C)N/2+O(L) and the total pair count N+O(L). Thus when both
  angles are strictly below 1/2 the mean tends to 2/(B+C) and every
  summand is at least three. In the equality case there must be a
  three-pair star, even if some higher degrees survive at low density.
* With B+C < 1 the rays BA and CD bound a triangle on the pentagon
  side of BC. The line CD separates the continuation of BA beyond O
  from B, so A, strictly on B's side of CD by genuine convexity,
  is before O. The other ray works the same way. All three supporting
  half-planes contain the pentagon. If the rotation product had
  infinite order its indexed images would violate packing. For
  angle m/k at O in lowest terms, composing a mirror with powers of
  the rotation gives axes at multiples of 1/k modulo 1. When m > 1
  an intermediate axis crosses the open base BC and meets the tile
  interior just inside it. Reflection then overlaps the tile there.
  Even exact coincidence cannot realize two different indexed images.
* For m=1 the successive reflected triangles have disjoint open
  angular sectors and identical shared radii on each common ray.
  The bases form a simple boundary with interior angles 2B and 2C,
  including the flat case. No tile interior can cross this boundary,
  and packing makes the enclosed filling finite. For both angles
  below 1/2 the mean bound gives k ≤ 3. At k=3 the three-pair star
  forces B=C because its integer counts differ and B+C=2/3.
  This yields the regular hexagon, while k=2 gives the rhombus.
  If B=1/2, a C star has i=0 or 1 and j=(2−i)k/(k−2), so k>2
  and k−2 divides 4. Joining each pair at a flat vertex doubles
  the common side and gives the regular triangle, square or hexagon.
  Each periodic repetition permits the actual finite filling,
  including any other types present inside it.
* For C+D > 1 the mark-free limit cannot introduce a new half-turn.
  Center arbitrarily large clean disks, translate a nearby tile
  centroid to the origin and normalize its frame. For any bounded
  window, a generic path from the anchor to a meeting tile crosses
  only whole sides in a bounded enlargement. Erasing tile loops
  bounds the step count by packing. Finite side and frame choices
  per step give finitely many indexed windows. Nested extraction
  retains coverage, whole sides, absence of marks and the common
  covering radius for pentagons. Otherwise the marks themselves
  have a bounded covering radius.
* In the marked case, the first B sector can be taken between rays
  0 and B about its vertex. The next 2m−1 crossings are line
  reflections in the rays B,2B,...,(2m−1)B, in that physical order.
  Their composite acts on directions by x ↦ 2mB−x and fixes the
  vertex. Thus the last B is the exact marked placement asserted,
  with the same conclusion after reversing the angular coordinate.
  The line at mB misses the midpoint of AB since 0 < mB ≤ 1−A < 1.
  The two half-turn centers of H and RHR are distinct. Their product
  is a translation. Each step on marked placements is an involution
  so repetitions of its word extend in both directions. The full
  contact path also repeats, since each intermediate reflection is
  prescribed by the fixed m. No intermediate mark is required.
* I checked the application of the [periodic cut](../lemmas/three-forced-neighbors.md#from-one-way-products-to-periodic-cuts)
  when paths self-intersect, share intermediate tiles or intersect
  only at a seam. The repeated model path already exists here.
  On its translation cylinder a generic closed walk of winding one
  in open tile passages has an essential simple cycle by splitting
  at crossings and adding winding numbers. Its lift avoids vertices
  and carries a finite list of indexed placements modulo translation.
  Every nonparallel lift crosses a chosen lift, sharing a listed tile
  even at a seam, hence allowing only finitely many orthogonal parts.
  The parallel case also has finitely many. Bounded distance to marks
  forces unbounded transverse offsets for one part. Two separated
  lifts for that part have translated tile lists, so repeating the
  region between them reassembles every cut tile. This argument uses
  only finite types and the fixed path through the marks.
* If only the outer sum A+B is low, the two reflections incident
  with C make a pure C star of even degree at least four. Thus
  C ≤ 1/2, B > 1/2 and A+mB ≤ 1 forces m=1. The other outer case
  follows by reversal. The remaining cases have both outer mirrors
  or a supplement.

## Defects, repairs and limits

No defects found or repairs required. I found no remaining uncertainty
in these implications, including use of the [one-to-two-period theorem](../lemmas/unrestricted-one-to-two-periods.md)
for the pair. They do not give freedom to reindex at each contact,
or guarantee a period of the given witness. The extra case of varying
fan sizes is addressed in the [separate review](private-wedges.md).
