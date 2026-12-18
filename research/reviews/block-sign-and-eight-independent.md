# Independent audit of the block sign bound and joint length rank

18 December 2026. **Verdict valid for both statements.**

I reviewed [block sign variation](../lemmas/block-sign-variation.md) and
[eight as a bound on joint length rank](../lemmas/eight-length-rank.md),
including the parts of their dependencies needed below. I found no defect
requiring repair. I give independent checks of the local counting and of
two reductions which shorten the relevant cases. No proof step here
depends on a finite search.

## Claims and hypotheses

* A plane tiling uses a finite list of fixed convex polygons with positive
  area and genuine sides. Copies may be reflected, arbitrarily oriented,
  and partially matched. Assign any real values to their sides, even
  individually by occurrence. The two bank sums agree on **every finite
  block** cut at simultaneous endpoints. Delete zero entries around each
  tile, omit tiles with empty lists, and count cyclic sign changes c on
  the remaining lists. For centroids in any square of side R ≥ 1 the
  sum of c−4 is at most O(R), uniformly in the square and assignment.
* For prototype assignments obtained from one rational-linear functional
  on the span V of the native lengths, one can kill the entire span U
  of A and bound dim(V/U) by five if B has positive upper quadratic
  count. At equality the weak alternating relation restriction holds.
  If A is a pentagon of rank at least four, equality also forces B to
  have rank exactly five.
* If exactly two fixed shapes admit a plane tiling and each fails to tile
  alone, then dim V ≤ 8. This quantifies over existence with unrestricted
  contacts. The no-singleton assumption concerns tilability itself.

## Attempts to break the graph construction

I considered arbitrarily long offset banks, a ray without any further
common endpoint, a whole line without any, and a T which starts several
other blocks. A compact interval meets finitely many tiles by packing.
Away from finitely many vertices a straight boundary interval has one
native side on each bank at each point. A transverse side through such
a point would put part of the interval inside a tile. The entire native
sides belong to the run, with no overlapping interiors on the same bank.
Closure deals with every remaining point and forces a simultaneous
break at a finite end. Local finiteness excludes a finite accumulation
of breaks. Each side is in just one block.

At any interior point of a block at least one tile supplies a straight
sector. A transverse straight interval through the point would enter
its interior on one ray. Other blocks may **end** at that point. This
distinction is enough because the contracted intervals are strictly
inside their blocks, including the first and last chosen points.
Interior spokes cannot meet these intervals except at their designated
endpoints, since the intervals lie on tile boundaries. The points can
be chosen distinct even on two exactly matched sides, avoiding all
native vertices. Distinct spokes from one centroid have distinct
directions and meet only there by convexity. To implement contraction,
take disjoint thin closed disk neighborhoods of the finite intervals
and singletons, missing centroids and all nonincident edges. The spokes
meet their interval transversely at distinct points. For sufficiently
small neighborhoods they enter once each. Redraw inside each disk by
joining the entry points to its center. This leaves the tile rotations
unchanged and exhibits an embedding even with many branches on one bank.

A selected side is within D of the square for maximum diameter D.
An unbounded incident block reaches the outside, as does a block
continuing to a distant omitted nonzero side. If the omitted side is
inside, its centroid is outside, so that side already meets the inner
D collar. Omission of zero sides cannot affect a bank sum. In every
exceptional case the block therefore meets the two-sided D collar.
Choose a native side of that block meeting the collar, even if at an
endpoint. Its tile lies in the 2D collar and its side is not available
to another block. This gives O(R) blocks by area packing and bounded side
counts. Individual blocks can have arbitrarily many omitted incidences.
The eventual loss per exceptional block is only two.

## Walks, multiplicities and signs

I tested degree one on both parts, a tree, a bridge attached to a cycle,
and nested disconnected components. The permutation on darts which takes
the next edge counterclockwise at the destination traces the boundaries
of a regular neighborhood of **each component**. For a connected plane
component with v vertices and e edges the neighborhood has genus zero
and Euler characteristic v−e, hence e−v+2 boundary circles. This counts
both passages over each bridge. Summing gives f=e−t−m+2h even when an
inner component occupies a complementary region of an outer one. The
empty graph is separate. Every nonempty walk has a tile gap. A singleton
tile gap counts a full turn, including in an isolated edge component.

A side carries one fixed outward unit normal through both traversals.
At a tile the order of the normals follows the order of the spokes, with
positive counterclockwise increments summing to 2π even after deletions.
For a reflected copy both the side order and the physical normals are
taken in the plane. At a block the change of normal modulo 2π is π just
when the two banks differ. Hence a walk with o opposite-bank gaps has
positive integer Δ/π congruent to o modulo two. Original side signs have
even total variation around this closed edge sequence with multiplicity.
Bank multiplication toggles exactly o comparisons. The number of gaps is
even by bipartiteness, so the unchanged count has parity o. If Δ=π
at least one is unchanged, and otherwise 2−Δ/π ≤ 0. No simple boundary
or patch connectivity hypothesis enters this step.

The sum of unchanged counts is at least 2f−2t. Subtracting from 2e
gives at most 4t+2m−4h changes. On a nonexceptional block the incident
signed values after bank multiplication are nonempty, nonzero and sum
to zero. Every cyclic order has at least two changes in this case.
Subtracting the block changes proves the asserted bound.

## Dimension and sign choices

The [placement argument](../lemmas/unrestricted-one-to-two-periods.md)
orders copies by centroid distance and extracts convergent frames in O(2).
Packing bounds the indices needed in any fixed ball, and coverage bounds
the distance of each fixed index. Disjoint interiors persist in a limit,
and every point is covered by one of the bounded indices. Thus if A
cannot tile alone there is a uniform radius of disks meeting B. Enlarging
by D and using disjoint disks gives a uniform positive lower quadratic
centroid count. A sequence of positive upper quadratic counts suffices for
the sign contradictions. No convergence of frequencies is needed.

Values of a rational-linear functional into the reals are arbitrary real
coordinates on a rational basis. They preserve every finite bank sum
because the physical lengths on both banks sum to the same length.
Six independent B classes modulo U can be assigned alternating signs.
Every arc between consecutive prescribed signs still contributes a change
after deletion of zeros, including the closing arc. A vanishing A
contributes nothing. This rules out quotient rank six or larger. At rank
five the same argument forbids six changes for any quotient functional.
If six projected slots have rank five, the image of the dual on them is
exactly the hyperplane of their sole rational relation. Multiplying its
coefficients by alternating signs, any mixture of positive and negative
entries permits a positive vector annihilating the resulting row, by
rescaling the two sign groups. Zeros impose no obstruction. This proves
the stated weak sign condition.

For the additional joint restriction, take five lifted basis lengths
and a sixth independent before projection. Such a slot exists if B has
rank greater than five. The sole quotient relation lifts to a nonzero
v in U, since the lifts are independent. Strict alternating signs on
four independent A slots give a nonempty open set in the real coordinate
space of functionals on U. Removing the hyperplane killing v leaves a
choice. A has exactly four cyclic changes since it has five slots and
the number is even. For the six B values there is one affine equation
with right side the prescribed nonzero value on v. Fix a nonzero
coefficient, choose the overall alternating sign so this term has the
correct sign, and shrink the other five magnitudes before solving for it.
The five lifts and U span V, and this one equation is sufficient for
extension. Thus A contributes zero to c−4 and B contributes at least two,
contradicting the bound. There is no demand for closure of either formal
edge list in this argument.

## Two dependencies about arbitrary contacts

I checked the [shared-span corollary](../lemmas/bank-length-deformation.md)
for changes that rescale B and keep A fixed. A direct sum of the two spans
would permit every such positive rescaling and both polygon closures.
In the rejoining construction, identify native corners first along block
ends. The resulting classes are the old full cycles and the old paths
of native corners at T's. Each path has its two outside rays at one
breakpoint on one bank of just one block. The new opposite bank there
provides a straight sector or a second path. The path has no remaining
outside rays to propagate another identification. Positive minimum side
length ensures locally finite bank lists even on freely shifted lines.
Finite incident sectors give saturated disk neighborhoods in the quotient.
Radii small enough in all common incident faces separate distinct points,
so no global Hausdorff assumption is needed.

For the new minimum length s, two edges shorter than s/2 incident to one
vertex would have to be the two outside rays of a T. The two nearest
opposite-bank breakpoints would then be less than s apart. This proves
the matching property needed for completeness. The grouped affine vertex
functions in the proof have equal values at both ends of a short base,
so their gradients on those triangles are bounded by inverse minimum
center height. All other triangles have base at least s/2 and bounded
diameter. A group with value at least one third thus traps a ball of
uniform positive radius in finitely many compact incident triangles.
This proves completeness for each fixed rescaling. No lower bound uniform
as the scale shrinks is required. Development on the simply connected
complete flat cover gives a plane tiling, since geodesic lifting of radial
segments gives the covering property of the developing map.

If B alone covered arbitrarily large disks in packings, the same placement
extraction would give a B tiling. Consequently in the rescaling by ε every
disk of some radius εR meets A. Far-separated test points force arbitrarily
many A copies within suitably large bounded windows for all small ε.
A-only packing limits then cover the plane as ε tends to zero, contradicting
the other singleton exclusion. The shared span therefore has dimension at
least one.

I also checked §§2–4 of the [area argument](../lemmas/area-signature-obstruction.md).
Only the bounded-block or whole-side version is needed. A uniform bound
on block side counts gives uniformly bounded increments by summing along
both banks from their common start. End sums agree by rational linearity.
At a shared endpoint the next block can restart at zero since only
differences are used. With whole sides one can freely assign values to
each distinct length. Each tile boundary closes after the four scalar
closure conditions on the two prototypes. Every finite circuit encloses
finitely many tiles, so cancellation integrates the increments globally.

A potential extended affinely on centroid triangles has bounded oscillation
per tile. The integral of absolute gradient per triangle is bounded by
oscillation times a constant times diameter, by the barycentric gradient
formula. The absolute Jacobian integral is bounded by the area of its image
triangle, also uniformly bounded. Packing bounds the number of triangles
per tile. Signed Jacobian integrals sum to the signed area of the closed
formal edge list of its type. Subdivisions telescope along a line, and
reflection reverses both orientation and boundary order.

In the rescaling by R the map oscillation over a segment is bounded by
a constant times its length plus O(1/R), by packing along the segment.
This gives simultaneous locally uniform subsequential convergence for
a basis to Lipschitz maps. The scaled gradients have locally bounded
integrals of absolute value. Distributional convergence thus extends
to continuous compactly supported tests, enough to multiply one derivative
by a uniformly converging potential in the divergence formula for the
Jacobian. On the tile side, replacing a smooth test function by one value
per scaled tile costs O(1/R) by the absolute Jacobian bound. Taking
weak-star limits of the two scaled interior indicators divided by their
original tile areas therefore gives the same distribution. Each density
has a positive lower bound almost everywhere by packing fixed enlarged
disks in every large square and differentiating the limiting averages.
The same limits work for basis vectors and pairwise sums, so at one
common point the entire weighted area form is a pullback of a two-by-two
determinant.

The determinant has negative index two. For a genuine j-gon the support
matrix in §4 is symmetric with kernel exactly the two translations,
because zero signed lengths make all consecutive support intersections
coincide. Interpolating turns to equal turns keeps this kernel dimension
fixed. The equal-turn eigenvalues give one positive and j−3 negative
directions after quotienting translations. The positive weighted direct
sum therefore has a negative-definite subspace of codimension two.
The length assignments inject into the two lists, giving negative index
at least d−2 on their d-dimensional closed assignment space. Hence d ≤ 4.
Starting with q independent coordinates and imposing at most four scalar
equations gives q ≤ 8 whenever this bounded increment argument applies.

## Side counts and limiting blocks

Triangles pair into parallelograms. A quadrilateral has an adjacent pair
of angles summing to at most π. A half-turn across their common side gives
a centrally symmetric convex hexagon or, at equality after merging the
two straight vertices, a parallelogram. The same reasoning gives a
centrally symmetric hexagon for a pentagon with adjacent supplementary
angles. The [hexagon dissection](../lemmas/new-angle-equilateral-rational-obstruction.md#centrally-symmetric-hexagons-tile-by-translations)
supplies the elementary lattice tiling. This rules out the small side
counts and the supplementary pentagon case without a classification.

Here is an independent check of the [global count](../lemmas/side-count-and-monohedral-obstructions.md)
and the needed part of the [hexagon limit](../lemmas/hexagon-limit-and-periodicity.md).
Let F count full stars, H count T's, k count native corners at each star,
and N_j count j-gons by centroid in a square. All counts differ from
full incidence counts by O(R) collar terms. Angle and corner counting give

    2F+H = Σ(j−2) N_j + O(R),     Σk = Σj N_j + O(R).
    Σ(j−6) N_j + H + 2Σ_full(k−3) + 2Σ_T(k−2) = O(R).

Thus when all side counts are at least six, a species of more than six
sides contradicts positive lower counts. For two hexagons H=O(R).
Arbitrarily large disks free of T's follow by taking a separated grid
of disks of any fixed radius inside a sufficiently large square. This
gives a limit with whole-side contacts.

More generally the same extraction works if only T's deeper than the
first and last p breakpoints in their blocks have count O(R). Absent
ends are infinitely far away. Every block with more than 2p interior T's
has a counted T within (p+1)D of any of its points, since consecutive
breaks are at most D apart. In the limit any point internal to two
contacting sides has a small disk filled by just their two sectors.
No third tile meets a smaller closed disk in the approximants eventually,
by indexed compactness and interior disjointness. The two approximating
sides therefore still have a positive contact there. Their bounded bank
lists can be retained along a subsequence including both common endpoints.
Each list persists by convergence of the indexed sides. New common
endpoints can split these lists. Extending the limit block through
their common endpoints is impossible by definition. This argument works
contact by contact, and every block has a positive contact. It gives the
bounded increments used above, including the whole-side case p=0.

## Pentagon paired with any n-gon, n ≥ 5

Assume q ≥ 9. Pentagon rank at most three contradicts the quotient bound.
Rank four forces quotient rank five and q=9. The joint restriction gives
B rank five, contradicting the nontrivial intersection of the two spans.
For pentagon rank five I checked the following two remaining cases.

### n ≥ 6

In the [endpoint argument](../lemmas/bank-basis-endpoints.md), every ray
between consecutive native corners starts a block. A finite mismatched
block is mismatched at both ends, because equal first sides would finish
simultaneously. Writing m for the mismatch count, the star costs
m+3k−10 at full vertices and m+3k−6 at T's, plus one per T and minus
one per mismatched end, sum to −2(n−5)N_B+O(R) by the above incidence
identities. The increment at a T belongs only to its straight line.
A T may also be the end of other blocks. No increment is spent there.
Nearest increments pay the two ends of a block except for the deficit
of one on a one-T block. Infinite blocks need at most one payment.

A matched trivalent full star costs −1. A alone cannot supply its closed
three-step walk because the five independent labels form a simple
five-cycle. A one-T block gives X=Y+Z, impossible with A alone.
Mark b=q−5 independent slots of B modulo U. At least one unmarked slot
has a label outside the marked labels by shared span. The marked slots
give disjoint paths and their labels are foreign to A. Thus a matched
trivalent star uses at least one unmarked B endpoint. A one-T block
also needs an unmarked side, since marked labels cannot satisfy the
relation modulo U unless the B terms cancel, leaving a positive length
unaccounted for. Its two endpoint half-charges are disjoint from charges
at matched stars on those endpoints. Splitting each star charge among
its unmarked incidences now costs at most 2(n−b) per B. This suffices
for b ≥ 5.

For b=4 a full unit on an endpoint of an unmarked slot X requires
a neighboring marked P and a two-step walk entirely in marked slots
from P to a marked copy X′ of the label of X. A slot differing from
all marks saves a full unit over the two-end bound. If both endpoints
of X qualify, both neighbors are connected through X′ in the marked
path after deleting X. A backtrack at one end requires distance two
from the other, impossible on a path of length n−2. Two simple walks
require length four. Hence for n ≥ 7 the saving is at least
1+(n−5)/2 ≥ 2. At n=6 there are two unmarked slots. If one repeats
a mark and has a simple qualifying walk, the three successive corner
angles sum to 2π and the repeated opposite vectors cancel. I checked
the [two-face gluing](../lemmas/branching-hexagon-new-chirality-collapse.md#direct-periodic-witness-from-equal-parallel-opposite-sides)
in this case. With opposite sides 2 and 5, corners 0,1,2 sum to 2π,
as do 3,4,5. Pair sides 0,1,3,4 to the corresponding sides on a
half-turned copy and pair 2,5 within each face, reversing boundary
endpoints. The four links each use one of those triples. The resulting
closed flat surface develops on its complete universal cover, giving
the forbidden singleton tiling.

If no endpoint qualifies, the two unmarked slots already save two.
If the only qualification is a backtrack, the repeat is adjacent.
Deleting that loop leaves two five-cycles sharing at most one label.
Every matched trivalent star needs the loop, at most once per B.
Every one-T deficit needs the other unmarked B slot, also at most once
per B. Thus all cases cost at most 2(n−5) per B. Since these payments
move only bounded distances, the deep T's with p=1 have count O(R).
The bounded-block argument and area bound give the contradiction.

### n = 5

A shorter specialization of the [pentagon budget](../lemmas/pentagon-fault-budget.md)
suffices. Shared span forces q=9, both pentagons of rank five, and just
one independent rational relation on the ten indexed slots. The length
label graph consists of two five-cycles meeting in at most one label.
Thus every trivalent full star has a mismatch. The same cost identity
now totals O(R). Only one-T blocks need payment.

If any one-T block exists, X=Y+Z is the unique relation up to multiples.
All ten slot lengths must then be distinct, since a slot equality has
coefficient sum zero and the displayed relation does not. A middle T
with at least three native corners has enough extra cost beyond m to
pay. A two-corner middle with unequal spoke has one unit. With equal
spoke the two sectors use the same unique spoke slot. Its opposite
ends would be supplementary, already excluded. Hence they use the same
corner and Y=Z. If no unpaid block exists we are done.

Otherwise every one-T block has the relation X=2Y. Independence within
each pentagon forces X and Y to be on different species. In particular
the adjacent-X,Y cases of the older proof are unnecessary. At a two-corner
middle both corners use Y, and opposite ends are again excluded. Thus
its spoke is matched and its star has no separate capacity or demand.
Charge one half to each mismatched end of the block. A full trivalent
end cannot have m=1, since its three-step walk would connect X to Y
through matched rays in the disjoint cycles. For m ≥ 2 the star pays
m/2 ≤ m−1. Larger full stars and T's cover all such demands from m,
independently of any extra cost spent at a middle with k ≥ 3. This
again leaves every deep increment for p=1, with only bounded-distance
payments. The bounded-block limit and area bound finish the contradiction.

## Scope of the verdict

Both proofs survive under their stated hypotheses. No repair, adjacent
repeat enumeration, periodic determinant theorem or monohedral classification
is needed for these conclusions. The review does not certify the other
branches of the older pentagon theorem or any additional claims concerning
priority. The rank bound leaves the unrestricted tiling and periodicity
questions at lower rank open, and gives no conclusion for an unused
partner of a singleton tiler.
