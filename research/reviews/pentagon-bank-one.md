# Independent audit of the single sign test

19 December 2026. **Verdict valid**, subject to the cited dependencies and exact Z3 checks.

## Claim and hypotheses

I reviewed [the fourth shared length](../lemmas/pentagon-bank-one.md).
Two genuine compact convex pentagons have side words 01234 and 02415
on six distinct lengths. Every equality of two nonempty lists of
lengths with at most N combined entries, repetitions allowed, must
be a permutation, for the computable integer N from the
[one-sign transfer argument](../lemmas/pentagon-complement-cycle.md).
The claim is that any tiling implies a doubly periodic alternative.
Partial contacts, either hand, and omission of a species are allowed.

## Long blocks and possible missing frequencies

Reading AXBCD, YCABD as CDAXB, CABDY and numbering CDAXBY in order
gives the claimed words. The sign class C,D,X becomes 0,1,3. There
are four changes on each word. Common reversal of signs does not
affect the count. The two simultaneous tests in the verifier differ
up to reversal only on dummy label 6.

The singleton, consecutive supplementary, and whole-edge escapes of
[the preceding review](pentagon-bank-more.md) apply unchanged.
In particular, after excluding singleton tilings, both species have
positive lower density by compactness, independently of the chosen
purification. The [mismatch argument](mismatch-density.md) gives
positive lower density of unequal starts after excluding whole-edge
witnesses. Neither density argument needs bounded blocks.

I attacked the use of the [reviewed transfer estimate](pentagon-complement-cycle.md)
with cut lines, rays, long strings of interior joins, one-side banks,
and a T whose transverse spoke is itself mismatched.

* For the chosen purified witness the transfer estimate gives O(R)
  complete nonpermutation blocks. Counting blocks by included tile
  centroids or by containment in the square can change this number
  by only O(R). A block affected by the convention has some side
  touching a fixed-width boundary strip, and each side belongs to
  one block. The same bound covers every cut block. No such estimate
  on the number of joins on these blocks is assumed.
* Let A count unequal signs at paired rays and C unequal signs
  between outside darts at T's. Each full star or half-fan has
  nonnegative excess by the mixed-parity count. Its sum over the
  square is A−C up to perimeter error, using the native corner and
  angle counts. For every complete permutation block C−A is
  nonnegative. Every remaining block contributes at worst −2 to
  C−A, since only ends cost a negative unit. Thus both total excess
  and the sum of slacks on permutation blocks are O(R). This also
  gives A ≤ C up to O(R) for each other cut by the block argument
  alone. Equality of the physical star test survives in the limit.
  In particular full triples have frequency one plus that of
  three-sector half-fans per tile by subtracting corner count from
  twice the angle sum in half-turns.
* Discarding all bad or cut block **ends** costs O(R). For every
  other mismatch, both banks have at least two sides. If the
  starting signs agree, the block is monochromatic, since mixed
  banks force at least two changes in total and there are only two
  ends to pay for them. Hence each flipped dart reaches an outside
  dart with a subset of the sign differences. This charge is injective
  on dart occurrences even if two ends use the same T. Conversely,
  an outside dart either leads to another join or to an end, in which
  case the same inclusion applies except for O(R) occurrences.
  Distances here are bounded by one side, with bounded local multiplicity.
  This proves both positive support implications and the first-join
  inequalities in the presence of arbitrary numbers of interior joins.
  Whole mates and nonwhole dart balances also use just one side.
* A two-by-two nonwhole permutation block reads xy against yx.
  Starting from either end and following the same bank therefore
  selects the other label at the opposite end. Flipping the two
  chosen darts gives its join type. Repeated end or join types consume
  two occurrences. Subtract these swaps with multiplicity, counting
  T's separately from any mismatched spokes at that point. With M
  mismatched rays, T joins and S swaps, the residual inequality is
  T+2S ≥ 2M up to perimeter error. Every remaining complete nonwhole
  permutation block has at least four joins and two ends. Other
  blocks lose at most four units each, regardless of length. Actual
  swaps are bounded in diameter. The same argument gives T ≥ M up
  to perimeter error. All ratios can use one converging subsequence.

## Reflected closure and symmetry

I took the exterior turns of the first word as t₀,…,t₄ in half-turns.
They sum to two. At labels 2,4,1,5 of the second word the turns are
respectively 1−t₁−t₂, 1−t₃−t₄, 1−t₀−t₁ and 1−t₂−t₃. Summing from
heading zero and conjugating the second vector equation gives

    L₀ − L₂E₂ + L₄E₄ − L₁E₁ + L₅E₃ = 0

with the first word's heading vectors Eᵢ. Subtracting from its closure
leaves 2L₁E₁ + 2L₂E₂ + (L₃−L₅)E₃. Taking determinant against E₃
annihilates the last term. The first two determinants have the same
strict sign since 0 < t₃ < t₂+t₃ = a₉ < 1. This works for either
ordering of the two private lengths. Each polygon can independently
be represented counterclockwise in its indicated reading by reflection.
I regenerated the systems by the two species orders and ten readings
per polygon, keeping precisely q₀q₁q₂q₃ = p₀p₂p₄p₁ with q₄ absent
from p. Mapping corners by adjacent labels gives four distinct
systems, including the base one.

## Independent finite coverage

The [verifier](pentagon-bank-one.py) adapts the independent
[seven-case code](pentagon-bank-more.py) with the new
[projection and cells](../certificates/pentagon-bank-one.json).
It uses the earlier corner, normalization and gluing helpers. The
encoding uses a species and two ordered labels per sector, directly
enumerating 20²+2·20³+20⁴ sequences before reversal and cyclic
symmetry reduction. The angle sum bounds, adjacent supplementary
exclusions and sign tests give 2324 stars, reduced to 2110 by repeated
opposite endpoint checks. For the projection indices the least
directed index readings were checked to distinguish these orbits.

The count solver uses nonnegative real weights, one species proportion
strictly between zero and one, all native corner and whole-ray balances,
positive mismatch weight, the 63 cuts up to complement, first-join and
swap inequalities. Nonwhole balance follows by subtracting the whole
incidences from the native counts. The query for any positive mass
outside the 787 listed stars was UNSAT without activating star angle
constraints. The angular solver uses ten angles strictly between zero
and one with pentagon sums three, adjacent supplementary pairs excluded,
and Booleans for possible positive stars. It requires corner coverage,
a full triple and a mismatch, angle sums and opposite incidences of
selected stars, and failure of every conditional gluing and every
geometric exclusion system.

For the 39 gluings I checked each corner on each copy exactly once.
Tracing sides through the outside splices uses every side once and
gives banks with two different ends. Across each paired ray the
opposite bank finishes at the paired opposite ray, with four distinct
side ends for the block. The bank multisets agree and every proper
nonempty prefix pair has unequal multisets. There are 19 four-face
and 20 six-face lists with 322 whole, 60 two-by-two and 16
three-by-three blocks. Proper prefix comparisons therefore involve
at most four terms combined, well inside the cutoff. The angle
constraints give full circular links at the full vertices and close
each half-fan at a unique opposite side interior. Thus each compact
component develops on its universal cover, with a translation lattice
from its orientable cover as in the
[mixed-parity proof](../lemmas/bank-parities.md).

For every trial support in the angular solver, the count query forced
only the absent stars to zero. It allowed **any subset** of the
others to carry positive weight. Each query returned UNSAT. The
negation of a core of zero assumptions therefore eliminates only
supports whose every subset is impossible in the count solver.
The angular solver then returned UNSAT after 160 exclusions in my
run. The different number from the producer's 269 is immaterial.
This covers all supports and establishes the claimed implication
subject to the exact SMT results.

I ran the following command with assertions in the locked repository
environment, Python 3.12.16 and Z3 4.16.0. No timeout or explicit
seed was set.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-bank-one.py

## Defects, repairs and limits

No defects found or repairs required. The review uses the existing
singleton classification, whole-edge result, and the counting part
of the one-sign transfer lemma. Both encodings use Z3 without a
separate verified UNSAT trace. I did not evaluate N or establish
realizability for any particular angular system. The conclusion
does not extend here to additional short relations or to identical
five-length alphabets.
