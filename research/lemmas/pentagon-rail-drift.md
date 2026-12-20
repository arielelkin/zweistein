# A single crossed equality moves pentagon pairs along the rows

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-drift.md). Analytic.
Use the [mixed row setting](pentagon-rail-exchange.md) with bases a,b
and roofs bc,ac respectively. Let A,B denote the species, and x_i,y_i
the lengths of their X sides incident with the c and non-c roof edges
respectively. Both hands are allowed. Assume neither singleton tiles.
We require just one whole-edge tiling respecting the X and Y groups.
There is no requirement that X matches preserve species.

**If x_B=y_A and the three values x_A,y_A,y_B are pairwise distinct,
then a periodic alternative exists.** Together with the linked
result this treats every case in this setting with at least three
distinct X lengths, exchanging species as necessary. This need not
be a disjoint palette from the Y lengths.

## Corner types and a short period

Use the [row limit](pentagon-two-rail.md). In species i write T_i
for the roof tip, C_i,G_i for the outside roof angles at c and at
the other edge respectively, and D_i,E_i for the base angles at x_i
and y_i. The same letters denote angle measures.

Consider the two equations

    T_A + C_B + D_B = 2π,     T_B + C_A + D_A = 2π.

If both hold, there is an abstract periodic gluing. Use alternating
rows of single species A and B. Group each row into pairs at the
same positions. The left tile of every pair has its roof up and
the right tile its roof down. Put x on the inside of both tiles
of each pair, y on the outside. On a seam with A below B the
three lengths are b,c,a in both banks of each pair. With B below
A they are a,c,b. The two interior stars are exactly the two
displayed equations. The star at a block end uses G_A,E_A,G_B,E_B,
summing to 2π by subtraction from the two pentagon sums.
Use the quotient by two tiles and two rows. Equivalently first
draw rectangles for the tiles with an extra roof vertex and the
internal separator of each pair ending at one third or two thirds
of the block width on the two banks, as dictated by the roof.
This specifies circular links and opposite edge traversals.
Replacing by the actual pentagons gives a compact oriented flat
surface. Its universal cover develops to the Euclidean plane,
with translations as deck transformations since any other direct
isometry has a fixed point. No particular metric is asserted.

## What happens if a short-period equation fails

On every c edge the two tips are opposite. Two A roofs cannot
meet there. At a tip the other A supplies C_A, whose x_A side
can meet only x_A. The b edge of the tip must face either the
B base or the b roof edge of an A, neither of which has x_A at
the relevant end (the other tip must be opposite). Also two B
roofs cannot meet along a. Otherwise one supplies G_B against
the other tip, and y_B must meet an x side at the outer c corner
of a third tile, impossible.

Thus every A roof meets B at c, and every B roof meets an A
base along a. In particular at the B tip of a mixed c contact,
the angle C_A forces D_A on the A base, proving the second
equation. Both species occur by uniform density. Assume therefore
that the first equation fails. At each A tip the b edge cannot
meet a B base since its X side would be x_B and the corner D_B,
giving that equation. Every b roof edge therefore faces a b
roof edge.

Counting in squares, every A needs one B on c and every B needs
one A base, so the two populations agree up to perimeter error.
The excess B-B matches at c and excess A-A base matches are of
perimeter order. Pass to a further row limit to remove them.
B bases always face B bases. The only other seam pattern is now

    a c b c a.

Indeed start at the middle b between two A roofs with opposite
tips. Each continues by c matched to a B roof with opposite tip,
then a matched to an A base. The ends are crossings, since a
tile ends there on each bank. This accounts for all roofs and
A bases. In each block one bank reads A base, A roof, B roof,
and the other reads B roof, A roof, A base. The two orders may
be exchanged. These are three tiles against three, and every
remaining seam piece is one B base against one B base.

## Motion of the two A tiles

Align integer indices across consecutive rows using these equal
block sizes. Every A in a row belongs to an A pair joined by x_A,
since the A base at the end of the block joins its A roof neighbor
at D_A. This pairing is intrinsic to the labeled row and the same
on either seam. For an A pair in positions k,k+1, the bank facing
up reads either base,roof or roof,base. In the first case its block
extends one position to the right, and the A pair in the row above
is at k+1,k+2. Its left member presents a roof down, its right member
a base down. Thus its upward reading is again base,roof. In the
second case the motion is one step left, with the same preservation.
The correspondence of pairs is bijective across rows, in order.
Hence every pair has the same velocity: two different velocities
would reverse their order far enough up or down.

Advance one row and one position in this common direction.
The shift preserves every A pair including its labeled placements,
since x_A is internal and the upward readings agree. All seam blocks
are then preserved, including the single B bases. The B tiles are
determined as well: each has a roof on one seam, in a three-tile
block fixing the order of its distinct a and c sides. Thus the
shift preserves the entire gluing. It is a nonzero translation by
the direct-isometry argument of the two-rail proof.

This leaves smaller X palettes with a crossed equality, repeated
Y labels and the problem of obtaining the required witness. No
claim is made for all pentagons.
