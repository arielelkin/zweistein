# Independent review of the mixed T-junction lemma

20 December 2026. **Verdict — valid.**

## Claim and hypotheses

I reviewed [the length and angle conclusions](../lemmas/mixed-half.md)
for two fixed genuine convex polygons with at least five sides each,
disjoint numerical length sets, no singleton tiling and an actual
whole-plane tiling in which **every** T has one native corner of each
species and no others. I checked the order-of-area lower bound on
complete matches with the specified end types, as well as the
supplement and at-most-three-angle conclusions under strict separation
of the length ranges. Reflections, arbitrarily small overlaps and
unrestricted full vertices are allowed.

## Attempts to find counterexamples

* **Sparse mixed contacts.** Apply [uniform occurrence](../lemmas/two-type-uniform-density.md)
  to both singleton omissions. Enlarge the resulting disk by one
  diameter to reach interior points of both species. Area packing
  bounds the number of segments there, so a generic path between
  those interiors crosses an open contact of different species.
  Even if one segment strictly contains the other, some overlap
  endpoint is interior to one side. Enlarging by another diameter
  captures that T. Disjoint translates of this fixed disk give a
  uniform quadratic lower bound. Counting vertices as native corners
  gives the corresponding upper bound and the linear boundary error.
* **Multiple arrivals or unbounded losses.** A straight sector cannot
  start an arrow at its interior. Of the two native corners at a T,
  just one differs from the straight tile in species. Only its
  straight-line segment can carry an incoming arrow, with start
  determined by its endpoint. If J counts T's, U those without an
  arrival and H full mixed vertices, at least J + 2H arrows start
  in the square, while J − U arrive there. Their difference in
  magnitude is O(R), since crossing arrows start within one diameter
  of the boundary. This gives U + 2H = O(R) without recurrence or
  any bound on full valence beyond local packing.
* **Staggered contacts.** For the right ends b and c−a, in either
  strict order the shorter overlap ends at a T where the two left
  sectors have the same species. If it receives, the arrow comes
  from the right. The continuing side is the straight side there,
  so this arrow starts exactly at the farther endpoint. That start
  is a mixed full vertex or a T. The same test applies to the long
  separating side by first following the outgoing arrow to its
  interior T. Equal endpoints instead give two native corners of the
  same species, excluding a T. Outside the exceptional set both
  required end types then follow. This accounts for both orders
  even if other sides on the same line have arbitrary offsets.
* **Propagation past the counting window.** On a tile with both a
  native T and a full corner, some consecutive pair goes from a T to
  a full corner in one traversal direction. The preceding local test
  must find an exception or an exact match within two more diameters.
  This directly bounds such tiles by O(R+E), including those near
  the square boundary. Each event charges only boundedly many tiles.
  With centroid counts the corner and angle identities thus hold
  up to O(R+E), since each T contributes one native corner of each
  type and their angles total π. Eliminating M and N gives
  (1−2/m−2/n) J = O(R+E) with coefficient at least 1/5. Hence E is
  of quadratic order even in the limiting case m = n = 5.
* **Strict separation and repeated angles.** A T exists by the first
  argument. Following its separating A side always reaches another
  T where this same A tile supplies the corner on the incoming ray.
  The other A side is now the separating one. This traverses the
  entire boundary of one A copy and proves supplementation in B.
  Each distinct angle of A consumes a distinct exterior turn of B.
  Four such angles would exceed 2π because the remaining m−4
  interior angles sum to strictly less than (m−4)π. Ties cause no
  issue. The illustrative angle criterion excludes three or more
  native corners at a T by strictness, and rules out a repeated
  right angle as well as distinct same-species supplements.

## Defects, repairs and limits

No proof defect found. No repairs needed. The observation about a
single T is read as a warning about the scope of this argument. It
provides no counterexample under weakened hypotheses. The proof
requires neither frequencies nor an assumption that offsets recur.
It proves a necessary condition, with no claimed converse or
classification of arbitrary T junctions. No computational or
literature novelty claim was assessed.
