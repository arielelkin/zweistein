# Hostile review of straight runs and collars

18 December 2026. Analytic review of [straight runs](../lemmas/straight-run-purification.md)
and [half-plane collars](../lemmas/half-plane-collars.md).

**Verdict on straight runs — valid.** Assume a finite fixed polygon family,
a plane tiling, and no plane tiling with a nonzero translation. I checked
the almost-sure claim for any stationary law and the existence of a
purified, connected, exactly recurrent realization up to isometry.

* At a crossing or simultaneous endpoint one must continue the maximal
  connected run. A transverse side touching the exit point alone would
  give no counting bound. Local finiteness supplies a collinear side
  containing that point by following the run up to it. Its direction and
  connected component determine the run uniquely, even if the exit is a
  vertex. Thus the packing bound on exit sides really bounds all ray
  ends. The forward rational-distance tests and the negation of the
  backward segment test pick out precisely such ends. For complete lines
  the triangle argument works even with boundary T contacts because
  tile interiors are connected and cannot cross a boundary. Two distinct
  lines fix the common point of every third line once parallels and
  triangles are excluded. This gives a uniform local incidence bound.
  Integer disk centers suffice for the countable null union.
* The port definition used here is that of [the graph proof](../lemmas/impossibility-semidecision.md).
  At a nonsimultaneous breakpoint consecutive sides on one bank connect
  through the chain of native sectors facing the flat host. At each end of
  a finite block the two bank sides pair. Thus any finite chain of
  positive contacts can be replaced by finite port paths. This argument
  needs neither a uniform block bound nor an edge-to-edge assumption.
* I tested persistence against tiny tangential slides, including new T
  contacts. A disk strictly inside a common side segment meets only the
  two tiles for all sufficiently close tilings after shrinking it.
  Otherwise a third incident tile survives a subsequence by packing and
  compact frames. The common line persists and the two interior
  obstructions bound its new run. Finite offsets from a run end now
  force the original relative isometry. The spanning graph may include
  auxiliary tiles outside the patch. Compactness of a minimal hull gives
  a finite subcover by translates of this open occurrence condition.
  This proves exact recurrence in the chosen realization even though a
  limit realization could acquire an infinite run. The purification
  assumption survives the hull by addition of zero scores as in the
  cited angular-signature lemma.

**Verdict on the original collar draft — invalid in item 2 as worded.**
The equivalence of tiled half-planes and unbounded band depths, items 1
and 3, and the bounded-window criterion are valid. Item 2 must begin
“If a tiled half-plane exists”. A family consisting of one regular
heptagon has no periodic plane alternative. At a native vertex the
native angles would have to sum to π or 2π, impossible with angle 5π/7.
A half-plane tiling would reflect to a plane tiling. This also gives a
two-class counterexample by allowing two sizes. The required correction
is to add existence to item 2 alone, keeping the equivalence unconditional.
Have a separate reviewer check that revision.

* Under existence the proof of item 2 uses only horizontal stationarity.
  The bounded-height heading sets are finite because every boundary
  point is covered by a boundary side, possibly at its endpoint. Two
  co-directed rays on distinct lines give parallel complete lines in
  the translated reflected limit. On the same line they overlap. Thus
  the bound on starts in a horizontal slab is uniform in its length.
  A boundary anchor persists by covering a shorter open interval and
  the larger finite window prevents small relative slides. A horizontal
  minimal hull then suffices for bounded gaps.
* The near-end argument does not require the *far* extent to be
  bounded. If both extents diverge, containment forces a horizontal
  limit. For a limiting boundary line at height zero, over the fixed
  interval of width 4D the approximating segments lie strictly inside H
  since the selected contacts are interior and the segments extend past
  both ends. An interior point below the middle of the segment belongs
  to a tile entirely within that horizontal span. Convexity forbids
  crossing, contradicting inradius. A positive limiting height gives
  a strip. Both banks extend in whole sides to the same near end even
  at y=0. Their finite partial sums bound the relative displacement.
* Repetition across cuts requires agreement only on retained tiles whose
  centroids are within 2D of a cut. Every potential crossing overlap or
  coverage failure is detected there by diameter, including ties. Gaps
  between successive boundary anchors are at most D, giving the stated
  11D step bound. Depth tending to infinity restores coverage on every
  bounded window. A bounded period subsequence cannot collapse to zero
  because each translated inball has disjoint interior. Unbounded
  periods alone yield no periodic witness.

No uniform bound on all plane run lengths or all collar periods is inferred.
