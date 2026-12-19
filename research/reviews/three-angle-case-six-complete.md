# Independent audit of case 6 completion, 18 December 2026

**Verdict — valid.** The [claim](../lemmas/three-angle-case-six-complete.md)
is the 75-slot signature implication under the indexed case 6 hypotheses,
including non-whole contacts and reflections. No sample decision follows.
I checked the new arguments assuming the cited general bank and period
transfer theorems. Neither the old raw-rank tests nor a density
approximation is needed.

* I tried to break retention with a rare pure type, and with distinct
  pure and mixed lengths using the same index. The test only needs
  unequal retained lengths and therefore different indices. In the
  outer pair branch, identical legs at all y-starts leave only one
  retained index. If both pure types occur anywhere, even once, both
  count. With a single pure type, each occurrence contributes signed
  imbalance two, all mixed occurrences contribute zero and internal
  intervening bases cancel. This works even on periodic laps by
  repeating arbitrarily many laps. The adjacent branch permits the
  selected pair to have equal lengths. No inequality cut excludes it.
* I recomputed the Q directions about y. The vertical ratio
  sin(3π/7)/sin(π/7) equals 1/β and the horizontal projection gives
  the stated y. P closure gives C−D=−(L−l)/β. Substitution reproduces
  the script. The normalization is positive on the nonnegative cone
  off its origin. At every section all inequalities are restrictions
  of the original ten (u duplicates L). Their common zeros on two
  vertices cut out the minimal containing face. The pruning predicate
  is exact even on nonsimple faces, since the current vertex set starts
  exact and is replaced by precisely the retained vertices and edge
  crossings. Positivity is strict by averaging.
* At a transverse inner join after q, continued travel around Q has
  the same cyclic sign even for reflected Q. A terminal leg after an
  A is impossible because the absolute difference of legs is below A.
  If a transverse start reaches an outer slot it ends at 2 and cannot
  stop before or after the opposed leg. At the middle body vertex
  2+2+2 exceeds full angle. A neighbor of type 0 or 1 starts a list
  with no body slot and at most one internal base. The code includes
  all such lists, allowing extra endpoint choices. This step requires
  both body endpoints forced, a property specific to this case.
* I checked reversal, overshoot, self-pairing, same-code ties, and loss
  of the last copy of a native corner. Stopping after a single join
  at an unforced long endpoint only enlarges support. Every actual
  directed contact at a simultaneous endpoint belongs to a full cycle
  or a straight fan, and each required continuation is another actual
  contact. Filtering therefore preserves actual witnesses. A distinct
  [checker](three_angle_six_check.py) uses corner and sign states,
  ordered contacts and a remaining-angle recursion instead of listing
  full stars. It calls the original audited cone generator. I obtained
  28 and 3 two-dimensional cones, 298 body rows, 522 normalized points
  and zero survivors with unequal retained lengths.
* After removing at most seven unpaired sides, each shorter than
  5(A+B), cancellation leaves at most 2·34+7 terms per bank. The
  remaining two Q directions after a used slot and its neighbors are
  adjacent with positive dot product, so the bound holds even if some
  lengths approach zero. A preserved equality need only move one
  witness forward. The reverse implication reruns the argument from
  the other witness.

No repair required. The exact replay uses Sage with assertions and no
timeout, seeds or solver choices.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three_angle_six_check.py
