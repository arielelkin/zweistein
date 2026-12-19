# Independent audit of lone native corners

18 December 2026. **Verdict valid**, conditional on the cited interface
turn cone and its walk decomposition. The scope is limiting frequencies
in unrestricted plane tilings of convex pairs with neither singleton
tileable. I checked the bound, the half-integer specialization with
strict lower bound 1/4 and the n=7 incidence and metric consequences.
No repair needed.

* With angles in π units, move the 3T term to the left. At a mixed
  point the expression to bound is 6−3k−3s−2.1c+1.2N. Even allowing
  straight runs it is at most 6−3.9k−0.9s for k≥2. At k=1 a straight
  B alone gives zero, a straight plus any B corner gives at most
  −0.9, two native B give at most zero and a single native B gives
  2.1. The two pure B cases give at most −0.3 and −1.2. The cone
  implies 3T−1.2N≤0 in aggregate. Dividing by 0.3 gives exactly
  7L≥3n−20. Slot labels can be chosen arbitrarily on symmetric tiles,
  since each tile uses each index once. Each lone angle equals two
  minus the sum of A sectors, straights included.
* I tried to use a zero-turn branch or a straight on the smaller side.
  A total 1/2 forces a single native by the strict bound. A branch
  thus has totals 1 and 1, each split into two or three positive runs
  strictly below 1. In particular every branch is recorded even after
  suppressing zero turns. For the omitted generator the frame-free walk
  therefore cannot pinch. With reflex first and first step east, write
  the lengths in order as e,r,a,d,a−e,d−r. Closure forces 0<e<a
  and 0<r<d. This is the advertised rectangle minus a notch of width
  e and height d−r. With the cut at top right and f=d−r, the left
  side above f translates by (a,−f) to the right, and below f by
  (a−e,d−f) to the notch. The bottom from e onward translates by
  (−e,d) to the top, and the rest by (a−e,d−f) to the notch. Thus
  the lattice multiplicity argument works also with incommensurable
  dimensions.
* After restriction to the support, the integer generators are still
  drawn from the original restricted lists of minima. No cancellation
  introduces a forbidden coordinate. Nonpositive generators have
  p−3m≤0 and strict inequality against 2j when j>0. At turn 2
  and j=0 the only possibilities below m=2 are excluded by size
  and the notch. For j≥1 the integral difference is ≤3 and the
  size bound eliminates (j,m)=(1,0). Thus positive branch frequency
  really does force strictness. In particular a small number of
  macroscopic walks converging to neutral vectors cannot evade it.
* A straight B plus native corners at total 3/2 uses at least one
  native corner and contributes at most −1/2 to 3b−2c. At a balanced
  point a B straight alone contributes zero, otherwise c≥2. All
  other star bounds in the two sums follow directly. Combining gives
  v≤8−n−2h, and at seven sides u−3v−6h≥2(1−v−2h).
  Hence equality with h=0, v=1, u=3. In particular all exterior
  budget is spent, and all paired incidences require exactly two
  native B corners without a straight. Their angles exceed 1/2, so
  the single right slot follows even with repeated angles.
* A change on the interior of a B side involving a neighboring B
  requires a B corner there, since two straights exhaust the disk.
  The allowed B stars forbid this event. Changes between two A
  neighbors on mixed sides are harmless. At a paired endpoint the
  two B sectors meet along the unique B-to-B ray and both end there.
  Bounded packing in fixed collars transfers the density statement
  to both tiles of each match. Each matched pair transforms both
  endpoint angles, regardless of hand. Odd size gives a fixed tag,
  necessarily of endpoint sum 3/2.

No inference from density one to every tile, or from the tagged test
to an actual tiling, is justified. No remaining objection within the
stated scope.
