# Changing seam parity and an obstruction at a mixed roof

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-distinct.md). Analytic.
Use the [mixed row setting](pentagon-rail-exchange.md) with the
[angle notation](pentagon-rail-drift.md). In particular A and B have
distinct bases a,b and roofs bc,ac respectively, with a,b,c distinct.
Assume neither singleton tiles. Work in a whole-edge witness with X
against X and Y against Y, after taking the [row limit](pentagon-two-rail.md).
The X edge adjoining c is called x, the other y, even when their lengths
are equal. Base corners D,E meet x,y respectively. The roof corners are
C at x, T at the tip and G at y. There are two separate assertions.

## Independent choices of base angles

Suppose for each species j, with i the other species, a corner
F_j in {D_j,E_j} satisfies

    T_i + C_j + F_j = 2π.

Require x_j = y_j only in species choosing E_j. Then a periodic
alternative exists. In particular this covers every choice of the
two angles when the four X lengths agree.

Use alternating monochrome rows. At even integer positions point
roofs up and at odd positions point roofs down. On each seam pair
consecutive positions along the entire row, with the same pairing on
both banks. Choose the pairing on one seam arbitrarily. Across a row
of species j change the pairing parity if F_j = E_j (meaning the
chosen corner is the one at y), and retain it otherwise. This gives
period dividing four in the row index.

Each tile places x toward its partner on its roof seam. On the other
seam the base therefore presents F_j toward the partner. X matches
within a row hold since either the pairings agree, giving x against
x and y against y, or x_j = y_j. The pair on a seam with A below B
reads b,c,a on both banks if the first tile points up, and the reverse
otherwise. With B below A exchange a and b. The two interior stars are
the displayed equations, and each crossing between pairs uses G and
the unused base corner of each species. The sum is 2π by subtraction
from the two pentagon sums.

As in [the fixed parity construction](pentagon-rail-drift.md), take the
quotient by two positions and four rows. To see the topology, draw each
pair on a seam in a two-unit interval with its three segments equal.
Within a row join corresponding tile boundaries on the two seams by
straight segments. The endpoints have the same strict order, so the
segments are disjoint. This gives a torus cellulation. Using the actual
pentagons now gives a flat torus by the lengths and stars, so its plane
cover gives the required periodic tiling.

## Mixed c contacts with only one kind of outer roof contact

Here X lengths are arbitrary. Suppose no two B roofs face each other
on a. Suppose also that on a mixed c contact the B tip always meets
the E corner of an A base along a. Then **if two A roofs face each
other on b, a periodic alternative exists**.

At a b contact of two A roofs the tips are opposite. At either
tip the c neighbor must be B, since T_A+C_A+G_A = 2π would give
supplementary base angles and a periodic singleton. Thus the hypotheses
force a block a,c,b,c,a, ending at crossings on both banks. If any mixed
c contact has the A tip facing a B base on b, we have both equations of
the preceding construction. Indeed every actual base corner E_j at
such a tip meets C_j across X, forcing x_j = y_j as required.

We may thus assume every mixed c lies in one of these five-edge blocks.
Other possible blocks are a single base-base contact and triples around
a same-species c contact. In the latter the two non-c edges face bases,
since two roofs meeting on a non-c edge would have mixed c neighbors.
These possibilities partition each seam. All block ends are crossings
and there are no internal crossings.

Write L or R according as x is at the left or right, and + or − for roof
or base presented to the seam under discussion. For a five-edge block
choose the bank reading

    L_A−   L_A+   L_B+

from left to right. The other bank reads R_B+ R_A+ R_A−. The two A
tiles on the chosen bank have the indicated x positions because the
base uses E at the tip, and the roof uses c on the left.

On the opposite seam of the same row the chosen bank now reads

    L_A+   L_A−   L_B−.

The first A roof cannot belong to a five-edge block, which would
require a B roof immediately on its right. Thus it belongs to a triple
around an A-A c contact. On this bank the triple must consist of a B
base on the left and this A roof on the right, since c is internal.
So on the original seam the preceding block ends in a B roof on
our bank. It cannot itself be a five-edge block. Indeed both ends
of a five-edge block have G_B and D_A across the banks, and

    G_B + D_A = 2π − D_B − E_B

by subtracting T_A+C_B+G_A = T_B+C_A+E_A = 2π from the two
pentagon sums. Two such ends together would force supplementary
B base angles.

The preceding block must therefore be a triple around a B-B c
contact. At each B tip its A base presents D_A, since presenting
E_A would give C_B=C_A by comparison with the mixed B tip,
and then supplementary A base angles by the mixed A tip.
So the two consecutive blocks on our original bank read

    R_A−   L_B+   |   L_A−   L_A+   L_B+.

On the opposite seam we therefore have

    R_A+   L_B−   L_A+   L_A−   L_B−.

The B base is already in the triple with the A roof to its right.
But the first A roof has c on its right and therefore needs another
tile in its block immediately on its right. This contradicts the
block partition and proves the assertion.

The argument leaves mixed contacts using D_A or two kinds of
outer roof contact to separate arguments. Neither conclusion removes
the hypothesis of a row witness.
