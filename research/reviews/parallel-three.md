# Independent review of three matched sides including a parallel pair

19 December 2026. Analytic review of [parallel-three](../lemmas/parallel-three.md).

## Claim and hypotheses

A finite family of genuine compact convex polygons of positive area has a
plane tiling by arbitrary isometries. One species A occurs within a fixed
distance of every point. Fix a frame on each placement of A indexing three
distinct native sides b,t,p, with b parallel to t. Every positive contact
involving one of these sides is with that very index of another A. Then the
family admits a translation-periodic tiling and hence a doubly periodic
tiling. The contact rule concerns the witness only. The audit allows
overhangs, equal lengths, reference symmetries and reflected placements.

## Attempted counterexamples and checks

**Loss of selected contacts or of A in a limit.** Centroids of A suffice
to express the distance bound after enlarging it by the tile diameter.
The closed bound persists by local packing and placement compactness.
Retain frames even on symmetric copies. A limit contact has an interior
point away from vertices where the two sides fill a disk in half-disks.
Any third tile entering arbitrarily small such disks along a converging
sequence would give a third tile at that point. On a smaller disk the
same two indexed sides therefore meet in positive length by coverage.
This is the limit argument of [the overhang proof](../lemmas/private-triple-heading-overhang.md).
The indexed hull supports a stationary law by square averaging. Under
the contrary assumption of no periodic alternative the complete-line
and finite-ray-end counts of [straight-run purification](../lemmas/straight-run-purification.md)
apply to the underlying unmarked placements. On each finite run the
positive-overlap component of a selected side has equal interval unions
on its two banks by coverage away from endpoints and closure. Equal
lengths starting at the same end give identical subdivisions there.
No uniform bound on the run lengths is used.

**Folded chains, loops and nonplanar contractions.** Genuine parallel
sides are on opposite supports. The chord between their midpoints is
interior except at its ends and its open horizontal slices lie strictly
between the left and right boundaries. Thus the spoke to p is transverse
at its attachment to this chord, even if d vanishes. The unit slabs of a
chain have disjoint open height intervals. The p midpoint would belong
to two such intervals in a self-link. All arcs have disjoint interiors
away from the prescribed incidences since the midpoints are interior
points of whole matches. Each chain is a proper graph, so a connected
disjoint chain stays on one side.

Even a chain reentering a square many times gives at most a collar's
worth of fragments in total with the other chains. Each fragment has
its own retained tile within twice the maximum diameter of the boundary,
by following it to an exit. Uniform area packing bounds this count by
O(R+1). The first and last bank charges are bounded by four per chain.
For a fixed step bound m, enlargement by 2(m+2) maximum diameters
retains a charged pair of connectors, both targets and the entire
intervening path. Contraction of a thin disk around each finite path
orders the incidences on each side consecutively in path order or its
reverse. Distinct changes on a bank yield distinct corners in this
embedding. A corner with two different target chains has distinct
opposite vertices, excluding both a two-edge digon and a bridge
traversed twice. Counting face walks separately in each nontrivial
component gives sum of (length minus two) equal to 2V−4 there, so the
number of all charged corners is at most 6V. Isolated vertices cost
nothing. This bound is per enlarged square, uniform over realizations
for fixed m.

One may orient each chain for counting by choosing the upward unit
normal with positive global y component, breaking ties by positive x.
This convention commutes with translations. The stated Borel tests and
averaging over disjoint half-open integer unit squares give zero
intensity separately for bank ends and for every finite step bound.
The union over integer squares and positive integers m covers every
exception, including changes separated by arbitrarily long finite gaps.

**Reversal of order.** Take any two connectors between the same chains.
The unused continuation rays of both chains start on the exterior side
of the resulting Jordan circuit because they reach infinity and cannot
reintersect the circuit. At each attachment the transverse spoke and
the used chain arc thus bound the interior sector on the spoke side.
The interior stays on that bank along the used arc. Traversing the
first chain upward therefore places the interior on the right, which
requires downward traversal on the second chain with its chosen
orientation. This proves order agreement without assuming the two
graphs share coordinate axes. The single target per nonempty bank in
both directions makes this correspondence onto.

**Mixed hands, vanishing drift and middle heights.** In the first
frame let n record vertical sign and put u = 1−2h, with |u|<1.
Across m steps between successive right spokes the sum of intervening
horizontal steps is nd for even m and zero for odd m, by alternation
and their left signs. The two endpoint contributions sum horizontally
to nd or zero respectively. Their vertical contributions sum to 1
or 1+nu respectively. Thus the displacement between the individual p
midpoints is (2nd,m) or (0,m+nu). The second frame reverses horizontal
sign. The relative isometry taking one indexed copy to the other fixes
the common midpoint and reverses the side normal, leaving just the
half-turn and the reflection. Comparing determinants gives opposite
vertical signs for a half-turn and identical signs for reflection,
also when the unindexed shapes have symmetries.

A change of type would give coincident frames and opposite step
parities, requiring an odd integer of absolute value below one.
For constant half-turn type, the even difference of the two step
counts has absolute value below two. For reflection the norms at
fixed sign and parity are strictly increasing, including d=0 and
h=1/2. Equal steps then put the physical midpoint displacement in
the fixed line of the linear reflection. For an oblique p an odd
step would give a nonzero vertical displacement, impossible. Even
steps preserve n, so the direction of p is constant and fixes m via
the nonzero horizontal-to-vertical ratio 2nd/m. In particular this
branch cannot occur for d=0. For vertical p the frame relation
reduces directly to V=U.

**Index offsets and repetitions.** When a chain is already numbered,
choose any one of its right connectors, say at index j, and give the
new target tile index j. This shifts both lists of the pair together
from the local zero convention. Equal consecutive spacings in both
directions identify every right position with its left mate. No shared
connector at a universal zero is needed. The sign sequences are exact
complements. With both banks in use the forward construction cannot
return to a previous chain, since all earlier chains are on the
incoming side by separation and connectedness of the preceding path.

If the frames agree, two possible bank sequences and two initial
vertical signs suffice. Otherwise an oblique reflection propagates
a common even period L for both signs. The period vector in chain
coordinates is (d times the sum of sn over L tiles, L). For a graph
x=f(y) this implies f(y) minus the linear drift is bounded. A second
periodic path with nonparallel physical vector would have x−f(y)
of opposite signs towards its two ends, forcing intersection.
Consequently each possible local vector has at most two oriented
frames taking it parallel to the common axis. Constant single-bank
sequences satisfy this same argument with L=2. Finitely many such
bounded-width strips and their fixed neighborhoods cannot be
syndetic. In each case two distinct chains repeat their entire
frame and sign data. A translation matching one lower midpoint
then matches every lower midpoint in both directions by the step
recursion. The complete placement matrices agree at each index,
so the same translation transports every individual native point,
including b,t,p midpoints, without any permutation of side labels.

**Gaps or overlaps at infinity and at the cuts.** For translation
T=(a,b) in common graph coordinates the successive graphs are
f_k(y)=ka+f(y−kb). With f_0<f_1 the differences f_{k+1}−f_k
are translates in y of f_1−f_0. The whole b,t matches put a compact
chord inside the interior of its three-tile neighborhood. The finite
choices of the two neighbors give a uniform positive clearance from
all other chains. Thus the differences are uniformly positive even
with vertical shift, and for each y the successive values tend to
opposite infinities as k tends to opposite infinities. The strips
cover and their interiors are disjoint. A chain tile meets only its
own cut of the two bounding cuts, since each cut passes through
tile interiors and whole-side midpoints occupied on both sides.
The two corresponding clipped pieces from adjacent strips rejoin
as precisely the same tile by the indexed translation above. All
other tile interiors lie entirely on one side of each cut. This
justifies the period without assumptions on exterior neighbors.
The [one-period theorem](../lemmas/unrestricted-one-to-two-periods.md)
applies to the resulting unmarked family.

## Defects, repairs and remaining uncertainty

No defect found. No repair required. The index convention above
spells out the pairwise alignment in the proof. The argument does
not supply a syndetic indexed witness for an arbitrary pair or force
the original tiling to have a period. No computation or novelty
claim is involved.

**Verdict — valid.**
