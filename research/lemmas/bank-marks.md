# Partial contacts with aligned pentagon indices

19 December 2026. [Independently reviewed](../reviews/bank-marks.md). Analytic.
No priority claim or particular geometric example.

## Statement

Give two genuine convex pentagons side indices 0 through 4 modulo five
in cyclic order, choosing origin and sense independently. Use all ten
length slots with repetitions allowed in the following hypotheses.

* Equal lengths have equal indices. The converse is unnecessary.
* No length is a sum of two or three lengths.
* In every equality of two sums of two lengths the index multisets
  on the two sides agree.

If the pair tiles the plane it admits a doubly periodic tiling. There
are no contact or hand restrictions and no requirement to use both
species. In particular these hypotheses apply when the shared lengths
can be aligned in the same slots and all length equalities through
**four combined entries** are permutations. The result complements
[the whole-edge theorem](pentagons-distinct-whole.md) and
[the earlier finite reductions](pentagon-five-distinct-overlaps.md).
It does not cover every pair of five-cycles with common labels.

When lengths are distinct within each pentagon, the first hypothesis
alone is equivalent to triangle-freeness of the graph on lengths
with edges for consecutive sides. Aligned indices map this graph to
the five-cycle. Conversely if any two shared lengths have different
cyclic distances, one word makes them neighbors while the other gives
a two-step path, a triangle. Thus all shared distances agree. Align
any two shared slots by a dihedral symmetry and the remaining shared
slots agree automatically, since distances to two distinct slots
determine a vertex of the five-cycle. With fewer than two shared slots
alignment is immediate.

Write corner i for the one between sides i and i+1. If consecutive
angles in either shape are supplementary, take the
[periodic singleton](pentagrid-pentagon-angular-reduction.md)
from two copies joined by half-turn at their intervening side.
Henceforth exclude this case.

## Equality in the vertex count

Use a square of side R, counting tiles by centroid and vertices by
location. All counts in this paragraph allow O(R) errors from any
fixed-width collar by area and packing. Let N count tiles, H the
vertices on a side interior (T's), F the other vertices, and F3 those
among F having three native corners. Write k for the number of native
corners. Then

    2F + H = 3N,    Σ k = 5N,    3F + 2H ≤ 5N,
    4F − F3 + 2H ≤ 5N.

Thus H ≤ N ≤ F3. Compare indices on the rays between consecutive
native corners, omitting the straight boundary rays at a T. A full
triple requires at least one unequal comparison since the five-cycle
has no closed walk of length three. Write M for all unequal comparisons.

Use [straight blocks](block-sign-variation.md), splitting a straight
boundary run at every simultaneous breakpoint of the two banks of
native sides. Interior breakpoints are T's and every T is interior to
exactly one block. An unequal comparison is an end of a block which
cannot have just one side per bank. Any such nontrivial block has at
least two interior T's by the exclusion of one against two. Each end
can therefore claim the nearest interior T, without repetition.
This is a bounded-distance assignment even on unbounded blocks. Hence

    N ≤ F3 ≤ M ≤ H ≤ N

up to O(R). All the nonnegative slacks have size O(R). In particular
only O(R) vertices have more than the minimum valence, a full triple
with more than one inequality, an unequal T spoke, or an unclaimed
interior T. Every nontrivial block with at least three interior T's,
including unbounded ones, has an unclaimed T within bounded distance
of each of its points. Indeed only the first T at each finite end can
be claimed and the gaps are at most the maximum diameter. A two-T
block with a missing claim also has bounded size.

Take arbitrarily large disks away from these defects by the area
estimate on their fixed-radius neighborhoods. Every block there is
a whole match or a two-against-two block with unequal indices at
both ends, since one against three is excluded. Thus the lists of
indices read u,v and v,u with u different from v. Call this a swap.
Pass to a tiling with these properties everywhere. To justify the
limit, the relative frames of tiles sharing positive contacts on
the clean disks have only finitely many choices by the two lists
of at most two sides and prefix subtraction. After anchoring one
tile, each fixed smaller disk has boundedly many tiles by packing,
reachable across sides inside a slightly larger disk by paths
avoiding vertices. Stabilize the exact indexed patches by diagonal
extraction. The resulting tiling has only full triples with one
unequal comparison and T's with two native corners and a whole spoke.
Every swap joins two full triples.

## The order of the corners

At the middle T of either bank in a swap, its two bank indices u,v
are distinct neighbors of the spoke index. Thus u,v are two steps
apart around the five-cycle. The two native corners run through
consecutive steps in a common sense. At the full triple the three
native corners trace a three-step walk between u,v via the two
matched rays. Such a walk must also have one sense throughout since
a reversal gives displacement one. Consequently all tiles have one
common hand relative to the chosen cyclic words. Indeed the native
corners at each star agree in hand, and along a swap the two banks
connect at each end and along each bank via its T. This transmits
the conclusion across every positive contact. Reflect globally if
needed to make all boundary orders increasing counterclockwise.

At each triple there is a central tile incident to the two whole
matches. If its corner is j, the three corners in index order are

    j−1, j, j+1.

Call their species in this order a word L,M,R. Call the flanks left
and right in this index convention. The left contact has index j
and the right j+1. The swap sides are j−1 on L and j+2 on R. At
the opposite end of the swap the central index is the same j, since
it is uniquely determined by the unordered pair of swap indices.
Writing primes at that end, one bank joins L to R' and the other
L' to R. Its two T's use corners j−2 on the left tiles and j+2
on the right tiles with spoke j−2. Here and below a T of index j
means this pair of corner indices, distinct from the spoke index.
Each T pairs **different** species by nonsupplementarity. Thus

    L' = opposite(R),    R' = opposite(L).

Every swap side pairs an outer triple corner with a T corner. Every
noncentral corner lies on exactly one such side. Thus each tile has
an odd positive number of central corners. There are N+O(R) central
corners on N tiles by the count already proved. Take a further clean
disk limit so every tile has exactly one. This argument requires
neither species to have a prescribed density.

A tile centered at j now has swap sides j−1 and j+2, since those
are the unique disjoint pairs covering the other four corners.
Its whole sides are j,j+1 touching the center (call these C) and
j−2 opposite it (call this D). A C-C match has both endpoints
full, with the two centers at opposite endpoints and of the same
index. A C-D match has one full endpoint and one T, so is mixed
in species. A D-D match has two T's and is mixed. These facts
follow because each whole ray of a triple has exactly one central
tile there. In particular each tile has at least one C-C match.
Otherwise both its corners adjacent to its center are T corners,
making both D endpoints outer triple corners, which no mate can
accommodate.

## Realizing a finite gluing

All the constructions below glue oriented pentagonal faces. Match
whole sides in opposite boundary directions. For swaps pair full
triples of equal central index. Join the path of sides from L to R'
to the path from L' to R reversing boundary orientation. In doing
this the two sides in each path are already joined at a T along
their common spoke. Traversed from one full triple to the other,
one bank uses j−1 then j+2 and the other j+2 then j−1. It suffices
to have equal total lengths, with no equality needed between the
individual sides across the seam. Subdivide at the interior breaks
of both banks. If they coincide the two half-fans fit together.
Otherwise each half-fan faces a side interior.

We check the whole matches, the two T pairings for each swap,
the equal totals and the full angle sums in each case. This gives
circle links, consisting of the indicated three native sectors at
each triple, and two half-turns at each internal break. All side
segments are used once. Any component is a compact oriented flat
surface. Its Euclidean universal cover develops to a lattice tiling
by the [usual development argument](three-angle-whole.md).

### Equal outer species

A monochrome triple would have three consecutive angles summing to
a full turn, excluded. Hence if both outer species agree we have
ABA and at the opposite end BAB, naming the species A,B. Their
two C flanks are mixed in the witness and the spoke D is mixed.

Take one tile of each species centered at j. Match all three whole
sides between them. The two triples have exactly these words. The
two remaining paths join opposite species at D in the two orders,
as in the witnessed swap, so both half sums and the equality of
bank totals hold. Glue this swap.

### A D-D match

Now suppose every triple has unequal outer species. If some D-D
match occurs, its two tiles have the same central index j. Its two
ends witness both orders of the mixed T of index j. Hence the four
angles of both species at j−2,j+2 sum to a full turn. The six other
angles sum to two full turns. Thus any witnessed triple at j gives
also the complementary triple obtained by exchanging species.

Choose a triple centered at one of these two tiles. Its two C
neighbors are the same species as its center on one flank and
opposite on the other. The mixed flank and D have shared lengths.
Use four faces indexed by two bits, the first their species and
the second a copy index. Center them all at j. On the same-species
flank pair by toggling the copy bit, on the mixed flank and D by
toggling the species bit. Thus every triple is the chosen one or
its complement. Pair the triples into swaps by toggling the copy
bit. In each pair the left species is constant and the right
species constant, so the two bank totals agree. The D mate of the
left tile of each triple is the right tile of its paired triple,
since the two flank toggles differ by toggling both bits. This
uses exactly the two witnessed orders of the T angle equation.

### Only C-D mates on the opposite sides

Every tile now has one T and one outer triple corner at D. The two
swap sides therefore leave one outer and one T beside the central
corner, so exactly one C-C match and one C-D match. C-D is mixed,
so C-C is monochrome by the unequal outer species assumption.

Choose a center A, renumber it 0 and reverse all cyclic words and
the plane if needed so its right contact is C-D. The triple has
word AAB. Across side 1 sits a B tile centered at 3 since that
side is its D. Its corner 1 is outer and corner 0 a T. Therefore
its corner 4 is outer and 2 a T by pairing along its swap sides
0 and 2. At center 3 its right contact is C-C and its left C-D,
so its triple has word ABB. The C-D contacts at sides 1 and 3
give shared lengths and the half sums at A1,B0 and A3,B2,
respectively, using species followed by corner index.

Use faces A_i,B_i for i=0,1. Pair the A faces on side 0, the
B faces on side 4 and A_i with B_i on both 1 and 3. The triples
centered at A_i and B_i in order are

    (A_{1−i}, A_i, B_i)     and     (A_i, B_i, B_{1−i}).

Pair triples of each kind by toggling i. At center 0 the paths
use A side 4 and B side 2 joined on spoke 3 with equal copy
indices. At center 3 they use A side 2 and B side 0 joined on
spoke 1 with equal copy indices. Thus each pair of paths agrees
in total length, all half and full sums were witnessed, and the
construction uses every side. This finishes the proof.

## Scope

The proof depends on the absence of a triangle in the common
index cycle and the swap conclusion from the short length tests.
With three-term relations a mismatch can cost less than one T.
With additional four-term relations there can be other two-T
blocks. Without aligned indices a matched triple can occur. None
of those cases follows by this count alone.
