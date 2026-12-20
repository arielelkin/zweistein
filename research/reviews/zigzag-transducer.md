# Independent review of pentagon rows with changes of species

19 December 2026. **Verdict — valid for both lemmas.**

## Claims and assumptions

I checked [rail exchange](../lemmas/pentagon-rail-exchange.md) and
[the seam graph](../lemmas/zigzag-transducer.md). The common input is a
whole-edge plane tiling by genuine convex pentagons of two possible
species, in either hand. Each has two nonadjacent X edges. These meet
only X edges. The remaining Y edges form a base and a roof of two
edges. Neither species nor hand need agree across X.

* Rail exchange assumes neither singleton tiles. Both Y palettes are
  the same three distinct lengths, with different bases. Write x for
  the X next to the common roof length c and y for the other X. If
  neither x matches the opposite species' y in length, a periodic
  tiling exists for the unmarked pair.
* For the graph claim, work in a stack with exactly two Y rays at each
  vertex. Write δᵢ for π minus the two base angles' sum and Dᵢ for
  the signed count of species i in n consecutive tiles, positive for
  roofs up. The weighted sum δ·D is uniformly O(√n). With both δᵢ
  nonzero and δ_A/δ_B outside ratios of nonzero integers of magnitude
  at most 22, each Dᵢ is O(√n). I also checked the consequences for
  length counts, edge weights and the two restricted palettes below.

## Limits and topology

I checked the use of [the strip construction](../lemmas/pentagon-two-rail.md)
against the [earlier audit](pentagon-two-rail.md). Species agreement
is unnecessary for obtaining the stack. Nonadjacent X rays and degree
at least three force at least two Y rays. The excess is O(R) in a
side-R square by counting Y ends and angles, so an exceptional star
cannot occur within bounded distance of every point. Arbitrarily large
clean disks give a plane limit by anchoring a tile and extracting
consistent finite neighborhoods. Whole-edge choices are finite per
neighbor, and packing bounds the length of a simple tile walk in a
bounded disk. The graph claim needs no assurance of retaining both
species. The cited proof's assertion of retention applies when neither
singleton tiles, as required in rail exchange.

The formal angles π at tips and π/2 elsewhere rule out a loop of Y
edges and a return to the same Y line across X by the disk turn sum.
The opposite sides of the tiles on one bank trace another Y line
without reversal since the two Y rays at an X end belong to the two
neighbors there. Local finiteness, separation by each proper line and
connectivity by whole-edge walks give the stack. No Euclidean
straightness or common direction of its seams is assumed.

## Rail exchange

I tried a contact between two non-c roof edges. They belong to the
same species i. A tip cannot face a tip at a seam vertex because
these two sectors would exhaust the banks but sum to less than 2π.
At one tip the opposite bank therefore has two outer corners. They
are the non-c corner of i and the c corner of a species j, joined
across X. If j differs from i, this uses a forbidden crossed length.
Otherwise the three roof angles sum to 2π and the base angles to π,
giving the [half-turn construction](../lemmas/pentagrid-pentagon-angular-reduction.md).
This contradicts the singleton assumption. Comparing one base and
one non-c roof side per tile now leaves only O(R) base-base matches
in a square, since each such match uses two surplus bases. Taking
another clean limit preserves all prior local restrictions.

To test block alignment, let rᵢ be the non-c roof length and let a bar
denote the other species. If the lower roof i precedes the upper roof
j in traversal order, the subdivisions are

    lower     (rᵢ c) (rⱼ)     species i, bar(j)
    upper     (rᵢ) (c rⱼ)     species bar(i), j

Both rows have bits up, down. Reversing the traversal reverses both
lists. This includes i = j. Each non-c edge has only one roof owner
and hence belongs to a unique c block. A block boundary is a tile
boundary on both banks. Aligning the two indices within each block
therefore copies bits and complements species through the stack.

A species change at one index boundary persists in every row. If both
pairing parities occur, the bits alternate. At this boundary each tile
uses x exactly when its own roof seam pairs across the boundary, since
c is the inner roof edge of its block. One tile uses the upper seam
and the other the lower. Different parities on these two seams would
give a forbidden x,y match. This forces equal parities at every row,
a contradiction. This argument uses native roles even if one shape
has equal X lengths. With no species change, the original two-rail
theorem applies. With one parity, shifting by two rows preserves
species, bits and placement of c, hence hand and all ordered endpoint
matches. The direct face isometries agree across edges and propagate
to one isometry. Its tile orbit is unbounded by packing, so it is a
nonzero translation.

## Signed turning and the seam graph

With the lower row on the right, a positive turn increases the lower
sector above π. Charging π/2 at each join corner and π at each tip
leaves −δᵢ on a base and 3π − (π − δᵢ) − 2π = δᵢ on a roof. Only
two endpoint charges need correction. I tested the possibility of
unbounded winding. The directed chord admits a real argument on the
convex parameter domain s < t because the seam is simple. Following
t = s + 1 gives principal turns by interpolation of nonopposite edge
vectors. Moving instead with one endpoint fixed at a time gives O(1)
variation from edges within distance one, O(r) from each dyadic
distance band [r,2r) by packing and bounded lengths, and O(√m) from
all edges beyond √m for m edges. The dyadic sum is O(√m) as well.
This establishes the uniform bound even for winding seams.

I tried splicing arrows from unrelated seams, including a cycle
interchanging banks and states containing two identical slots. The
direction of a native slot specifies which end, if any, is the tip.
Each arrow pairs outgoing tip occurrences with incoming tip occurrences
of the same species bijectively. Thus on the cyclic list every first
roof slot has a distinct second slot and vice versa. The cyclic sum is
integral even when one cannot follow a single bank around the cycle.
The adjusted angle at each endpoint depends only on the directed slot.
Consequently the zero sum at each arrow groups into δ·W = 0 without
requiring the cycle itself to extend to any geometric patch.

For each component, among the 78 unordered pairs with repetition the
positive contributions are ten roof pairs of weight 1 and 24
roof/other-species pairs of weight 1/2. Negative magnitudes are three
base pairs of weight 2, twelve base/other-species pairs of weight 1
and eight same-species base/roof pairs of weight 1/2. Both totals are
22. Counting impossible states only enlarges these bounds. A nonzero
simple-cycle vector therefore requires the stated rational exception.

With all simple cycles of weight zero, deleting a segment from a
repeated state up to but excluding its next copy preserves weight.
At most 78 states remain. The two bank contributions on a seam have
opposite signs relative to D, and completing a cut roof adds at most
one edge at each end. Thus neighboring propagated intervals have D
differing by O(1), with a constant independent of their sizes. After
M steps the summed error is O(M²). Writing S for the starting sum of
the Dᵢ, nonnegative final edge counts in both directions give
M |S| ≤ 2n + O(M²). Taking M = ⌈√n⌉ yields the second linear bound.
Its determinant with the turn bound is nonzero for distinct δᵢ.
For equal nonzero δᵢ the turn bound alone controls S. Each length
difference is the sum of Dᵢ times its roof multiplicity minus its
base multiplicity within species i. A fixed positive edge weighting
has denominator at least n times its minimum, as required.

## Palettes, defects and remaining uncertainty

An A roof disjoint in length from all bases and B roofs forces A
roofs on the whole seam by the opposite tips. This would give
|δ·D| = n |δ_A| in one adjacent row. With nonzero δᵢ it therefore
leaves a B-only plane limit. I accept the cited
[monohedral classification](../lemmas/pentagrid-pentagon-monohedral-filter.md)
as imported for the periodic alternative. When no base occurs on
any roof, all-roof seams alternate with all-base seams. A simple
base cycle uses at most three pure states per species and four mixed
states, hence at most ten slots per species. Both counts must be
positive by the angle equation and nonzero δᵢ. Their negative ratio
gives the claimed exception. Unequal bases remove mixed states,
leaving even counts at most six and reduced bounds of three.

No mathematical defects or repairs were required. This was an
analytic review. I did not replay the external monohedral
classification or assess novelty. The estimates concern the stack
and weights fixed by length. They do not address arbitrary local
marks, realizability of exceptional ratios, or forcing a whole-edge
witness from unrestricted contacts.
