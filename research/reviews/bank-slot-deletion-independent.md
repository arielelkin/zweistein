# Hostile review of single-slot deletion

18 December 2026. **Verdict valid.** The [criterion](../lemmas/bank-slot-deletion.md)
assumes A cannot tile alone, B has n ≥ 6 rationally independent sides,
the span intersection is precisely the line of side j, and the two
angles adjacent to that side sum to more than 180 degrees. A tiling
then requires n = 6 and parallel sides surviving deletion. The positive
[deformation proof](bank-length-deformation-independent.md) and
[budget](pentagon-fault-budget-independent.md) have separate reviews.

## Degeneration and genericity

Deleting the direction of j merges the turns at its endpoints. Their
sum is strictly below 180 by the angle hypothesis. Consecutive tangent
lines to the unit circle in the remaining directions thus yield a
positive closed list, independent of the original lengths. Giving
j length zero and all A sides zero respects the sole intersection
and defines a rational-linear assignment because the B lengths are
independent. Interpolating with the original list keeps every side
positive until the limit.

I tried disappearance of B at the limit and a covering failure near
the vanishing side. A-only packings cannot cover arbitrarily large
disks by compactness. Thus the retained B packings approach every
point within εR. For small ε, areas are uniformly positive and
diameters bounded by convergence of the closed polygons to the genuine
polygon with j suppressed. Separated sample points force arbitrarily
many B copies in large enough bounded windows. Conversely, there
are only boundedly many tiles in each fixed window. Diagonal extraction
of poses gives disjoint interiors by convergence of convex polygons
with interior and gives coverage by the εR bound. This works anew for
every positive closed choice of the remaining sides.

With m ≥ 6, the complement of any three slots contains at least three
distinct directions, hence spans the plane. No nontrivial relation on
those slots lies in the closure row space. For m = 5 without parallels,
the same holds using two complementary directions. In the possible
four-slot relations with four distinct indices, a nonzero linear form
taking ±1 in all four directions is impossible. The lines on which
the form is 1 and −1 cut the unit circle in at most two antipodal
pairs. Repeated indices reduce to the previous test after cancellation.
Avoiding finitely many proper hyperplanes in the positive kernel is
therefore legitimate. Nothing requires rational independence of all
the *new* lengths.

## Charge and boundary checks

Distinct labels force a mismatch at each full trivalent star, since
a simple cycle of length m ≥ 5 admits no closed three-step walk.
One T inside a mismatched block would require a prohibited one-against-two
sum. Reserving one T increment at each finite mismatched end makes
all residual contributions nonnegative. For m ≥ 6 this contradicts
the negative quadratic total.

For m = 5 a block with two interior T's has four sides across both
banks. Only the two-against-two swap survives the generic exclusions.
At either T two corners with an equal spoke would be opposite ends
of one indexed side, giving consecutive supplementary angles and a
parallel pair, or the same right corner twice, making the two labels
of that bank equal. Thus each T has positive star cost available to
that block. Longer blocks leave at least half a unit per finite end
after reserving the nearest increment and half the next. At exactly
three T's these half units use the middle increment once in total.
All transfers have bounded spatial range even on unbounded blocks.
The O(R) total then bounds the number of mismatched rays, the T's
near their ends and all deeper T's by O(R). Full stars are bounded
by the mismatch count or positive cost at higher valency. Bounded
corner valency contradicts the quadratic number of native corners
needed to cover the square.

No mathematical repair was needed. Strictness of the angular gap
matters. A gap of 180 permits a flat limit and the remaining polygon
and positive-area extraction are no longer guaranteed. The result
does not assert existence when the necessary conditions hold.
