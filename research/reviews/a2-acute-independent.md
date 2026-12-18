# Independent audit of the acute A2 test

18 December 2026. **Verdict: valid within its stated domain.**
I reviewed [the angle and length test](../searches/a2-acute.md),
its [producer](../searches/a2_acute.py), its calls to
[the scaffold](../searches/a2_seam_exchange.py) and the displayed
plane exclusion. The following replay reproduced the saved certificate,
including the 17,809 motif-compatible pairs, 353 cases reaching
the paired junction test, 907 feasible metric pairs and seven packings.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_acute.py --check
~~~

* I tried to break completeness by reversing the two polygons
  independently and by making the two endpoint angles coincide. Keeping
  one chord word fixed and reversing the other gives both pairings. The
  mixed receive order is independent. The homogeneous sum bound follows
  by adding the two required gaps, irrespective of equality. In the
  actual patch test the two paths can have either hand, and every
  corner value from either exterior list can serve. Identifying equal
  angles loses no continuation because this pass compares only values.
* I checked the seam and the opposite endpoint ordering. For a reflected
  face the scaffold reverses the outgoing arc list and reverses the
  junction indices while retaining their starting junction. Thus both
  banks use opposite traversal. A junction with a paired neighbor
  contributes the two observed outer angles plus precisely two or one
  unobserved values at valence four or three. Their possible independent
  completions enlarge the feasible set. Deletions preserve every
  hypothetical realization. The method would fail to be necessary for a
  cut ending at a junction or a different number of received ends.
* I checked flank indices by taking the edges before and after corner
  k as k−1 and k in each outer list. The code tries both orders.
  A discarded partition identifies every pair identified in its
  retained predecessor and cannot add a feasible metric. Projection
  perpendicular to a generator gives the strict determinant bound in
  the code, since the free normalized coefficients have absolute value
  below one. In rank one a horizontal generator span is necessary.
  The kernel basis is in echelon form. When the chord is free to be
  nonzero it is the first pivot, and each other pivot provides a genuine
  upper and lower bound in the recursive elimination. The midpoint
  reconstruction is an independent feasibility check within that system.
* I checked the printed coefficients against the exact acute lengths and
  the receiver indexing. Q4 is the 120° sector between d and a.
  The other 120° sectors each touch the unit chord. Only P1 provides
  the 75° sector between a and a. The reflected mixed alignment indeed
  demands a 120° sector between a and a. Straight cuts cannot occur
  because no two angles sum to 180° and three exceed it. In a covering,
  any endpoint strictly inside an edge would require precisely such a
  half-star on the other side. The separating-edge test uses
  counterclockwise copies even after reflection, permits touching and
  rules out interior overlaps. To fill 210° with one or two corners one
  would need 210°, 135°, 90°, 60° or 45°. All are absent, and three
  minimum corners already exceed it. This excludes every occurrence of P,
  and a QQ chord requires P.

I found no defect requiring repair. This is a source and logic audit
with deterministic replay, not an independent second implementation of
the metric classification. Nothing here excludes arbitrary continuous
angles, different incidence graphs or unrestricted tilings by the other
tested metric pairs.
