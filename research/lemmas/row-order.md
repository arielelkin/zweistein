# Order codes on aligned seams

19 December 2026. **Conditional lemmas.** [Independent review](../reviews/row-order.md) passed. No new tiling or priority claim. No computational search.

In the proposed multiplier a digit could be encoded by a permutation
of a fixed stock of steps. A count of lengths would miss the signal.
There are three periodic alternatives below. The first uses the actual
chords of the digit paths. The second uses just the two side chains
on each convex tile and allows arbitrary signals, including hidden
states that change the geometry of the same digit. The third
uses only three consecutive crossings along one cut.

## Aligned columns

Assume one plane witness is a stack as in the
[seam lemma](phase-multiplier.md), with the following alignment.
Index the seams by j in Z and take consecutive cut points z(i,j)
along each seam, i in Z. Use a consistent orientation of the plane
and the rows, with increasing j on the left when traversing the seam.
In row j, X edges join z(i,j) to z(i,j+1), one whole edge per cut.
Each cell between two consecutive cuts is a finite nonempty row of
whole tiles joined across X edges. Thus the cells form a topological
square grid, with all four angles at each grid corner native and
strictly between 0 and π. The vertical edge vectors are

    E(i,j) = z(i,j+1) − z(i,j).

The two banks of a seam may have different subdivisions. In the first
test even the species and side counts can be arbitrary in a fixed
finite family of genuine convex polygons.

**Column observation.** If for two different cuts i < k the vectors
E(i,j) and E(k,j) agree for all j, the unmarked pieces tile periodically.
When the tile count per cell is uniformly bounded, it suffices
that the lengths agree and the signed bends
from E(i,j−1) to E(i,j) and from E(k,j−1) to E(k,j) agree for every j.

To prove this, the equal bends give one rotation R of vectors taking
all E(i,j) to E(k,j). The direct isometry with that linear part
taking z(i,0) to z(k,0) carries the entire first cut to the second.
If it is a rotation through a nonzero angle, bounded separation of
the corresponding points forces both cuts into a bounded disk.
Here bounded separation is automatic when the number of tiles per
cell is uniformly bounded, as assumed **for this rotation argument**.
The points escape bounded disks by local finiteness. Thus R is the
identity in that case.

For equal vectors there is a direct proof valid for **every** finite
family. Put T = z(k,0) − z(i,0). The cuts are translates by T ≠ 0.
The strip and its successive translates by T tile the plane. Indeed
the translates of the first cut are ordered disjoint proper lines,
since each lies strictly on the forward side of its predecessor
and these sides are nested by separation. The closed strips have
disjoint interiors and around every point of their union they cover
a neighborhood. To see that the union is closed, every translated
tile meeting a bounded disk lies in the disk enlarged by the maximum
diameter. The positive minimum area bounds the number of such tiles.
This proves coverage and the column observation in all cases used
below.

## The floor-word multiplier with fixed digit shapes

Use k = 1 or 2, K = 6/k and slopes x in [1,K). Pass to the next
seam by doubling below 3/k and multiplying by k/3 otherwise. Allow
any phase t per seam and use the digit

    a(i) = floor((i+1)x + t) − floor(ix + t).

Assume that each digit has a fixed oriented seam path from cut to
cut up to translation and rotation. Assume the bend at a cut depends
only on the ordered pair of neighboring digits. More generally,
one may just assume each chord has a prescribed
length per digit and the rotation taking each chord direction to
the next depends only on the ordered pair. A global reflection of
all data on any individual seam is harmless.

**Conclusion.** The pieces permit a nonzero translation. In
particular, writing each digit by a word of two geometric symbols
of equal multiplicities across digits cannot force aperiodicity
under these hypotheses. Each symbol may have a fixed path and the
angle between symbols may be any fixed function of the two symbols
in order, even across a digit boundary. The argument does not use
the equality of multiplicities.

In logarithms base K the slope update rotates the unit circle by
log_K 2. This is irrational by prime factorization and the forward
orbit is dense. There are arbitrarily long runs of each digit a
and of each alternation a,a+1. For a run take slopes approaching
the integer from inside the interval. Any N digits then differ from
that integer in fewer than two places once the slope error is less
than 1/N, by telescoping. For the alternation take slopes approaching
a+1/2. Over N successive **disjoint pairs** at most one pair has
sum different from 2a+1 when the slope error is below 1/(2N).
For pairs starting one site later the same fact holds. This leaves
arbitrarily long intervals with all adjacent digits different.
These arguments work for any phases.

Let R_ab denote the rotation increment of chord direction. A run
forces R_aa = 1, since otherwise the chord endpoints stay in a
uniformly bounded disk centered at the initial endpoint, by a
geometric series. The number of cuts in such a disk is bounded by
tile area packing and bounded side counts. Applying the same
argument to pairs in an alternating run gives R_ab R_ba = 1 for
b = a+1. These are all the pairs possible. Choose one direction at
1 and propagate along 1,2,...,K by these rotations. Let u_a be the
resulting vector with the prescribed chord length. Each seam
therefore has one orthogonal frame S_j in which all its chords
are given by this list, i.e.

    z(i+1,j) − z(i,j) = S_j u_{a(i)}.

The mean chord over N consecutive digits converges by telescoping
the floors. In that frame it is the linear interpolation u(x)
between vectors at adjacent integers. The physical vector S_j u(x)
is identical on consecutive seams, since over any N sites the
displacements differ by at most twice the maximum X length.
Consequently the norm of u(x) is constant on a dense set, hence
on [1,K]. On [a,a+1] the quadratic coefficient of its squared norm
is |u_(a+1) − u_a|². All the vectors coincide. Thus the actual
chord is the same at every site and seam. Subtraction gives
E(i+1,j) = E(i,j) everywhere and the column observation applies.

## Context-dependent shapes with fixed counts

Take two species P,Q with two nonadjacent selected X edges on
each, separating two nonempty Y chains called + and −. For the
pentagon choose + to be the two-edge roof. For each Y length
assign a real vector. Examples are independent coordinates per
length for whole contacts, or the coordinates of the physical
lengths in a rational basis of their rational span for partial
contacts. Let p_s be the sum of the two chain vectors of species s
and r_s their difference (+ minus −). Let δ_s be the sum of the
interior angles along the + chain including both ends less π times
the number of its edges. The corresponding number on − is −δ_s
by the polygon angle sum.

Assume that **every** seam block between consecutive cuts has
the same assigned vector V on both banks throughout the entire
stack. No digit or uniform assignment of geometry to words is
needed. For a cell let N_s be its population of species s and D_s
the number of s with + on top minus those with − on top. Then

    N_P p_P + N_Q p_Q = 2V,
    D_P r_P + D_Q r_Q = 0.

Write β = δ_P D_P + δ_Q D_Q. Rotation by β takes the entering X
direction to the leaving X direction, directing both upward.
Indeed start on the left X going up, walk along the upper chain
and go down the right X. The path is clockwise around that tile,
so its turn for an h-edge upper chain is the sum of its h+1 angles
less (h+1)π. Reversing the last direction adds π. Compose over
the tiles of the cell.

**First criterion.** If the kernel of (r_P,r_Q), viewed as the
two columns of a linear map, is annihilated by (δ_P,δ_Q), and
N_P,N_Q have fixed parities, there is a periodic alternative.
In particular independence of r_P,r_Q suffices on its own.

Indeed β = 0. Across two consecutive cells each species occurs an
even number of times. Regard a tile of species s as traversing an
undirected edge between its two X lengths, allowing loops. The
resulting walk has even incidence at every length, so its endpoints
coincide. Thus E(i+2,j) = E(i,j). If the two columns are independent,
both D_s vanish and each N_s is already even. One column suffices.

Fixed populations follow, for instance, if p_P,p_Q are independent,
or if the total population is fixed and p_P differs from p_Q. For
a pentagon and a (5+m)-gon with m ≥ 1 and ordinary counts of each
length, fixed total population suffices since the sums of entries
are 3 and 3+m respectively.

**Second criterion.** Suppose r_P is nonzero, r_Q = h r_P, and
γ = δ_Q − hδ_P is nonzero. Assume fixed population parities and
a uniform bound M on N_Q and a uniform bound on cell sizes.
For X lengths a,b define T(a,b) as follows. List all possible
four-corner stars with an incoming X edge of length a, an outgoing
X edge of length b and the other two rays Y, alternating X,Y,X,Y.
At each X edge require both corners to have the indicated length.
Allow either hand. Y lengths can be ignored. Require angle sum 2π.
For each star include the signed bend from the incoming direction
to the outgoing one, in (−π,π), given by

    bend = π − (left angle sum).

**Unless** for some a,b two members of T(a,b) differ by a nonzero
integer multiple of 2γ with multiplier of absolute value at most
2M, there is a periodic alternative. In particular |γ| ≥ π suffices.

To see the exact equality of real angles needed here, compare the
bends of cuts i and i+2 where they cross a seam. The seam between
the cuts is the upper bank of the two lower cells and the lower
bank of the two upper ones. Add the β values over the two lower
cells, and subtract those of the two upper cells. The contribution
from any top chain is its δ with the appropriate sign. For the upper
cells use bottom chains, absorbing the minus sign. Compute these
quantities by charging each internal native angle its value less π
and each end its value less π/2. At every interior point of the
seam block with a native vertex the two banks cancel, since the
charges count the angle total less 2π. At a T use a flat sector
of charge zero. At the left cut the remaining charge is the sum
of the two angles to the right of that cut less π, hence its bend.
At the right cut the remaining charge is minus that cut's bend.
Thus the difference is exact, with no ambiguity modulo 2π.

Each β equals γ D_Q. Each two-cell sum of D_Q is even and of
absolute value at most 2M. Lengths at the two cuts agree by the
walk argument. Hence a change of bend forces the displayed
exception, and without such a change the column observation applies.

For ordinary length counts with a pentagon P, the entries of r_P
sum to 1. Thus any proportionality factor h is the **integer**
difference between the numbers of edges on the two Q chains.
This makes the test concrete even when all turns are rational
multiples of π. It applies without requiring a cyclic rotation
of a symbol word to be recognizable from its surrounding tiles.

## Three crossings on a cut

Consider three successive grid corners on one vertical cut. At
each require four P corners and on **each** side of the cut a
P base facing a P roof edge across the seam, matched whole.
Here P is a pentagon with its one-edge base and two-edge roof.
Then P admits a periodic tiling alone.

Use the Type 1 and Type 2 sufficiency conditions as in the
[six-length restrictions](pentagons-six-lengths.md). Only those
standard families are imported, without a need for exhaustiveness.
Write D,C,T,G,E for the angles in cyclic order with DE the base,
T the roof tip, DC and EG the X edges. Let a be the base length.
If only one roof edge has length a, every X between the three
crossings has a fixed native slot on both sides. Indeed at one
end of that X each incident tile presents its roof, and that roof
must use the unique edge of length a at the cut. At the middle
crossing we therefore have two D and two C corners, or two E
and two G. Either gives adjacent supplementary angles, Type 1.

Otherwise both roof edges have length a. Any one base angle and
one outer roof angle summing to π now suffice. The adjacent case
is Type 1. For the opposite pairs D,G and E,C use Type 2 with
the base and a roof side of the same length. Suppose neither
escape applies. Put t = π − T > 0. The four outer angles sum
to 2π+t. Each crossing uses two base and two roof angles.
If both pairs use distinct native slots, the sum is too large.
If both use repeated slots the sum gives a supplementary pair.
Hence exactly one pair repeats. If the base repeats, it is the
smaller base angle and |D−E| = t. If the roof repeats, it is the
smaller outer roof angle and |C−G| = t.

If all three crossings repeat the base, each of the two middle
roof corners is linked along its X to the same smaller base slot
at the crossing above or below. Thus they also repeat, impossible.
The same reasoning applies to three repeated roofs. We must have

    |D−E| = |C−G| = t.

At every crossing exactly one corner is now the larger of its
own pair. Unequal X lengths force the two corners from below to
use the same X slot, and similarly from above. When the larger
base and larger roof use the same slot, the larger corners come
in pairs. When they use different slots, a bank with two bases
or two roofs also has an even number of larger corners, and its
opposite bank does too. If both banks are mixed each has one
larger corner. Thus no crossing works with unequal X lengths.

With equal X lengths use the [equal-leg identity](rail-low-monochrome.md).
For completeness put DE horizontally with the roof above, normalize
a to 1, write L for the X length and set

    D = π/2 + m + w,    E = π/2 + m − w,
    C = π/2 + t/2 − m − v,    G = π/2 + t/2 − m + v.

The vector from the C vertex to the G vertex in complex coordinates
is 1 + 2L sin(m) exp(iw) by subtracting the two X vectors. The
isosceles roof gives 2 cos(t/2) exp(i(w−v)) for the same vector,
since the first roof edge has direction D+C−π. Multiply by
exp(−iw) and take imaginary parts. This gives
sin w = 2 cos(t/2) sin v. Here |w| = |v| = t/2, so t = 2π/3.
But the two larger angles then sum to π+3t/2 = 2π, impossible.

**Small cells.** Suppose whole Y edges match and each cell has two
P tiles and q hexagons each having two Y chains of two edges, q ≥ 0
fixed. Assume each seam block has the same number of edges. Then
P permits a periodic tiling. Indeed the two banks of a cell have
6+4q edges altogether. Each has 3+2q edges, with exactly one base
and q+1 chains of two. Of the 2+2q interior vertices of a seam
block each bank presents q+1 tips. Since tips cannot coincide,
every interior vertex is a tip on one bank and a join on the other.
Consecutive tips must alternate banks. Thus one bank starts with
the base and the other ends with it, all remaining chains being
pairs of edges. On the two boundaries of a cell the bases belong
to different pentagons, so the two pentagons occupy its two ends.
Every cut now has the required crossings.

## Scope and next test

The multiplier and the role of fixed counts are compared in
[minimum block sizes](row-carry-size.md) and the existing
[literature record](../literature/two-convex-primary-boundary-2026-10-19.md).
The first argument requires a fixed geometric rule for the chord
rotations. Order of length labels alone need not supply one.
The second gives a finite necessary angular coincidence for the
remaining proportional case with fixed populations. None derives
an aligned stack from the two shapes. No claim concerns arbitrary
tilings when no such witness is available.

A direct next test is a pentagon with a hexagon having two two-edge
Y chains of the same length multiset, so that h = 0. Take
**four** pentagons and one hexagon per cell, with whole edges and
the same counts at every block. The two-pentagon case above is excluded.
Keep only
four-corner bends separated by 2nδ_Q as above. For each in-order
Y word, join the two banks in every possible division into single
edges and pairs, with opposite tips forbidden and the native angle
sum enforced at each join. Test whether any **pair** of consecutive
cells above and below can realize a surviving change of bend.
The charge argument targets a necessary witness of failure of
periodic repetition. Any passing local configuration would still
need global existence and exclusion of every periodic tiling.
