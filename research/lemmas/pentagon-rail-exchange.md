# Changing species within a pentagon row

19 December 2026. [Independently reviewed](../reviews/zigzag-transducer.md). No novelty claim.
Use two genuine pentagons with a whole-edge witness as in
[two nonadjacent contacts](pentagon-two-rail.md), but **allow the
X matches to change species**. Assume neither singleton tiles.
Both hands are allowed. Each pentagon has two nonadjacent X edges.
The other three Y edges consist of a base and a two-edge roof.
Contacts are X to X and Y to Y in the witness alone.

Suppose the Y lengths of both species are the same three distinct
numbers and the bases differ. Denote the species by A,B, their bases
by a,b and the remaining length by c. Let x_i be the length of the
X side next to the c roof edge of species i, and y_i the other X
length. **If x_A differs from y_B and x_B differs from y_A, there
is a periodic alternative.** This includes, for instance, x_A=x_B
and y_A=y_B with the two lengths different.

Use the limit and strip construction of the linked proof up to the
conclusion that the rows exist, which does not use any restriction
on changes of species. At every c contact the two tips of the roofs
are at opposite ends by the star list. Suppose two non-c roof edges
match. They must be from the same species i, since A uses b and B
uses a. Their tips are opposite for the same reason. At one tip
consider the neighbor j across c. This neighbor contributes its
outer c corner, the other i contributes its outer non-c corner, and
the two meet across X. If j=i, the three roof angles of i sum to 2π,
so the two base angles sum to π, a periodic singleton. If j differs
from i then x_j=y_i, excluded by hypothesis.

Thus every non-c roof edge meets a base. There is one of each per
tile. Up to boundary errors this uses all bases. Passing to another
limit as before removes the remaining base-base contacts. Each seam
now consists of triples of edges around c. Each c belongs to two
roofs with opposite tips. The two adjoining edges are each non-c
roof edges facing bases. This accounts for every edge once. Each
block uses two tiles on each bank, aligned at block ends. The roof
orientations (up or down) agree position for position in the two
rows, exactly as in the two-rail proof. In each position the species
are complementary, since the non-c roof side matches only the other
species' base. These assertions also hold when the two roof species
in the block coincide.

Index all rows by aligned block positions as before. Both the bit
sequence and the species sequence thus repeat after two rows.
If only one pairing parity occurs, the c position is forced on each
tile by its roof block and the full tiling repeats after two rows.

If both parities occur, the up/down sequence alternates everywhere.
If the species sequence is constant along each row, apply the
two-rail proof to this limit. Otherwise take a change of species
at adjacent indices. In each row the X contact between these
indices must have identical roles x,x or y,y by the hypothesis.
On a block interior contact the roof tile always uses x, so the
other must have the same x length. Indeed this change of species
is interior on some seam, forcing x_A=x_B. The hypothesis now
implies each x differs from both y lengths. At the change position,
one tile points up and one down. They both use their x sides there
if and only if both incident seam pairings take this position as
internal. They both use y sides there if and only if both incident
seam pairings take it as external. Since mixed roles cannot meet,
the two seam parities agree in every row, a contradiction.

The period of the indexed tiling gives a translation as in the
linked proof. The result imposes no extra matching rules on the
periodic alternative and gives no conclusion when the crossed
length equalities occur.
