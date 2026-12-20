# A periodic alternative for three distinct sides on the banks of each pentagon

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-distinct.md). Analytic.
No priority claim.

**Theorem.** Select two nonconsecutive X sides on each of two
genuine convex pentagons. Suppose the remaining three Y lengths
are pairwise distinct **within each species**. If there is a
whole-edge plane tiling in which X meets X and Y meets Y, then
the two unmarked shapes allow a doubly periodic tiling. The two
triples need not be equal, and X lengths are unrestricted.
All hands are allowed. The selection constrains just the witness.
In particular the theorem applies whenever the X lengths are
disjoint from the Y lengths and a whole-edge witness exists.

As in [the row lemma](pentagon-two-rail.md) import the monohedral
classification only to assume neither tiles alone. Take the row
limit there. The proof of the stack up to the last sentence of
its Rows section applies unchanged. Use also its signed-turn
bound for an individual monochrome row. In particular no row
consists entirely of one species with its roofs pointing the
same way, as its base angles are not supplementary.

Write a and b for the bases of species A and B. The other two Y
sides of each tile form its roof. A contact of two roof edges
has tips at opposite ends by the star list. At any tip, the two
neighbors cannot both be roofs of its own species. Their outer
roof corners would, together with the tip, sum to 2π since that
species has distinct roof lengths, giving supplementary base
angles. Thus at least one of the two contacts at a tip changes
species. A roof cannot meet a base of its own species.

## No common roof length

Each species has a roof length missing on the other species,
including its base. This private side must meet its own kind, so
the other side must always meet the foreign base. Thus the roofs
are (c_A,b) and (c_B,a) with c_A and c_B private. The
[unmixed proof](pentagon-rail-swapped.md) applies verbatim with
the central c in each three-edge block replaced by the appropriate
c_i. Indeed all bases are used up to boundary error, each block
contains two opposite roofs of the same species and two bases of
the other, and each roof has its private edge on the inside. The
index and hand argument uses only those properties.

## One common roof length

Call the common length c and the other roof lengths d_A,d_B.
Use x_i and y_i for X side lengths next to c and d_i respectively,
and D_i,E_i for base corners in that order. Write C_i,T_i,G_i
for the roof corners from x_i to y_i.

If there is no mixed c contact, each non-c roof edge must meet a
foreign base, so d_A=b and d_B=a. Use the unmixed proof.
Otherwise inspect the two ends of any mixed c edge. At the tip
of i with j the other species, the star has one of the forms

* F, giving T_i+C_j+F_j=2π, where F_j is a base corner D_j
  or E_j. Necessarily d_i equals the base of j, and x_j=y_j
  if E_j is used.
* G, giving T_i+C_j+G_i=2π and y_i=x_j. Here two roofs of
  species i share d_i.

If both species admit F (possibly at different mixed c edges),
the [independent base choices](pentagon-rail-equal.md) give the
period. If both admit G, use the [second roof cell](pentagon-rail-roof.md).
It does not require either d_i to equal the other base: on the
roof seam each d_i meets itself, and the bases meet their own
species on a separate seam. These observations refer to choices
occurring at the indicated tips.

Otherwise exchange species if needed. At every mixed c contact
the A tip has G and the B tip has F, with d_B=a. If the B tip
ever uses D_A, the [first roof cell](pentagon-rail-roof.md) works.
It only requires d_B=a, not d_A=b: the middle d_A meets itself
and the single b bases meet each other. In the remaining case
every B tip at a mixed c uses E_A. There are no B-B roof contacts
on a, since they would require mixed c neighbors by the tip
restriction and give G for B. Every mixed c belongs to the block
a,c,d_A,c,a. If d_A=b, the [five-edge argument](pentagon-rail-equal.md)
applies. If d_A differs from b, no A-A c contact is possible, since
its d_A would have to meet a foreign base. On the bank presenting
A base, A roof, B roof of the five-edge block, the first two tiles
both have x on the left by the E_A choice. Across the row the
first tile presents an A roof with c on the left and is followed
by an A base. It cannot be in a five-edge block because that would
require a B roof immediately on the right, and cannot be in a
same-species c pair either. This exhausts the case.

## Two common roof lengths

Write them as c,d. Neither base is a roof length. A seam with
one roof is entirely roofs: across an edge the tips have to be
opposite, so the two neighboring edges also belong to roofs.
Such seams alternate with entirely base seams. On each roof seam
the edge lengths alternate and the tips alternate banks.

If at some length, say d, there are both an A-A and a B-B match,
the adjacent c neighbors must be mixed by the tip restriction.
Thus both G equations and length equalities hold. Again the second
roof cell works, using d for both non-c edges.

Assume otherwise. In squares with F_A,F_B tile centroids the
difference between A-A and B-B matches at either roof length is
(F_A−F_B)/2 up to O(R) for side R. This follows by counting
incidences at that length. Along a subsequence take limiting counts
per unit area. If the difference has limit zero, all same-species
roof matches have density zero by the assumption. Remove them in
a further limit. Then alternating tips have alternating species,
making each bank monochrome with all roofs facing one way,
impossible. Otherwise rename the species so A-A occurs at both
lengths with positive limiting density. There are no B-B matches
at either length anywhere in the row tiling.

Read the species sequence of tips along a roof seam. No adjacent
B's occur, and runs of A have at most two terms by the tip
restriction. At a double A joined on d we have
T_A+C_B+G_A=2π. An isolated A anywhere would give
T_A+C_B+G_B=2π, hence G_A=G_B. But a double A joined on c gives
T_A+C_A+G_B=2π, then making the A base angles supplementary.
Therefore every roof seam repeats A,A,B in tip order. Each bank
takes every second tip and has its directed roof lengths fixed
in order because seam lengths alternate. Every row thus repeats
after three positions, including hand, and every seam gluing is
preserved by this simultaneous shift (six edges on a roof seam,
three on a base seam). As in the row lemma, this gives a nonzero
translation and hence a doubly periodic alternative.

This proof leaves repeated Y lengths within either polygon, missing
X/Y separations, and essential partial contacts open. It gives no
new particular pair of metrics.
