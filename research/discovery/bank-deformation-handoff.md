# High-rank deformation and endpoint handoff

18 December 2026. **Historical handoff.** No plane tiling was constructed
in this investigation. The later [joint length rank theorem](../lemmas/eight-length-rank.md)
settles the rank-nine cases below whenever neither shape can tile alone.

## Reviewed inputs

* [Positive deformation](../reviews/bank-length-deformation-independent.md)
  and [single-slot deletion](../reviews/bank-slot-deletion-independent.md)
  passed separate hostile audits.
* The [connector audit](../reviews/cairo-shared-connectors-independent.md)
  reproduced all 504 slot records, each with multiplicity four, by an
  independent integer calculation. The longer
  [Cairo charge proof](../reviews/cairo-one-shared-side-independent.md)
  originally allowed 2/3 for the star d,d,q with q=120 and m=1.
  The necessary amount is one. A [fresh review](../reviews/cairo-one-shared-side-fresh.md) accepted
  the corrected argument. The finite rank and geometry audit does not use it.

## What generic perturbation does and does not change

For a fixed direction list take the real vector space D of assignments
obtained by rational-linear changes of the joint length span with both
closures imposed. Its positive cone contains the original list. For
each rational equality false on that list the corresponding hyperplane
is proper in D. Thus outside countably many proper hyperplanes, a
positive change preserves *exactly* the old rational relations. One
can see density by varying on lines from the original point toward
any target in the cone. Each false equality excludes at most one
parameter, and the original list lies in no excluded hyperplane.

Every equality already true remains true on the whole cone and its
closure. For instance a pentagon loop in the length graph or an
identity X=2Y with fixed right endpoint cannot be eliminated by this
genericity. Generic injective changes preserve existence in both
directions by the [deformation theorem](../lemmas/bank-length-deformation.md).
A noninjective specialization can only add equalities. A positive
equality of perimeters precludes shrinking either species to a point
with the other surviving on this cone.

Here is an exact test case for that last obstacle. Use the
[Cairo pentagon](../searches/fault-bank-words.md), whose lengths
span F=ℚ(√3,√5), and write P for its perimeter. For p in
7,11,13,17,19 take five lengths P(1/6+√p/1000) and as sixth
take P(1/6−Σ√p/1000). Every length lies strictly between P/8 and
P/5 since each radical is below five. These are the sides of a
strictly convex hexagon. For example choose circumradius r by
Σ 2 arcsin(length/(2r))=2π. At r=P/10 each term exceeds
2 arcsin(5/8)>π/3 and the sum tends continuously to zero at
infinity. The cyclic polygon built from the minor arcs then works.
Independence of the five radicals and 1 over F makes the six lengths
rationally independent and their span intersect F exactly on ℚP.
The joint rank is nine. A alone is impossible by the
[private-arm proof](../lemmas/partial-contact-cairo-private-arms.md).
B alone is impossible by the same budget as in the
[one-shared-side proof](../lemmas/cairo-one-shared-side.md#conclusion),
since its labels have a simple six-cycle and no additive relations.
Neither direction of species collapse is possible by a change on the
joint span. This test refutes only a proposed automatic collapse,
without asserting tileability or survival of other exclusions.

The more flexible fixed-tiling version gives an additional observation.
Any tiling requiring both species has a finite block whose A lengths
on its two banks have different sums. Otherwise A and B totals would
balance separately in every finite block. Independent scaling of one
species would preserve every required equality and the shared-span
compactness proof would produce a singleton tiling. This blocks an
attempt to dismiss the coupled equalities as unused without examining
actual finite blocks.

## All partner sizes

Two proofs use incidence counts in place of trying to
perturb away a forced rational identity.

1. [Basis endpoints](../lemmas/bank-basis-endpoints.md) treats every
   n ≥ 6 at q ≥ 9 when A has independent lengths or passes two
   explicit tests on the pentagon. Mark b independent B slots modulo
   A. At most 2(n−b) units of deficits can come from the remaining
   endpoints. For b=4 a further saving of two units follows by
   tracing the only possible two-step walks in the marked paths.
2. [Rank-four extension](../lemmas/bank-basis-rank-four.md) handles
   every rank-four pentagon except 120,120,90,120,90 with x,y,w,z,x.
   It uses the weights and local cases already audited for two
   pentagons. Credits on matched B sides pay only at stars. Credits
   on mismatched B sides pay only inside their own blocks.

Both passed [independent project review](../reviews/bank-basis-independent.md). For n=5 use the pre-existing
[pentagon budget](../lemmas/pentagon-fault-budget.md).

## Remaining obstruction and concrete next checks

The [Cairo charge proof](../lemmas/bank-basis-cairo.md) and
[sign argument](../lemmas/block-sign-variation.md) now cover the cases
that remained when this handoff was written. The original suggestions
below record the obstacles at the time.

The unresolved all-n scope included rank at most three pentagons
failing one of the two tests and the rank-four exceptional word
with general B relations. For the latter, the old A weights assign
2/3 to the isolated 120 corner d. An m=0 star with two d's and
one 120 corner in a B loop on a shared w or z requires 7/3,
while the two unmarked endpoint credits there give only two.
The separate single-shared proof excludes B loops by its distinct
labels assumption. A future step can look for transferable surplus
at the other endpoints of the B loop, accounting explicitly for
one-T blocks and demands on the same side. At rank at most three,
the immediate test is whether weights of maximum 1/3 can pay the
activated A-only equal-spoke T, closed walks and one-T block
constraints. A proof for those cases must include all admissible
short additive identities and all A-only swaps before using the
mixed credit argument. No generic perturbation removes those
identities.
