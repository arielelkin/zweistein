# Review of the periodic alternative for equilateral hexagons

20 December 2026.

## Claim and hypotheses

The [equilateral lemma](../lemmas/hexall-equilateral.md) asserts that two
genuine convex hexagons, each equilateral, have a doubly periodic tiling
if they have any plane tiling under the problem rules. The two side
lengths need not agree initially. I checked the order lemma in both
directions, its use to exhaust the symmetry cases and the passage from
actual tilings to necessary finite conditions.

I used the [defect-free limit and honeycomb](../lemmas/hexagon-limit-and-periodicity.md),
[development](../lemmas/two-hexagon-global-sft-encoding.md) and
[reviewed four-length argument](hexall.md) for the shared reductions.
An initial tiling with side subdivisions can change completely on passing
to a trivalent whole-edge witness. The imported monohedral classification
and periodic constructions handle omission, including loss of a type in
this limit. Absent this escape, compactness of the indexed finite alphabet
and development exclude arbitrarily large lattice disks missing either
species. A path between the species then forces a mixed whole edge, hence a
common side length. The two species and mixed vertices have positive lower
densities by bounded-distance presence. This suffices for normalization
and a common convergent subsequence of all finite link counts. No unique
frequencies or recurrence of the initial tiling is needed.

## Geometry and attempted exceptional cases

* **Opposite sides with a vanishing coefficient.** Every lifted three-turn
  sum lies strictly between 0 and 2π, whence each signed δ lies in
  (−π/2,π/2). Among the three directions μ the successive gaps are
  A₁ and A₂, totaling π−A₀. All pair determinants are nonzero.
  The determinant null vector has entries sin A₂, −sin A₀, sin A₁.
  Thus either all opposite sides cancel in pairs or all δ are nonzero
  with alternating signs, including across the three-step wrap. In
  the first case the sums of opposite vertex positions are constant,
  giving central symmetry. Otherwise choose δ₀ negative. Differencing
  adjacent δ makes every even turn exceed its opposite by twice the
  sum of the two neighboring magnitudes.
* **An obtuse mean or a limiting equality.** The means are positive
  and sum to π. For d₀ ≥ d₁+d₂ both sides of that comparison are
  below π/2. Squaring sines therefore preserves the comparison. The
  triangle with side lengths sin dᵢ is a positive rescaling of the
  sine-law triangle of the means. Its cosine law gives
  cos A₂ ≤ −cos(d₁+d₂), since
  sin²(u+v)−sin²u−sin²v = 2 sin u sin v cos(u+v).
  But A₀+A₁ > 2d₀+d₁+d₂ by the two smaller-turn positivities.
  This rules out equality as well. Cycling gives strict triangle
  inequalities. In particular d₀ < A₂ < π−d₀, so 0 < ρ < 1.
  For two distinct means their sum is below π, so the sine of the
  larger is larger even if that mean is obtuse. The derivative bound
  on arcsin(ρ sin x) gives both strict spread inequalities and the
  identical tie pattern.
* **Converse and self-intersection.** The proposed turns sum to 2π
  by opposite pairing. The successive δ differences and three-step
  sign reversal determine δ uniquely, since the difference of two
  solutions is both constant and antiperiodic. Substituting the
  proposed alternating magnitudes reproduces the differences and
  makes the three opposite vector sums cancel by the determinant
  relation. For each oriented side the other steps have inward
  projections first positive and then negative, with at most one
  zero in between. The first and last are strictly signed by the
  genuine-turn bounds. Closure therefore puts every nonincident
  vertex strictly inside that side's half-plane. The resulting
  polygon is convex and determined up to isometry after fixing scale.

## Parity, species symmetries and periodic escapes

The even positions can be arbitrarily permuted by a two-step rotation
and a reversal fixing position zero. A reversed reference is allowed
since the original problem admits reflected copies. Opposites to the
ordered positions 0,2,4 are 3,5,1. A reflection cannot exchange parities
because the parity sums differ. On the even positions it must act as
a transposition. Conversely a tie on two even positions and simultaneously
on their opposites preserves the corresponding reversed turn sequence,
so equal sides give an actual reflection. All three tied means give
alternation. These facts cover both possible single ties, strict order,
and complete equality without any generic-position assumption.

At a trivalent whole-edge vertex, three distinct indices of one species
give one of six consecutive sets, two alternating sets or twelve images
of {0,1,3}. Consecutive turns summing to π give opposite parallel sides
and centrality. Alternation contradicts the strict parity sum difference.
The remaining four-face construction gives exactly the two complementary
native triples by independent endpoint merging. Hence each same-species
sum of three distinct deviations may be required nonzero. This argument
concerns vertices with three native corners in the reduced witness.
It requires no assumption about T-junctions in the original tiling.

When both species alternate, a zero sum of three nonzero signed
magnitudes forces two equal terms and a third of twice that magnitude
and opposite sign. I checked the [three-face pairing](../lemmas/new-angle-two-equilateral-hexagons.md#explicit-three-face-flat-torus)
by merging endpoints. Every vertex has two small-magnitude faces and
one large-magnitude face at indices of identical parity. The specified
opposite assignment of signs across species makes each sum zero for all
real magnitudes. Here and for every conditional gluing, equal sides and
three-sector circular links of angle 2π give a compact oriented flat
surface. The universal cover of a component is Euclidean and its free,
cocompact direct deck group consists of translations of rank two.
This allows disconnected certificates and a periodic escape omitting
one species.

## Attacks on the finite systems

For deviations of turns from π/3, the sum on even positions is 2T.
The difference at an opposite pair is twice the sum of two d values,
strictly between T and 2T by the triangle inequalities and positivity.
Rescaling all deviations together to make the two T values sum to one
preserves the equalities, inequalities and failed sums used by the joint
test. It need not preserve polygon realizability. Dropping realizability
only weakens these necessary conditions.

* The [alternating checker](../searches/hexall_alternating.py) keeps
  A parity with multiplicity three per tile. At B the ray records
  the outgoing sign of one corner and the negated sign of the next.
  Passing to its far end adds the recorded sign to the native index
  and flips the sign. At A only the parity changes. Reversing the link
  and negating signs preserves these unordered rays. All projected
  triples, including repetitions, have the appropriate corner counts
  and equal ray counts up to boundary error. The test can omit a
  separate positive mixed-count constraint without losing a witness.
* The [mirror checker](../searches/hexall_mirror.py) can use positive
  placements throughout by composing a negative placement with the
  appropriate symmetry of its own prototype. It counts every native
  corner, even when angles tie. Cyclic rotations preserve the traversal.
  The far transition to (j−1,i+1) reverses the order of the adjacent
  faces. Reflection is never a quotient on these positive link weights.
* The [joint checker](../searches/hexall_joint.py) uses a common
  subsequence of signed frequencies to justify the unsigned ones.
  A positive unsigned weight has a positive signed summand. Each of
  its three side pairs has positive support, and at the far end of
  each pair a positive incident signed summand exists by equal endpoint
  counts. Repeated matches and self-opposite pairs require no independence.
  The actual support therefore meets both Boolean endpoint clauses.
  Forgetting quantitative signed balances and accepting any legal
  signed completion at each end only enlarges the model space.
* In the alternating and joint disks, the rational entries are a test
  of which triple sums vanish. If all actual vanishing triples also
  vanish on that vector, the actual field gives a disk after moving a
  tile of the required species to the origin and choosing the hand
  and phase by lattice symmetry. This contradicts disk failure.
  Individually pruned triples cannot occur in the hypothesized field,
  since their pruning used necessary angle constraints. Thus a surviving
  triple that fails the test sum must have actual sum zero. This does
  not require physical realizability of any test vector or extension of
  any finite patch.

## Replay and verdict

I ran all three original verifiers and the [second check](hexall-equilateral.py)
with assertions enabled in pinned Python 3.12.16 and Z3 4.16.0.
No timeout, sampling or random seed was used. The second check reuses
the [earlier review's endpoint merging](hexall.py) and independently
builds the 6r² elementary triangle constraints in two orientations.
It clears rational denominators, removes six-tuples without triangle
support and branches over all remaining choices until a contradiction
or a complete assignment. It also checks the two explicit analytic
pairings above.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/hexall_alternating.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/hexall_mirror.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/hexall_joint.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/hexall-equilateral.py

| Certificate and modes | Links or unsigned triples | Gluings | Failed disks |
|---|---|---|---|
| [Alternating](../certificates/hexall-alternating.json) 0, 1, 2 | 216, 156, 156 | 6, 0, 0 | 0, 1, 1 |
| [Mirror](../certificates/hexall-mirror.json) 11, 12, 22 | 365, 384, 365 | 8, 11, 4 | 0, 0, 0 |
| [Joint](../certificates/hexall-joint.json) 10, 20, 00 | 257, 257, 270 | 51, 38, 162 | 3, 0, 344 |

All nine systems returned UNSAT. The joint cases each have 156 supported
match variables. All 280 conditional gluings agreed and all 349 disks
failed independently, including 127 radius-one and 217 radius-two disks
for 00.

**Verdict — valid.** No proof defect found and no repair made.
The imported geometric results and Z3's exact arithmetic decisions
remain trusted. The independent enumeration does not certify solver
internals. I did not reconstruct exploratory timeouts or the pruning
of discarded certificates. The retained constraints suffice on their
own. The conclusion supplies a periodic alternative for this family.
It neither establishes a new realized pair nor classifies all tilings
of a tileable pair.
