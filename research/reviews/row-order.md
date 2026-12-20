# Independent review of order codes on aligned seams

19 December 2026. **Verdict — valid under the stated witness hypotheses.**

## Claims and assumptions

I checked [the aligned-seam arguments](../lemmas/row-order.md). They
give a nonzero translation in some tiling by the unmarked pieces if
one plane stack with aligned whole X cuts satisfies any of these tests.

* For the multiplier with K equal to 3 or 6, chord length is fixed
  per digit and the rotation between successive chord directions is
  fixed per ordered pair, allowing reversal of handedness on an
  entire seam.
* With two species and one constant block vector on all banks,
  the population parities are fixed and the angle functional kills
  the kernel of the two chain differences. Independence of those
  differences alone suffices.
* Under the same vector and parity assumptions, the differences
  satisfy r_Q = h r_P with r_P nonzero. The residual angle
  γ = δ_Q − hδ_P is nonzero, populations per cell are bounded and
  N_Q ≤ M. No two possible bends with the same incoming and outgoing
  X lengths differ by 2nγ for an integer 0 < |n| ≤ 2M.
* Three successive crossings on a cut have only P corners and whole
  base-to-roof matches on both sides, with P a pentagon. This gives
  a periodic tiling by P alone. It includes the whole-edge case of
  two P and a fixed q ≥ 0 hexagons with two two-edge chains each per
  cell and a common number of edges per seam block.

The common model uses the simple disjoint proper seams of the
[stack definition](../lemmas/phase-multiplier.md), a finite family
of genuine convex polygons and one whole X segment between successive
seams at each cut. Cells consist of whole tiles. I treated the grid
as a hypothesis on the witness, without assuming that a finite set
of admissible stars gives such a grid.

## Can one actually repeat the strip?

Along a fixed cut the successive X edges have disjoint interiors
and only consecutive edges meet, by the grid incidence. Distinct
cut vertices are native vertices. Area packing in a disk enlarged by
one maximum diameter bounds the number of incident tiles, hence
also the number of vertices. This proves properness and rules out
a cut that accumulates after many turns. Equal lengths and signed
bends propagate a single direct isometry both ways along the cut.
For cut separation d in indices and at most C tiles per cell, the
corresponding points have distance at most d C times the maximum
tile diameter. A rotation about a point O through angle θ displaces
a point by its distance to O times 2|sin(θ/2)|. Thus a nonidentity
rotation is impossible here. Equal edge vectors already give a
translation without the population bound.

I tried to make nonadjacent translates cross or leave a limiting
gap. The original two lines put one another on opposite designated
sides, by the grid. Translation preserves those side assignments.
For successive lines the forward component of the later line lies
in the forward component of the earlier one by connectedness and
separation. Induction gives disjoint interiors for all strips.
At a shared line the two neighboring strips fill a neighborhood,
also at a bend. Every tile belongs wholly to a strip. Packing now
applies to the entire repeated collection, making the union locally
finite and closed. It is also nonempty and open, hence the plane.
Only the existence of this new periodic tiling follows.

## Floor words and transfer of directions

A fixed oriented path has definite first and last tangent rotations
relative to its chord. Combining those with the directed bend at a
digit junction gives the stated pair rule. This uses signed turns
in the symbol interpretation as well. A freely varying mirror choice
at each junction would fall outside the hypothesis.

I tested arbitrary phases, including phases at floor discontinuities.
For slope x within 1/N of an integer a, the N successive increments
after subtracting a all have the same weak sign, and their sum has
absolute value at most one by telescoping. This includes approach
to K from below. For x within 1/(2N) of a+1/2 the same calculation
for 2x gives at most one exceptional sum in each of two offset
families of N consecutive disjoint pairs. Deleting the two possible
bad adjacencies leaves an arbitrarily long alternating interval.
The update multiplies by 2 modulo powers of K and log_K 2 is
irrational by the factor 3 in K. The required open intervals are
visited by every forward orbit.

A nonidentity rotation of a repeated step bounds all partial sums
by a geometric series. For an alternating pair use the sum of its
two chords as step and the product rotation. Even zero pair sum
would repeat a vertex. Packing gives a uniform contradiction for
arbitrarily long runs. Inverting rotations on a reflected seam
preserves the bounds. The remaining transitions form a path on
the integer digits, with identity loops and inverse rotations on
reverse traversals. Consequently one frame per seam suffices.
The discrepancy of the count of the larger digit from its expected
linear fraction is below one, giving the interpolated mean chord
for every phase. Matching the two ends of an interval on consecutive
seams costs at most two maximum X lengths in displacement. Dividing
by interval size gives a common physical mean. Its norm is therefore
constant on the dense slope orbit and by continuity everywhere.
On each unit interval the squared norm has quadratic coefficient
equal to the squared difference of the endpoint vectors. Their
equality forces each physical chord to be the common mean. The
column argument needs no bound on cell sizes in this application.

## Exact drift and contacts

For each cell the two bank inventories add to the population sum
of the p vectors and subtract to the signed population sum of the
r vectors. Constant V gives 2V and zero respectively. For partial
contacts the rational-coordinate example respects equal total
lengths by rational linearity. Constancy across different blocks
is an extra hypothesis. Looking clockwise from the upward left X
along a top chain of l edges to the downward right X gives l+1
turns of the form angle less π. Reversing the last X adds π.
Hence the upward directions change by the claimed signed δ modulo
a full turn, independent of which hand was used. The bottom chain
gives the opposite charge because the two chains partition the
native corners.

I allowed shared lengths, repeated X lengths and reversal of every
tile in the length walk. Two cells with fixed species parities use
each undirected species edge evenly, so no odd-degree endpoints
remain. Loops contribute degree two. Thus the two outer X lengths
agree. Kernel annihilation makes the net rotation zero. For
independent differences each signed count vanishes, forcing even
populations already in one cell.

For proportional differences, D_P = −h D_Q and β = γ D_Q. To
test for a hidden multiple of 2π I summed the actual corner charges
on the common seam of the two lower and two upper cells. At an
internal chain vertex the deduction is π. At a join the two
deductions of π/2 give the same total. A bank passing straight
through an edge interior supplies π with deduction π. Thus every
internal event cancels, including a partial contact and the
intermediate cut. The left endpoint leaves the right sector sum
less π, which is the signed bend there. The right endpoint leaves
its negative bend. Both sectors on either side of a cut have sums
strictly between zero and 2π. This proves as a real identity

    bend(i) − bend(i+2)
      = γ (sum of D_Q below − sum of D_Q above).

Each two-cell sum is even with magnitude at most 2M. The integer
in parentheses is therefore 2n with |n| ≤ 2M. Length walks above
and below give the same ordered pair of X lengths at both cuts.
Ignoring Y length compatibility enlarges the star lists and cannot
lose an actual bend. The strict bend interval also excludes a
nonzero change when |γ| ≥ π. Absent the stated exception, signed
bends agree everywhere and the bounded-size column proof applies.

## The pentagon crossing test and smallest cells

I used only the Type 1 and Type 2 sufficiency tests in the
[reviewed family conventions](pentagons-six-lengths.md). In cyclic
order D,C,T,G,E the base is edge 4 and the roof edges are 1,2.
With all three equal, D+G = π uses equal edges 2,4 and E+C = π
uses 4,1 in the reflected Type 2 test. The two adjacent pairs are
Type 1. When only one roof edge matches the base, each tile on
either of the two X segments has to use that roof slot at one
end. The middle crossing therefore uses two copies of each endpoint
angle of one X slot, giving Type 1 even if the X lengths coincide.

For two matching roof edges, using both slots in each pair gives
angle sum 2π+t, whereas duplicating both pairs gives a supplementary
base and roof angle. Duplicating only one pair must reduce the sum
by t, selecting its smaller slot with gap t. Three duplications of
the same kind force duplication of the other kind at the middle
crossing through the two X segments. Hence both gaps equal t, so
exactly one of the four corners at a crossing is large within its
pair. With unequal X lengths the two corners from each row share
an X slot. If the large angles use that same native slot the large
count is even. Otherwise each mixed row contributes one and each
unmixed row contributes zero or two. Both rows are mixed together
or unmixed together. Thus unequal X lengths fail.

With equal X lengths L and unit base, the chord from C to G is
1 + L exp(i(π−E)) − L exp(iD). Substitution gives the stated
1 + 2L sin(m) exp(iw). The two roof directions are w−v ± t/2,
giving the other expression. The imaginary part after rotation
by −w forces sin w = 2 cos(t/2) sin v. Since 0 < t < π and
|w| = |v| = t/2, opposite signs are impossible and equal signs
require t = 2π/3. The two larger angles would sum to 2π, violating
strict convexity.

Finally each bank of a small cell has 3+2q edges, one base and
q+1 two-edge chains. The total tip count across the seam equals
the number of internal vertices. Opposite tips would leave an
angle deficit, and successive tips on one bank would reuse an
edge. Thus the two banks have tips at the odd and even indices
respectively. This puts their single bases at opposite ends.
Across the two boundaries of a single cell, the bases must also
be at opposite ends because one pentagon cannot present two bases.
Both end tiles are therefore pentagons and each side of every cut
has the required base-to-roof contact. This includes q = 0.

## Defects, repairs and limits

No defect requiring repair was found. The review is analytic and
uses no numerical or bounded search evidence. It leaves open how
to obtain an aligned stack from unrestricted contacts, whether the
angular exception occurs in a nonperiodic construction, and what
happens for variable geometric representations outside these tests.
