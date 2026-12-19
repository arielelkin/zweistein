# Independent review of the zero-perimeter perturbation argument

18 December 2026. **Verdict on the submitted proof — unresolved.** One
quantifier gap in the application of the geometric count. The algebra,
sign tests, counting and periodic case pass. The theorem has a short
repair below. A stronger, separate proposal would also prove the full
sign lemma. Neither change is made to the lemma in this review. A fresh
reviewer should check the selected repair.

## Claim and defect

I reviewed the draft [four-dimensional bound](../lemmas/zero-perimeter-perturbation.md)
with genuine sides, unrestricted contacts and reflections, a plane tiling
and neither species tiling alone. The target is dim U ≤ 2 and hence
dim W ≤ 4 for rational-linear assignments on the joint length span
closing both polygons, with U additionally killing both perimeters.
The intermediate claim places the same bound of two on S with both
restrictions nonzero of rank at most two and every nonzero restriction
having exactly four changes after deleting zeros.

Draft lines 25–26 exclude parallel complete boundary lines in one
tiling. Lines 98–103 invoke the [mixed-block count](../lemmas/zero-perimeter-mixed.md).
Failure of that count produces two parallel complete lines **in a limit**
of translated tilings. Boundary membership persists into the limit,
but long finite chords can grow to complete lines. Nothing in that step
puts the lines back in the chosen tiling. The mixed-block source excludes
such a limit via d ≥ 5, unavailable for arbitrary S or even dim U ≥ 3.
Lines 123–126 split on the chosen tiling and inherit the gap. This is
a missing implication, with no counterexample to the bound established.

**Minimal proposed repair.** At lines 25–26 use “If no plane tiling by
the pair contains two distinct parallel complete boundary lines, then
dim S ≤ 2.” At lines 100–102 specify “exclusion in every plane tiling
by the pair, including placement limits.” At lines 123–126 split on
“If no plane tiling by this pair has two such lines, the sign lemma
gives a contradiction. Otherwise take a tiling with two such lines.”
The spaces W and U depend only on the prototypes. No need to transfer
an assembly or assigned vertex positions between tilings. This suffices
for the target theorem even though it narrows the intermediate claim.

## Checks independent of that repair

* **Rank and d.** The first section of [zero-perimeter assignments](../lemmas/zero-perimeter.md)
  uses no dimension hypothesis for variation or rank. Closure and zero
  sum annihilate 1, cos θ, sin θ on each species. With at most two
  cyclic changes one can separate the signs by a constant or by the
  product of two half-angle sines with roots in transition arcs.
  Rank three would leave a nonzero restriction also killing both
  second harmonics. Four changes could then be separated by four such
  factors, impossible. The upper bound of four comes from the block
  inequality since all active species already have at least four
  changes and uniform positive lower quadratic counts. Inactive species
  disappear. The two restrictions together are injective, so dim U ≥ 3
  suffices for both to be nonzero and some rank to be two. The two
  perimeter conditions cost at most two dimensions. Thus d ≥ 5 implies
  dim U ≥ 3, with no converse used. The auxiliary uniform exceptional
  sets section assumes d ≥ 5, but its counting identity follows directly
  below without that assumption.
* **Reinsertion.** On rank two, annihilating the alleged negative pair
  still leaves another evaluation nonzero. Even for a gap crossing the
  index origin, the pair lies between consecutive survivors. Each old
  gap keeps at least its endpoint difference. Opposite signs of the pair
  force at least two transitions between equal endpoints. Between unlike
  endpoints one perturbation orders the opposite signs backwards, forcing
  at least three. Other vanishing slots cannot offset this. Perturb
  within S for this step. Next perturb outside S by either sign of the
  physical assignment. All visible signs persist for sufficiently small
  magnitude by finiteness. Both species now have at least four changes
  and finite blocks still balance by additivity. A gain of two anywhere
  violates the [block inequality](../lemmas/block-sign-variation.md).
  Thus an invisible run has opposite endpoints for every generic s,
  forcing negative proportionality and excluding the run on rank two.
  Rank one can still have zeros. A single shared z handles them all,
  since generic tests on the augmented list demand only one common
  sign on those slots. No independent sign choices there are needed.
* **Walk count.** Use the same full graph and bank choices for every
  test. For t tiles, m blocks, e edges, h components, b exceptional
  blocks and f=e−t−m+2h walks, unchanged gaps number
  2e−4t−(2m−2b)−C, where C sums ordinary block excesses over two and
  exceptional block changes. Subtracting 2f−2t leaves 2b−4h−C.
  All individual walk excesses are nonnegative by the normal-turn
  parity argument, including repeated edges and reflected tiles.
  Thus their sum is O(R) for each test. There are finitely many tests
  independent of R. On their union of discarded walks, sum Δ/π using
  the upper bound two plus the excess for any fixed test. Each tile
  gap costs a fixed positive minimum turn and gaps alternate. This
  controls discarded incidences even on arbitrarily long blocks.
* **Sign realizability.** Three independent occurrences permit arbitrary
  prescribed signs, surviving generic perturbation. On two disjoint
  successive walk arcs, all changes would determine the terminal sign
  from the initial sign by multiplying fixed factors. Violating each
  prescription gives two unchanged gaps. Repeated occurrences elsewhere
  cannot undo either. If one tile gap always agrees, all remaining
  comparisons must always change. Independent evaluations would permit
  agreement even with bank multipliers, so the remaining connected path
  consists of nonzero collinear evaluations.
* **Mixed walk.** With exclusion in every limit, singleton exclusion
  supplies uniform density by placement compactness. Transverse paths
  give mixed contacts. Subquadratically many mixed blocks would leave
  arbitrarily large disks free of their ends. The three fixed test disks
  force at least two different limiting lines, which cannot intersect
  transversely by disjoint block interiors. Collar packing costs only
  O(R) blocks because each charged side belongs to one block. The full
  graph includes both species on each remaining mixed block. Distinct
  species-changing gaps outnumber all discarded incidences. On a
  retained mixed walk a rank-two A gap spans E or always agrees by
  positive proportionality. Either forces the walk into E. No B
  incidence there can be z. Nonzero intersection forces both ranks
  two and joint dimension three, ruling out rank one and dimension
  four. The B gap in the intersection line always agrees, forcing
  collinearity and hence agreement of the A gap too, impossible.
* **Periodic alternative.** Two lines bound a strip of whole tiles by
  connected interiors and local finiteness. The [strip theorem](../lemmas/unrestricted-one-to-two-periods.md)
  yields a doubly periodic tiling, necessarily using both species.
  The [periodic pencil](../lemmas/periodic-area-pencil.md) applies to
  the very same W, including when a line has mismatched bank endpoints.
  In [support coordinates](../lemmas/area-signature-obstruction.md)
  H1 has entries given by sums of adjacent positive half-angle tangents.
  Its positive area and polarized pairing with Hh equal to 1·Hh/2
  place every zero-sum length list in its negative-definite orthogonal
  complement on closed lists, after quotienting translations. The
  positive weighted sum on U is strictly negative off zero by joint
  injectivity. A determinant pullback has negative index at most two
  even if singular. The pencil's d ≤ 4 alone would not suffice for
  dim U ≤ 2.

## Separate stronger proposal for review

Remove the line hypothesis on S altogether. It suffices to find **one**
tiling with quadratically many mixed blocks away from the boundary.
If no tiling has parallel complete lines, use the geometric count as
corrected above. Otherwise §2 of the strip theorem gives a minimum-width
strip with a horizontally periodic tiling. Every internal straight run
is bounded in this strip, since the argument for the minimum width
applies again to the periodic tiling. Both species occur, since stacking
a singleton strip would tile the plane. Connect two unlike interior
points by a path inside the open strip missing vertices and crossing
sides transversely. Some positive mixed contact therefore lies on an
internal run. Stack identical strips. That contact belongs to a finite
mixed block. Indeed its supporting line is internal, and if it meets
a seam transversely, no native side can cross the seam. Any continuation
through the seam has a simultaneous breakpoint there. Parallel internal
runs stay in one strip. Thus no shear or seam alignment assumption is
needed. The two independent stacking and strip translations replicate
this bounded block in Ω(R²) distinct copies with all incident centroids
inside the square. A bounded nonempty block has trivial translation
stabilizer. This would replace lines 98–103 and eliminate the periodic
area case for this proof.

The target bound also implies joint rational length rank at most eight
by the four scalar closure equations, and at most seven if the two
physical perimeters are rationally proportional, since then U costs
only one dimension in W. These are necessary conditions. No period
or tiling is constructed for a new pair, and the original problem
remains open here. No computation was used.
