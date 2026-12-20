# Partial seams, sliding phases and row multipliers

19 December 2026. **Conditional lemma.** [Independently reviewed](../reviews/phase-multiplier.md). No new plane example or novelty claim.

## Proposed construction and tests

Use one genuine convex pentagon P and one genuine convex (5+m)-gon Q,
m ≥ 0. Fix two nonadjacent X edges on each. Call the two intervening
nonempty chains of Y edges + and −. Use + for the two-edge roof of P.
On Q choose a single-edge chain as − if one exists. Call any such
single-edge chain a base. The following are design assumptions on one
witness.

* The tiling is a stack of bi-infinite rows indexed by the integers.
  A row consists of a sequence of tiles joined one to the next by
  whole X edges. Each tile presents a Y chain on each boundary.
  Consecutive rows share a simple proper polygonal line, called a
  seam, traced once by each bank of Y chains. Seams are pairwise
  disjoint.
* Allow species changes, both hands, either chain up, arbitrary partial
  Y contacts, and variable numbers of tiles per encoded digit. Even the
  locations of digit boundaries need not be tile boundaries.

The idea was to run a multiplier by sliding unequal subdivisions past
one another, using an offset as arithmetic phase, and to read a changing
density by weighting the native lengths. There are two independent
obstructions.

1. **Sliding.** Either the pair has a periodic tiling, or each such
   stack has finite local complexity up to isometry. In particular,
   the offsets of overlapping native edges take only finitely many
   values in one stack. This holds at all angle ratios. A single
   straight line seam can have an arbitrary initial offset across
   different witnesses.
2. **Density.** The following two tests concern changes between seams.
   They apply even when the digit counts have no specified relation
   to the number of tiles in a row.

For i = P,Q let δᵢ be the sum of the native angles on its + chain
including the endpoints, less π times its number of edges. For its
− chain the same difference is −δᵢ by the polygon angle sum. We
assume δ_P ≠ 0 throughout. Otherwise the base endpoints of P are
supplementary and P has a [periodic tiling](pentagrid-pentagon-angular-reduction.md).

Take coordinates in any rational basis for the rational span of all
Y lengths and regard these coordinate vectors as real vectors.
Thus a seam interval has a vector V obtained by adding the coordinate
vectors of all complete native Y edges on a chosen bank. Incomplete
end edges cost O(1). The two bank values agree to O(1) uniformly,
as proved below. Let pᵢ be the vector for both chains of tile i added
together, and rᵢ the vector for its + chain less its − chain. Set

    v = δ_Q r_P − δ_P r_Q,     H = span_R(p_P,p_Q).

Start with n consecutive tiles in a row. Compare V on their bottom
and top intervals. To continue upward take the smallest interval
of whole tiles of the next row covering the current top interval,
ignoring contacts at isolated endpoints. Use the same rule downward.

* **One step.** Unless there are integers a,b with

      a δ_P + b δ_Q = 0,     b ≠ 0,     |a|,|b| ≤ 26 + 4m,

  the top and bottom V differ by O(√n). If a > 0 its bound can be
  replaced by 16, and likewise for b > 0, with the sign convention
  from the cycle below. For Q without a base, |b| ≤ 16.
* **Two steps.** At any angle ratio, if v lies outside H then V changes
  by O(√n) across two successive rows. If v = 0 even one step has
  this bound.

Both tests also work with any fixed real vector assigned to each
Y length, provided that on every complete finite straight portion
between bends the sums on its two banks agree, and some linear
functional is positive on all assigned vectors. In particular with
whole Y matches one may count every distinct length separately,
even in the presence of rational dependencies.

For instance the two-step test in the rational basis applies whenever the four chain
lengths are rationally independent. The tests use the chosen
individual polygons, with constants uniform over rows and intervals.

In particular consider reading x on a seam as a limiting ratio of
two linear functionals of V on long intervals, the denominator
positive on every Y length. This includes using physical arclength
as denominator, and counting each of several rationally independent
lengths separately when there are no other Y lengths. If the limit
is independent of the long intervals chosen, the first test makes
x constant across rows, and the second gives period dividing two.
Indeed each seam length in the comparison is comparable to n by
the positive minimum and bounded maximum chain length. Neither
conclusion permits the updates ×2 and ×(k/3) for k = 1 or 2 on
positive x, as no one- or two-step product is 1. This covers the
updates in the [aligned model](row-carry-size.md) for such a
readout. It does not cover every code by floor words.

## Straight portions

On a maximal straight portion of a seam each bank consists of whole
native Y edges. Any finite endpoint of the portion is a bend, hence
a native vertex on each bank. On each bank all edges except possibly
the first and last are bases. Indeed a chain with two or more edges
has a strict native turn beside every one of its edges at one end
or the other.

Consider any run of bases on this straight portion. Use as states
the possible entering base angles on this bank in traversal order,
at most four values including both senses. At consecutive bases
the two incident angles sum to π since the join is flat. A base
of species i with entering and leaving angles A,B therefore gives
a step from A to π−B, of increment π−A−B = δᵢ. Disregard the
final base if no next base is present. Every cycle has nonnegative
integer count vector c satisfying

    δ_P c_P + δ_Q c_Q = 0.

As δ_P ≠ 0, all cycles have counts that are positive integer multiples
of a single primitive vector u if any cycles exist. By deleting
cycles, any finite subrun has counts equal to one of finitely many
remainders plus a nonnegative multiple of u. The remainder includes
the possible final base. This works even if Q has no base, in which
case no cycle is possible.

Thus the physical distances between any two native vertices on one
straight bank are in a fixed finite set plus nonnegative multiples
of a common number L > 0, the length of the bases counted by u.
Without cycles omit the multiples. The same description holds in
coordinates with the corresponding vector U. The finitely many
remainders allow up to two end edges of longer chains. Comparing
two banks across any subinterval of a straight portion gives O(1)
vector difference. Indeed their physical lengths of complete edges
differ by at most two maximum edge lengths, so the two coefficients
of L differ by a bounded integer. For an interval crossing multiple
bends, every complete intervening straight portion gives **exactly**
the same vector on both banks by rational linearity and equality of
physical lengths, or by the stated hypothesis for other vectors.
Only the two ends can have errors. This proves
the asserted uniform agreement of V.

For overlapping native edges orient both along the seam. Measure
the signed displacement between their initial points. On any straight
portion with a finite endpoint, using that endpoint as origin gives
displacements in a finite set plus integer multiples of L, including
when the origin is at the far end. Displacements are bounded by the
maximum edge length, giving a finite list. On a whole line seam use
an arbitrary native vertex on each bank as origin, adding one fixed
offset for that seam. Two whole line seams would be disjoint parallel
lines. The strip between them is tiled by whole tiles and repeats
by translation perpendicular to the lines, since partial contacts
are permitted. Hence without a periodic alternative there is at most
one whole line seam. The finite list of relative placements across
positive contacts, including whole X matches, now gives finite local
complexity up to isometry. In detail the tiles meeting a disk of
fixed radius are bounded in number by area packing after enlarging
by a tile diameter. They can be connected through positive contacts
in a slightly enlarged disk by paths avoiding vertices, again with
boundedly many tiles. Rooting at one tile leaves only finitely many
possible patches.

## Signed turning and two successive rows

Write Dᵢ for the number of tiles of species i with + up less the
number with − up, in an n-tile interval. On a bank measure angle
excess at each internal vertex as the sum of incident angles there
less π. At a join charge each end angle its value less π/2. At an
internal chain vertex charge its angle less π. A point inside a
native edge contributes zero. The bank sum is signed turning up
to overall sign. On the top bank it is δ·D + O(1).

As in [the signed turning estimate](zigzag-transducer.md), this is
O(√n). To recall the argument, parameterize the simple seam arc by
unit time per native edge of this bank, with h = O(n) edges.
The directed chord from s to t has a continuous real argument on
0 ≤ s < t ≤ h by simple connectivity. Its change along t=s+1 is
the signed turn since the chord interpolates successive directions
by positive combinations in each open step. Instead compute the
change via (0,h), holding an endpoint fixed at a time. At distance
below one only boundedly many edges occur by area packing, each
costing at most π. Edges at minimum distance between R and 2R
from the fixed endpoint number O(R²) and each costs O(1/R).
Sum dyadically up to √n. Farther edges cost O(n/√n) in total.

Writing B,T for the bottom and top vectors on this row itself gives

    B + T = N_P p_P + N_Q p_Q,
    T − B = D_P r_P + D_Q r_Q = −(D_Q/δ_P) v + O(√n),

where Nᵢ is the population of species i. This proves the v = 0 case.
The next row has O(n) tiles in its rounded interval and B' = T + O(1)
by bank agreement. Thus T' − B is within O(√n) of the line through v
by adding differences, and within O(1) of H by subtracting sums.
When v is outside H, projection orthogonally to H bounds the coefficient
of v by O(√n), proving the two-step assertion.

## A graph that allows one bank to wait

The following extends the [whole-edge graph](zigzag-transducer.md).
Subdivide each seam at the union of native vertices on both banks.
On each open subsegment record the unordered pair of current directed
native Y slots, distinguishing species, edge and traversal sense.
There are t = 2(6+m) possible slots. From one state to the next keep
the bijection of bank occurrences and record which slots finish their
native edges. A slot on a continuing edge waits. At least one slot
finishes. Keep all observed transitions, including parallel arrows
with different data. This graph need not remember the offset.

Give each finished slot of a chain with h edges weight +1/h or −1/h
in the component of its species according to the chain sign. Give
waiting slots weight zero. Every directed cycle has **integer** total
weight W and satisfies δ·W = 0. Indeed follow the bijections around
the cycle, allowing a bank exchange. The slot occurrences split into
closed walks, possibly going twice around, using each occurrence once
in total. After suppressing waits each nonempty walk groups cyclically
into whole chains. Internal chain successors are forced by the
directed slot, including across splices of different observations.
At each transition the angle excesses on the two banks add to zero.
Charging joins and internal corners as above groups these excesses
into the signed δ contributions of whole chains. A walk consisting
entirely of waits contributes nothing. This proves the identity.

In a simple cycle count each chain by completions of its first
directed edge. There are two possible first slots for a given chain,
one per sense. Each slot appears with multiplicity at most t+1 over
all unordered states, counting a double occurrence twice. Thus each
sign count is at most 2(t+1) = 26+4m. For a chain with at least two
edges its first slot points to an internal corner. Its partner must
point to a chain end. Otherwise at the next event either two strict
corners would face one another or a strict corner would face a flat
edge interior, both impossible. There are only eight slots pointing
to chain ends, so at most 16 such chain completions. Subtracting
the two sign counts gives the stated bounds for a = W_P, b = W_Q.
If W is nonzero then b ≠ 0 since δ_P ≠ 0.

In the absence of the stated resonance all cycles have zero weight.
Delete cycles to see that every finite walk has bounded weight.
For two successive rounded intervals this gives

    D(next row) = D(current row) + O(1).

Indeed the common arc counts complete top chains of the lower row
and complete bottom chains of the upper row, with opposite signs
relative to D. Only end chains and the bounded rounding affect the
answer by O(1). This works equally for downward propagation.

Finally take any linear functional positive on all Y length vectors,
and apply it to T − B to get S. The successive values change by O(1)
by the D estimate. Propagate M rows upward, using bank agreement
at each step. The functional on the last top is its value on the
original top plus M S + O(M²). Downward propagation gives the
original bottom value less M S + O(M²). Both end values are
nonnegative, and the initial values are O(n). Taking M = ⌈√n⌉
gives S = O(√n). Such functionals span the dual space since
physical length (or the assumed functional) is strictly positive
on the finite list, hence allows all sufficiently small perturbations. This proves the
one-step bound for the full vector.

## Scope and comparison

The web check of 19 December 2026 used
`"finite local complexity" sliding fault lines tilings convex polygons non edge to edge two tiles strip Kenyon`
and `tilings of convex pentagons and heptagons "non-edge-to-edge" strips tiling finite local complexity fault lines convex tilings`.
[Frank and Sadun, §1.1](https://arxiv.org/pdf/math/0701424)
discuss sliding fault lines and unbounded offsets under substitution.
The finite-offset argument here uses the particular two base species
and fixed X joins. It is per witness and does not assert finite local
complexity of the entire space with arbitrary line offsets.
For arithmetic rows see the [primary source record](../literature/priority-constructions-2026-12-19.md)
and [earlier density argument](../searches/row-multiplier-density-gate-luna-2026-11-21.md).

The tests leave finite carries encoded by order, phases accumulated
over many contacts, and length readouts at the simultaneous angle and
length exceptions. No step derives the row model for arbitrary plane
tilings or proves that finite local complexity implies periodicity.
