# Independent review of sliding phases and row multipliers

19 December 2026. **Verdict — valid under the stated stack hypotheses.**

## Claim and assumptions checked

I checked [the partial-seam argument](../lemmas/phase-multiplier.md).
One witness uses a genuine convex pentagon P and a genuine convex
(5+m)-gon Q, m ≥ 0, with two designated nonadjacent X edges each.
Whole X joins make bi-infinite rows in a stack indexed by the integers.
Simple proper disjoint seams are traced once per bank by the intervening
Y chains. Partial Y contacts, both hands, chain reversals and changes
of species are allowed. The P roof is positive and any base is negative.
When δ_P = 0 the two base endpoints are supplementary. The cited
half-turn about the base midpoint then joins two pentagons into a
centrally symmetric convex hexagon after merging the two straight
corners, giving a periodic escape. I use δ_P ≠ 0 for the density tests.

I checked the following conclusions with the definitions of V, r, p,
v and H in the lemma.

* If the pair admits no periodic tiling, each such stack has finite
  local complexity up to isometry.
* In the absence of the specified bounded integer resonance, the
  difference in V across n consecutive tiles is O(√n). The same
  follows for v = 0. For v outside H the corresponding two-row
  difference is O(√n) using the stated rounding.
* The estimates hold for the rational coordinates of lengths and
  for the allowed vector assignments with exact agreement on complete
  finite straight portions and a positive functional. They obstruct
  the stated multiplier updates for positive interval-independent
  limiting ratios under the respective tests.

## Straight portions, relative placements and offsets

A native corner inside a chain has angle strictly below π, so it
forces a bend of the traced bank. This leaves at most two nonbase
edges on a straight portion, at its ends. At a flat join the next
entering angle is π minus the previous leaving angle. With the two
possible traversal senses for each base there are at most four
entering values. The increment π−A−B is δᵢ in either sense. Closing
a walk therefore gives a nonnegative integral vector in the kernel
of (δ_P,δ_Q). Because δ_P ≠ 0, any nonzero such vectors are
multiples of one primitive vector, including the case δ_Q = 0
where it is (0,1) if Q has a base and a cycle occurs. Without a Q
base no cycle is possible. Removing cycles leaves boundedly many
steps and possibly a terminal base. This works for subruns of any
length with no choice of global initial state.

I tried accumulating unrelated phase errors over many bends. On
one straight portion each bank's complete-edge total is a bounded
remainder plus k copies of the common primitive total, simultaneously
for physical length and assigned vector. The physical totals differ
by at most twice the maximum Y length. Positivity of the primitive
physical length bounds the difference of the two k's. At a bend
both banks end native edges, so intervening complete portions agree
exactly by rational coordinates or the explicit assignment hypothesis.
Only the two cut ends can cost O(1).

From a finite endpoint the possible differences of initial positions
of overlapping edges lie in a finite union of translates of L times
the integers, or a finite set when cycles are absent. Overlap bounds
the difference in magnitude. A doubly infinite straight seam adds
one origin difference, potentially arbitrary across witnesses by
sliding an entire half-plane. Two such seams must be parallel and
bound a positive-width strip of whole tiles. Translating copies by
the perpendicular width vector covers the plane with unrestricted
contacts and gives a nonzero period. Thus in the absence of a
periodic alternative at most one independent whole-line origin
difference occurs in a stack. The offset conclusion uses this
qualification. It supplies no common list across all stacks.

Each positive contact now gives finitely many relative isometries
since the native slots, endpoint senses, offset and occupied side
fix the neighboring placement. To include tiles meeting a disk only
at a vertex, choose an interior point of each such tile within a
slightly larger disk and connect them by paths avoiding vertices
and crossing edges transversely. Area packing bounds the number of
tiles in the larger disk uniformly. Simple contact walks therefore
give finite possibilities relative to a root tile even when absolute
orientations vary.

## Signed turning and two rows

The + and − chains together use every corner once and their total
edge count equals the polygon side count minus two. Their adjusted
angle sums are therefore opposite. At joins of two chains the two
half-π deductions give one full π deduction. An edge interior gives
zero excess. Measuring one bank of a simple seam gives the signed
turn up to a common sign, even when the bank on the other side has
additional straight vertices.

For h edges parametrized by unit time, simplicity gives a continuous
argument lift of the secant on the convex domain s < t. Along
t = s+1 the chord interpolates consecutive vectors. A reversal would
retrace an edge interval, so this path counts principal turns. The
alternative path via (0,h) has one endpoint fixed on each leg. Edges
within distance one cost O(1) total by area packing. In a dyadic band
of minimum distances [R,2R), R ≥ 1, each varying segment costs at most
its length divided by R and there are O(R²) segments by packing.
Summing to √n costs O(√n), and all remaining segments together cost
O(h/√n). Since h = O(n), winding cannot invalidate δ·D = O(√n).

Consequently T−B = −D_Q v/δ_P + O(√n). For the next rounded interval
the minimum and maximum chain lengths give size comparable to n,
with bounded end errors, and B'−T = O(1). Subtracting T+B from T'+B'
puts T'−B within O(1) of H. Adding the two differences puts it within
O(√n) of the line through v. When v lies outside H its projection
onto the orthogonal complement is fixed and nonzero, bounding its
coefficient by O(√n). When v vanishes the original one-row formula
suffices. Rational independence of the four chain lengths gives
independence over the reals of their rational coordinate columns
by equality of rational and real matrix ranks. Thus v lies outside
H in that case, since its Q coefficients are opposite and nonzero.

## Spliced cycles, waits and the integer bounds

I tried cycles that exchange banks, revisit one slot while it waits
and splice incompatible offsets. On each arrow the two occurrences
are matched bijectively to those at the next state. Around a cycle
the occurrence walks cover every slot occurrence once, including
a possible single walk going twice around. A wait preserves the
directed native slot and contributes zero angle and weight. After
suppressing waits a finished edge with internal successor forces
that successor, and conversely every noninitial chain edge has its
forced predecessor. The direction includes traversal sense, so
reversal of the tile in a different observation cannot break this
pairing. Each nonempty cyclic walk decomposes into complete chains.
Each contributes its sign once to W, hence integrality. The two
bank sectors at every event sum to 2π. Grouping the adjusted
charges over these chains gives δ·W = 0. No closed geometric
realization of the spliced arrows is needed.

There are t = 2(3+3+m) directed slots. A fixed slot occurs t−1
times in unequal pairs and twice in its double pair. A simple cycle
uses each unordered state at most once as arrow source. A given
chain has two possible initial directed slots, even for a base.
Thus completed chains of each sign and species number at most
2(t+1) = 26+4m. For an initial slot ending at an internal vertex,
its partner must point to a chain end. If both pointed to internal
vertices, the first completion would put a strict corner against
an edge interior or two strict corners together. Both possibilities
leave an angular deficit. Only eight directed slots point to ends
of chains, giving at most 2·8 = 16 completions for any multiedge
chain. Subtraction bounds the magnitude of the signed difference
by the larger sign count. Positive components are bounded by 16,
as is either sign for Q without a base. Any nonzero W has W_Q ≠ 0.
These are bounds in the cycle's own sign convention.

## Propagation, defects and remaining uncertainty

Outside the resonance, deleting simple cycles preserves the arrow
weight and leaves a uniformly bounded path. A common arc counts
complete top chains of the lower row and bottom chains of the upper
row with opposite signs relative to D. Cutting through a waiting
edge or rounding to tiles changes only boundedly many end charges.
Hence D changes by O(1) per row in either direction. A fixed positive
functional applied to T−B gives S changing by O(1) per row, regardless
of the sizes of intermediate intervals. Bank errors and the summed
drift give O(M²) after M rows. Positivity at both ends gives
M |S| ≤ O(n)+O(M²). Taking M = ⌈√n⌉ and using a spanning set of
positive functionals proves the vector bound. The functionals exist
by small perturbations on the finite list of vectors.

For a positive denominator the compared totals grow at least linearly
in n, and all numerator totals are O(n). Differences O(√n) therefore
vanish in the limiting ratios. Interval independence is essential.
Neither 2 nor k/3 for k in {1,2} is one, and no product of two
allowed updates is one. This checks both period obstructions.

No mathematical defects or repairs were required. This analytic
review leaves the simultaneous exceptions, encodings by order and
the existence or forcing of such stacks open. It assesses neither
novelty nor arbitrary tilings outside the stack assumptions.
