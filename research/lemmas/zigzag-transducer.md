# Changing species along a row of pentagons

19 December 2026. [Independently reviewed](../reviews/zigzag-transducer.md).
Analytic. No computational or novelty claim.

Use the [two-rail setting](pentagon-two-rail.md). In each genuine
convex pentagon select two nonadjacent X edges, leaving three Y edges,
the single base and a two-edge roof. Assume a whole-edge tiling with
X matched to X and Y to Y, allowing arbitrary changes of species and
hand. Use the limit tiling with exactly two Y rays at every vertex.
The proof in the cited note under Rows applies up to its last sentence,
which alone requires preservation of species. Work in this stack. The
conclusions below also hold directly in any such stack.

Use up and down in the order of the rows, regardless of curvature.
For i in {A,B} put δᵢ = π minus the sum of the base angles. We may
assume δᵢ ≠ 0 since otherwise one pentagon already has a
[periodic tiling](pentagrid-pentagon-angular-reduction.md).
For n consecutive tiles in any row put Dᵢ equal to the number of
species i with roof up minus the number with roof down.

**Claim.** Uniformly in the row and interval,

    δ_A D_A + δ_B D_B = O(√n).

Unless δ_A/δ_B is a ratio of two nonzero integers each of absolute
value at most 22, we also have

    D_A = O(√n),    D_B = O(√n).

In this second case the two banks of the n tiles present the same
counts up to O(√n) of every Y length. In particular any fixed
positive weight per Y length gives top-to-bottom weight ratio
1 + O(1/√n). Even in the exceptional case δ_A = δ_B the same ratio
estimate holds for the number of edges. These results concern
geometric weights only. Arbitrary marks depending on local patterns
need not satisfy this estimate.

## Signed turning

Orient a seam with the lower row on its right. At each internal
vertex its signed turn is the incident angle from the lower bank
minus π. On either bank compute the sum of incident angles minus
π per internal vertex. This is the turn on the lower bank and its
negative on the upper. At a join subtract π/2 from each of the
two angles. At a roof tip subtract π from its single angle.
Thus a whole base contributes −δᵢ and a whole roof contributes δᵢ
by the pentagon angle sum. Omitting the end corrections costs O(1).
The upper seam of the n tiles therefore turns by δ·D + O(1).

Here is a refinement of the secant estimate in the two-rail note.
The seam arc is simple, with m ≤ 2n edges. Parametrize by unit
time per edge. On the triangle 0 ≤ s < t ≤ m the directed chord
from s to t has a continuous real argument by simple connectivity.
The lift difference from (0,1) to (m−1,m) is total signed turn.
Indeed along t=s+1 each two consecutive directions interpolate
by positive combinations, so each turn uses the shorter arc.
Estimate via (0,m), holding one endpoint fixed at a time.
Only O(r²) edges meet a disk of radius r ≥ 1 about that endpoint
by tile packing. Edges at minimum distance below one contribute
O(1) total argument variation since each contributes at most π.
Those at minimum distance in [r,2r) contribute O(r) total by
the uniform length bound divided by r on each edge. Sum over
dyadic r up to √m. All farther edges contribute O(m/√m).
This proves the first bound.

## How much imbalance can cross a seam?

Use a directed graph. A state is an unordered pair, with repetitions
allowed, of directed native Y edges tracing a single seam edge on
its two banks, in the same forward direction. Each slot distinguishes
species, native position and traversal sense. There are at most
78 states since there are twelve directed slots. Draw an arrow
for every successive pair of states occurring anywhere in the
stack. Give each state a vector weight by adding the two slot
weights. A roof slot gives +1/2 in its species, a base gives −1.

Every directed cycle has **integer** total weight W with δ·W = 0.
Indeed on each arrow choose one local realization, giving a bijection
of the banks of its two states. On following a cycle the two banks
can be exchanged. Even so, each first edge of a roof is paired
with a second of that same roof in the next state and conversely.
This uses only the native slot and traversal sense, so it remains
true when arrows from different places are spliced. These pairs give
integrality. At each arrow the two banks' sums of adjusted angles
as above add to zero by the vertex equation. Adding cyclically
groups all contributions into full bases and roofs, giving δ·W = 0.

A simple directed cycle has |Wᵢ| ≤ 22. Of the twelve slots four
are roofs of species i, two are bases of i and six are other.
Positive weights in this component sum over all possible states
to 10 + 24/2 = 22 from two roofs or one roof with an other.
Negative magnitudes sum to 3·2 + 12 + 8/2 = 22. Therefore the
nonresonance hypothesis makes all simple cycles weight zero.
More generally, the following argument only needs that zero-weight
cycle property. It can be checked on any larger graph of locally
permitted arrows under the same vertex and pairing rules.

Remove cycles from a finite walk. Its total state weight is bounded
uniformly since the remainder has at most 78 states. For an interval
spanning complete tiles of row j on its upper seam, this weight
equals D(j) − D(j+1) up to O(1), using the consecutive tiles
of row j+1 covering exactly those edges, rounded out to full tiles.
The sign changes because the seam is the bottom of row j+1.
At most two additional edges arise in rounding. Thus

    D(j+1) = D(j) + O(1).

The same estimate holds in downward propagation.

## Nonnegative edge counts

Write S(j) = D_A(j) + D_B(j). The number of top edges of a row
interval minus its number of bottom edges is exactly S(j).
Start from n tiles at j=0 and propagate intervals upward through
M more rows by the rounding rule. The last top edge count is

    top(0) + M S(0) + O(M²).

Propagating downward instead gives bottom(0) − M S(0) + O(M²).
Both are nonnegative, and the initial counts are at most 2n.
Take M = ⌈√n⌉ to obtain S(0) = O(√n). Combined with signed
turning this bounds both components when δ_A ≠ δ_B. The difference
in counts of any length between top and bottom is a fixed linear
combination of these components, proving the remaining assertions.

## Periodic alternatives and shorter palettes

Suppose one species, say A, has neither roof length appearing
on any base or on B's roof. Then the original whole-edge witness
implies a periodic alternative for the unmarked pair. In fact,
on any seam an A roof edge must face an A roof edge. The two
tips are at opposite ends, since two tips at one end would fail
to fill 2π. Both neighboring seam edges therefore also involve
A roofs, and the argument continues indefinitely. The whole
seam presents A roofs only. Its adjacent row consists entirely
of A with one up/down choice, contradicting signed turning as
δ_A ≠ 0. So if neither species has a supplementary base, the
limit tiling uses B alone. Invoke the
[monohedral classification](pentagrid-pentagon-monohedral-filter.md)
only in this last case.

Suppose instead that **no base length occurs on any roof**.
Then a seam containing a roof consists entirely of roofs by
the same continuation. All other seams consist entirely of
bases, and the two types alternate. A base seam gives an infinite
walk on the unordered states made from the four directed base
slots. A simple cycle occurs, and its weight is nonpositive
in both components and strictly negative in at least one.
Consequently δ_A/δ_B must be negative and equal to −p/q for
positive integers p,q at most 10. Indeed each species contributes
at most six slots from the three pure states and four from the
four mixed states. When the base lengths differ, the mixed states
are absent and the two counts are even, giving p,q ≤ 3.
Outside these exceptions the whole-edge hypothesis therefore
implies a periodic singleton by a supplementary base or is impossible.

## Scope and comparison

The idealized row notion and arithmetic motivation are compared in
the [earlier literature record](../literature/priority-constructions-2026-12-19.md).
Checked on 19 December 2026 by direct web retrieval of
[Kari, §§2–3](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf)
and [Siefken, Corollary 5 and Proposition 7](https://arxiv.org/pdf/1410.1572).
Their multiplier arguments concern symbols on a fixed grid. The
restriction here is on realizing changes by counting or weighting
actual Y edges across whole pentagons. No general obstruction to
encoding those symbols, forcing whole contacts, or obtaining
aperiodicity at balanced counts follows. The exceptional rational
ratios may pass the cycle test and still have no geometric realization.
