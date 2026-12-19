# Hostile audit of the extremal angle rank

18 December 2026. **Verdict valid** for the [bound and equality results](../lemmas/high-angular-rank-pairs.md)
and [eleven-slot partition](../lemmas/angular-rank-seven-eleven.md). I checked
the unrestricted model with both species required by the singleton exclusion.
No changes needed. I used the cited density, supplementary escape and
flat gluing results.

* I tested support reduction with duplicate rows, real coefficients and
  unequal species density. A mixed doubled fan and full vertex can share
  a row but the distinguished occurrence can be kept under perturbation.
  Rational row ranks agree over the reals. The projected dimension is
  at most N−d−1, giving s≤N−d and equality forces spanning. The weight
  upper bounds sum to s−h(1−r), as needed. For odd N≥13, m≥6 would
  violate the slot bound even if n=5. For 5+8, saturation forces U and
  the four triples, including possible repetitions within a triple.
  A negative X coefficient −k needs at least max(2,k) Q-bearing
  summands with multiplicity. For k=2, equality requires disjoint
  repeated pairs, whose remaining two angles sum to two. The mixed
  ray contradiction also works when reflections interchange endpoints.
* For 5+7 and 6+6, subtracting pure colors from the species indicators
  leaves positive integer masses. There is no fractional residual
  coefficient because each mixed color sees both species. I tested
  extra vertices in 6+6 with both pure triples. A mixed ray necessarily
  ends at a mixed vertex, so the two boundary residual labels in
  each run really do lead to its middle on those rays. A pure
  vertex's two outgoing boundary ends must be paired, even if they
  end at an extra vertex. Their opposite **indexed** colors still
  agree. Fourfold groups cannot use those two ends. In a fourfold
  group all sides are distinct, and one real ray locks its complement.
  At most two loops per color ensure actual end matchings define
  consistent side pairings. Twelve total sides give even parity
  for self-pairs, and the connected color graph permits tree correction.
* For eleven slots I recomputed deficits as 1/2−(h−b)(1−r).
  At m=6,h=2 a pure weight below one needs a shared slot, but its
  remaining budget is at most r/2 and the Q-bearing deficit would
  already be r/2. For h≥3 each Q-bearing weight exceeds r/2, forcing
  r. In the 5+6 residual r=1/2 case a possible negative coefficient
  in a doubled fan must be even by the Q labels and integrality of
  the doubled X entries. Even allowing repeated X labels, twice a
  single row covering both labels is the only negative possibility.
  It cannot itself be a doubled support row since Q slots occur
  singly. Thus M is actual and the Z-neighbor count applies. At
  r=1 a full vertex carrying twice the pair need not split as two
  adjacent copies. No such splitting was assumed.

No unresolved defect. The partition alone leaves the eleven-slot
periodicity question open.

## Mixed supplementary seam addendum

**Verdict valid** for the [all-mixed extension](../lemmas/angular-rank-seven-eleven-seam.md).
I checked the consecutive splitting even for order PPQQ, and the
possible concern that staggered straight fans might leave a partial
contact. Every X corner disappears and every remaining native corner
is a triple label. None of those can lie inside a combined side, since
its internal splice can only be at an X vertex. With one seam color,
the singleton species fixes the seam length. The only possible change
at the other species exchanges candidate sides in the sense
that either candidate side has this same length, with unchanged far
color. No equality of their directions is needed. With two colors a
seam at one produces a combined loop at the other, certifying a
nonseam occurrence there. Four fixed edges from A to B would consume
all available nonloop ends at both selected vertices, contradicting
connectivity. A fourfold group with C permits choosing the seam status
first. The reflex sector lies in a genuine disk after matching because
its link uses the positive complementary angle. The parity construction
applies without a convexity assumption on the merged face. No repairs
needed. This audit leaves nonmixed groups outside that extension.
