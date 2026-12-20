# Independent review of the pentagon row theorem with distinct Y lengths

19 December 2026. **Verdict — valid** for the [theorem](../lemmas/pentagon-rail-distinct.md)
and all three supporting arguments reviewed below.

## Claim and assumptions

Take two genuine convex pentagons. Select two nonconsecutive edges X
in each. The remaining Y edges have distinct lengths within each
pentagon. A whole-edge plane witness respects X against X and Y
against Y. The unmarked pair then permits a doubly periodic tiling.
The witness may mix species across X, the two length triples may
differ, X lengths may coincide with Y lengths, and both hands are
allowed. No condition is imposed on all tilings.

I used the [imported monohedral classification](../lemmas/pentagrid-pentagon-monohedral-filter.md)
only when one species can tile alone. In the other case neither
species can disappear in a limit, and supplementary base angles
are excluded by the [half-turn construction](../lemmas/pentagrid-pentagon-angular-reduction.md).
I checked the use of the [earlier row argument](../lemmas/pentagon-two-rail.md)
against the loss of monochrome rows. The excess Y-ray count, the
formal angles at tips and other corners, and the strip construction
use only the two nonconsecutive X edges and the witness matching.
The signed-turn estimate is invoked only on a row of one species.
On such a row with every roof on one bank the directed X turns
have a common nonzero value up to the fixed sign convention, so
the sublinear bound rules it out.

In the resulting star list two roof tips cannot coincide. At a tip
of i, if both adjoining edges meet i, the two neighbors contribute
the two different outer roof corners of i, since its Y lengths are
distinct. The roof angles then sum to 2π, impossible. This test
depends on distinct lengths within the species, even if some
angles or X lengths agree.

## Unmixed centers and independent pairings

I checked [the unmixed argument](../lemmas/pentagon-rail-swapped.md)
also with two different central lengths. With disjoint roof palettes
at most one roof edge per species can meet the foreign base. The
other has to face itself, forcing the first to meet that base at
every occurrence. The same conclusion holds when just c is common
and never mixed. The balance of one noncentral roof edge and one
base per tile bounds base-base contacts by O(R) in side-R squares.
Even infinitely many exceptional contacts can be removed in a
limit. For each fixed disk radius the forbidden neighborhoods have
area O(R), and diagonal extraction on growing clean disks preserves
all local restrictions by whole-edge matching and packing.

For roofs of species i and bases of j the two banks of a block are

    (d_i c_i) (d_i)
    (d_i) (c_i d_i)

or their reversals, with d_i the base of j. Thus the aligned positions
preserve roof direction and exchange species across a seam, and
within a pair both values change. Two distinct pairing parities
anywhere imply alternation of both values in every row, even if
the seam parities are themselves irregular. A single pairing parity
gives repetition after two rows. In either case the inside c_i on
the roof seam fixes the hand. This rules out extra choices even
when x and y coincide.

At a mixed c with precisely one common roof length, the other edge
at the tip of i faces either a j base or the same roof edge of i.
The outer c corner of j presents x_j against that tile across X.
This gives exactly the F and G alternatives in the theorem.
The sets of actual alternatives for A and B are nonempty. If
disjoint they must be opposite singletons. Otherwise a shared
alternative suffices even when seen in two different places.

I checked the F construction of [the parity lemma](../lemmas/pentagon-rail-equal.md)
with independent D and E choices. Each tile points x toward its
roof partner. Its base partner is on the other side exactly when
that row changes parity, which selects E and requires x=y. With
no parity change each X join is x against x or y against y. Two
successive repeats of the A,B rows restore either starting parity.
Within a pair the stars use the chosen base corners, leaving G
and the unused base corner of each species at a crossing. Their
sum is 6π minus the two prescribed 2π triples.

## Checks of the two flat cells

I tested [both cells](../lemmas/pentagon-rail-roof.md) with the
weaker length assumptions used in the theorem. In the first,
d_B=a suffices. Traversing the lower bank and then comparing the
shifted upper bank gives

    (a) (c d_A) (c a) (b)
    (a c) (d_A c) (a) (b).

The four successive internal triples have tips B,A,A,B. The B tips
use C_A and D_A, the A tips use C_B and G_A. At both remaining
vertices the four corners are D_B,E_B,G_B,E_A. The X joins use
x_A, y_A=x_B, y_B, x_B=y_A in order. This never requires d_A=b.

In the second cell both d_i can be independent of the bases and
can also coincide with each other. The lower roof bank repeats
(c d_A)(c d_B). Above it the pairs start one edge later, giving
(d_A c)(d_B c). Each d_i pairs two i roofs with opposite tips.
Both ends give T_i+C_j+G_i and the X equality y_i=x_j. At base
seams the opposed x ends supply all four base corners per star.
Both cells give 2π at crossings by subtraction from 6π.

I checked the quotient topology separately because the second
cell has four roof intervals but only two base intervals per period.
Normalize each seam period to width one in the topological drawing,
subdividing equally within each seam. Tile breaks on successive
seams correspond in strict order, with the indicated cyclic offset.
Their increasing lifts can be joined without crossings. Each strip
quotient is an annulus and closing the rows with the specified
shift gives a torus. This also works for the independent pairings.
The actual metrics agree on every glued side and all links are
circles with total angle 2π. Compactness gives completeness, so
the simply connected flat cover is the Euclidean plane. The free
orientation-preserving deck group consists of translations and
compact quotient requires two independent periods.

## Attempt to escape the five-edge obstruction

In the outstanding case A tips use G and B tips use E_A at mixed c.
A B-B roof match at a would require mixed c neighbors at its tips,
contradicting the B choice. At an A-A match at d_A both c neighbors
must be B. This forces the five edges a,c,d_A,c,a. One bank reads
A base, A roof, B roof, all with x on the left. The other bank reads
the reverse roles with x on the right. Across the first row the
initial A roof with c on the left has an A base to its right, so it
cannot occupy the middle of another such block. If d_A differs from
b, an A-A c contact is impossible too, giving the contradiction.

For d_A=b I also checked the second assertion of the parity lemma.
If any mixed c uses a B base at the A tip, both F choices exist.
Otherwise its five-edge blocks, same-species c triples and single
base-base contacts exhaust the seam. The initial A roof across the
row must finish an A-A triple with a B base to its left. Back on the
original seam the preceding block therefore ends in a B roof.
Two consecutive five-edge blocks would require 2(G_B+D_A)=2π,
whereas the two tip equations give G_B+D_A=2π−D_B−E_B.
This would make the B base angles supplementary. So the preceding
block is a B-B triple. Using E_A there would imply C_B=C_A by the
mixed B equation, making the A base angles supplementary by the
mixed A equation. Thus its A base has x on the right. Across the
row this produces an A roof with c on the right, followed by the B
base already committed to the next triple. A right-facing c on an
A roof is internal to its own block, so the two blocks would overlap.
This checks the obstruction for both orientations by exchanging banks.

## Two common lengths and global repetition

I tried allowing different same-species matches on sparse seams.
Every roof seam has alternating lengths and alternating tip banks
because bases cannot meet roofs here. If both same-species matches
occur at one length, each forces mixed neighbors at the other
length, supplying both G equations for the second cell. Otherwise,
for each length separately, at most one same-species count is nonzero.
Counting contacts by edge midpoint gives

    2 N_AA + N_AB = F_A + O(R)
    2 N_BB + N_AB = F_B + O(R).

The discrepancy comes only from the bounded-width boundary collar.
Along a subsequence with zero limiting population difference per
area, same-species contacts at both lengths have count o(R²).
The same disk argument removes them. Alternating tip species and
banks then make each row monochrome with all roofs pointing the
same way, excluded above. With a positive limiting difference for
A, both lengths admit A-A matches and neither admits B-B anywhere.

Consequently A runs have length one or two and B runs have length
one. An isolated A forces T_A+C_B+G_B=2π. Comparing to doubles
on d gives G_A=G_B, and doubles on c then force the three A roof
angles to sum to 2π. Thus all runs of A have length two. Each
bank takes every second tip of the repeated A,A,B word. Advancing
three tiles on each row preserves hands because it advances six
alternating edges on the roof seam. On base seams each tile uses
one edge, so any phase offset between the banks is preserved too.

Here and in the unmixed argument the index shift preserves ordered
edge endpoints and hands. The direct isometries on neighboring
tiles agree on two points and hence globally. The orbit is infinite
and cannot be bounded by packing, excluding rotations. The resulting
translation suffices by the [one-period theorem](../lemmas/unrestricted-one-to-two-periods.md).

## Defects, repairs and limits

No mathematical defect or proof repair was necessary. The review
uses the cited monohedral classification as an external theorem.
I did not replay its classification search. No new computation or
particular metric witness enters this review. The result leaves
open repeated Y lengths within either species and tileable pairs
without such a whole-edge witness. It does not settle the
unrestricted two-polygon problem.
