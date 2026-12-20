# Independent second review of the common tip and two Hat obstructions

20 December 2026. **Verdict for each of the three results — valid.**
I read the current arguments independently of earlier reviews. The
findings below concern the stated conditional obstructions. None excludes
all pairs in the research problem. I used the sufficient periodic
constructions for Types 1 and 2 in the indexing of
[the angle restrictions](../lemmas/pentagons-six-lengths.md).
I did not use completeness of the pentagon classification.

## [Common tip](../lemmas/ammann-common-tip.md)

**Claim and hypotheses.** The 17 listed face cycles, shared lengths
and eleven specified angle sums imply that P admits a periodic tiling
alone, with a single indexed corner common to the starts of all pentagon
lists. The two hexagons are congruent. All hands are free. The argument
requires genuine convex pentagons and hexagons. I assumed only that P
lacks a periodic monohedral tiling for the contradiction. H need not
satisfy any exclusion.

**Attacks and checks.** I tried independent reversals even around 40.
In cyclic order 15,17,19,20,21, the bridges to the next face are
12,38,53,68,16. At an equal-hand adjacency the two nonradial lengths
form the multiset {l₁,l₃}. The bridge can define the positive reference
hand, so the matching multiset is {l₂,l₃}, even if some lengths coincide.
The angular relation and pentagon sum give V = 108. Type 2 now separates
A and B since E + V = 180. Both the common initial lengths and the
length in slot 2 survive reflection. The matches 37/38 and 13/16 force
the reversed words of 37 and 13. The five slot 1 to slot 2 matches
then force the central five direct, and the five slot 3 to slot 3
matches force their bridges direct. This fixes 24 and 14 as claimed.

At 38 the contributions are U,U,V. At 47 and 85 the pentagon
contributions are W,Z and Z,U. On face 7 the B,A,?,A segment
starts at side 1 and its first intervening angle is at vertex 25.
For either orientation of 39, a start at 4 or 5 would put the last
A at 1 or 2. Starting at 1 or 2 requires going toward 0 or 3,
respectively. This recovers exactly U or W even if the free sides
duplicate known lengths. Solving gives Z + E = 180 and hence Type 1.

**Defects and repairs.** No outstanding defect. In the source registration
E and G occupy slot 0, while KL is side 3 opposite slot 1 in the
pentagons. I checked the actual incidence embedding as detailed below.
Changing the indexed tips independently remains outside this proof.

## [Separate-hand deformation](../lemmas/newparent.md)

**Claim and hypotheses.** Both simple parents have the same b > 0 and
opposite angular drifts of magnitude d strictly between 0 and 90 degrees.
Each dissection uses the same inventory of two available congruence
classes. Each A and B arc lies on one convex piece, with no restriction
on whether the outer endpoints are genuine corners. Then at least one
class has a periodic monohedral tiling.

**Attacks and checks.** I tried a flat endpoint at the supporting
line threshold, reversed triple matches, additional pieces at small
sectors and reuse of a single copy at different corners.

* At equality on the support line the chord from h₄ to h₁ is itself
  on the boundary. The given chain and chord enclose the entire piece,
  with at most four corners. This handles d = 30 as well. A strictly
  negative projection is impossible.
* With sides counted after merging flat points, two triples on a cycle
  of size at least five can share two positions only along a common
  edge. For two minus signs, even after saving one end turn the demand
  is 360 + 2d. The central angle of B must therefore meet the first
  angle of A. A reversed match with the other inner length requires
  b = 1. In either registration the preceding segment has direction
  150 − d and length at least b. The height falls from X to Y by
  √3 b sin d, impossible on that upward chain.
* With opposite signs and a B present, two shared positions are
  impossible because both would need angle 120 and B separates those
  corners. One shared position exhausts all turn. In the resulting
  pentagon the supplementary angles are 0 and 3. Type 2 excludes
  l₀ = l₃ and l₂ = l₄ by the two orientations. For B/B, the two
  surviving equalities force the eastward subtotal and the tilted
  return vector. For A/B, vertical and horizontal closure give
  l₄ − b = −6s sin d. Thus only A₋ with B₊ survives, isolating B₋.
* In the resulting A₋ piece z > b makes h₀ flat. Its complementary
  60 sector can use only Q. Apart from its B₋ triple Q has just
  150 − d turn available, so any such corner exceeds 30 and there can
  be only one, of angle exactly 60. At h₁₂ the angle α₊ is unsplit
  and belongs to P. The ray from h₀ toward h₁₂ lies outside the first
  P sector, preventing its reuse, and the sector is already filled.
  Hence the arm toward h₀ is shorter than b, forcing b > 1. At h₁₁
  the new 60 sector also needs Q. Its supporting wedge and that at h₀
  both exclude h₄, and the unique 60 corner prevents reuse. This
  justifies the count 2P + 3Q even with arbitrary interior seams.
  The independently checked lower area bound is strictly excessive
  since sin d < 1/4.

**Marked source calculation.** I inspected the first H expansion, the
midpoint insertion and the indexing by determinant sign, and replayed
the rank check. At each marked vertex the angle change is the indicator
on the incoming b step minus that on the outgoing b step, with the
opposite sign in the other hand. The two independent length vectors
and this nonzero angle vector exhaust the nullities 2 and 1. Positivity
and strict sector bounds at 90 and 270 give the open drift range.
This proves necessity for those marked data only. The dissection
argument does not rely on this reduction.

**Defects and repairs.** No outstanding defect. The threshold and
short-arm arguments allow proper subsegments. Unmarked realizations
with other incidences, d = 0 and split arcs require separate arguments.

## [Four pieces](../lemmas/newparent-four.md)

**Claim and hypotheses.** For the same simple parents, H(d) uses two
copies each of P and Q, with both intact arcs assigned to P and at least
five genuine corners on Q. For pentagonal P the opposite parent cannot
be dissected from that inventory in any quantity if d ≠ 30. At d = 30
P has a periodic Type 1 escape. For 0 < d < 30 the exclusion extends to
every P with at least five genuine corners.

**Attacks and checks.**

* At d = 30 the A triple consists of three 120 angles, leaving an
  adjacent supplementary pair for a pentagon. Otherwise the pentagon
  overlap has exactly two positions. A single overlap spends only
  360 − 2d turn on all five corners. With two, the shared inner
  length fixes the assignment unless b = 1. Even in the reversed
  exception the arm on B at h₄ is longer than required. Both pieces
  cannot be flat there. Closure with x = 1 or y = b gives exactly
  the two listed tests.
* For three or fewer pieces, a triple junction inside the parent has
  three positive sector angles, each at most 180. Each pair shares a
  seam from that point, even at a T. Convexity leaves at most three
  boundary endpoints. Without an interior junction each seam is a
  chord that increases the piece count by one. A point inside a shared
  segment lies in the parent interior. Hence the four distinct reflex
  vertices require two disjoint chords with distinct endpoints, and
  either pairing cuts off a leaf with at most four sides. The area
  comparison thus applies also to nonconforming cuts. In row I the
  upper bound at t = 1/7 for H(−d) − 5Q is −5/49 in table units.
* I checked the signed remainder R including possible point contacts.
  If Q copies share no segment, no ray from a contact can cancel
  another ray on top of it. Away from vertices of R the directed
  segments must therefore continue in straight lines, possibly through
  a crossing. Two genuine corners would have to permute the directions,
  with total turn a positive multiple of 360 strictly below 360.
  Even if the two corners share one point there must be at least
  nine distinct corner locations. Thus the copies share a segment.
  The two convex bodies then lie in opposite half planes, meeting
  exactly along that segment. Their two exposed boundary arcs form
  a simple closed curve.
* The only parallel pairs of R in the relevant range are opposite
  sides. The separation tests for pairs 0/4 and 3/7 are strict.
  For 2/6, Y = 0 forces X < 0 so the horizontal segments point away
  from each other. For 1/5 collinearity gives X = −bv, Y = −√3 bv.
  The overlap has length 2bv strictly between 0 and 1. Cancellation
  leaves two loops with disjoint horizontal projections since
  x(V₆) < x(V₂). This cannot give the simple boundary above. With
  no cancellation any crossing or repeated point of R would violate
  simplicity, since its distinct rays would all occur in that boundary.
  The two reflexes must be seam endpoints. The pentagonal half has
  Y > 0 by its genuine first angle and Y + √3 X < 0 puts β above 120.
  In particular 240 − β lies strictly between 60 and 120.
* In the extension with one shared position the forward placement
  overfills h₄ even at b = 1 or 2. Reversal forces all spare turn
  onto position 5 and w/b < 1 since tan d < 1/√3. With two shared
  positions, reversal leaves no turn for a second extra corner.
  Forward placement uses all remaining turn at the two distinct
  extra positions, so both arms end at h₄. The determinant inequalities
  are strict and the half turn exchanges the common seam endpoints.
  This recovers R without imposing the row I relation on b.
* For this hexagon case I checked the strict area inequalities on
  both sides of t = 1/5. At and above that threshold 4v > 2u/√3,
  so the Y test suffices. At b = 1, the area lies strictly between
  four and five Q by the stated monotonicity and the row I endpoint.
  For b > 1 the arm cannot pass the convex h₁. For b < 1 the gap
  on h₂h₃ is positive and shorter than b. An intervening side on a
  straight parent segment cannot end in the relative interior of its
  own native side at a change of covering piece, since a flat sector
  already fills the inward half plane. The short candidate chord
  would bring β into a straight split with every other angle above
  60. This also rules out multiple shorter chords.

**Defects and repairs.** No outstanding defect. The reasoning covers
point contacts, collinear cancellation, and both exceptional equalities
b = 1 and d = 30 within the stated domains. It does not settle other
positive-hand inventories or higher side counts at d ≥ 30.

## Replay of auxiliary checks

Run from the root with assertions enabled in the locked environment
(Python 3.12.16, SageMath 10.9, SymPy 1.14.0).

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/newparent.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/rereview-parents.py

Both completed. The first yielded 25 faces, 35 distinct paired index types
and 34 full links with ranks 26 and 27. The [second](rereview-parents.py)
uses the source rhomb construction for three deflations, B/B at
(s,t) = (1/2,4/5). It maps the first edge of each registered prototype
to each oriented decoration edge of the right scale, verifies the other
edges in the cyclotomic field and joins on common vertex names injectively.
It found a simultaneous embedding and checked that no decoration ray
enters any listed sector. This is a provenance witness, with no claim
of uniqueness or extension. The same script checks the displayed Hat
areas by determinants modulo u² + v² − 1, including both design rows
and the unrestricted b expressions from R. No randomization, numerical
tolerances, solvers or cutoff were used.
