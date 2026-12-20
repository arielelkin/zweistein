# Seven distinct lengths over two pentagons

19 December 2026. [Independently reviewed](../reviews/pentagons-seven-lengths.md).

**Theorem.** Two genuine convex pentagons admitting a whole-edge
plane tiling have a doubly periodic alternative whenever there are
at least seven distinct numerical lengths among their ten sides.
There is no independence hypothesis and reflection is allowed.
Use the [palette census and four-private theorem](pentagon-rail-palette.md)
and assume neither singleton tiles as there. This includes the same
dependency on the monohedral classification. The census leaves exactly
thirteen word pairs, one pentagon P always having word 00123.
The thirteen cases below use neither sampling nor solver tests.

## Ten row cases

Select X at 1 and 3 of P, leaving base 2 and roof 00. The table
gives X, base and roof for the other pentagon Q. The letters in
the X and roof columns are unordered. X and Y length groups are
disjoint in every row of the table.

| Q | X | Base | Roof | Test |
| --- | --- | --- | --- | --- |
| 00456 | 46 | 5 | 00 | frequency |
| 04056 | 45 | 0 | 60 | frequency |
| 04556 | 64 | 0 | 55 | frequency |
| 24256 | 45 | 2 | 62 | frequency |
| 24556 | 64 | 2 | 55 | frequency |
| 14256 | 51 | 6 | 42 | isolation |
| 14456 | 51 | 6 | 44 | isolation |
| 14546 | 15 | 4 | 46 | isolation |
| 14564 | 15 | 4 | 64 | isolation |
| 04156 | 16 | 5 | 04 | straight lines |

In the frequency cases X matches preserve species. The frequency
argument of [the row theorem](pentagon-two-rail.md) applies before
assuming three distinct Y lengths. It forces identical multisets
of three Y lengths, which fails in each case.

In the isolation cases neither roof edge of P appears on Q or on
the P base, so the [isolated roof proof](zigzag-transducer.md)
applies. Indeed every contact of a P roof edge continues with a
P roof edge across the other end, since tips are opposed. A seam
of P roofs gives a monochrome row with roofs pointing one way,
contrary to the signed turn estimate unless the base angles are
supplementary, a periodic singleton.

In the last case no base can face a roof. As in isolation, each
roof seam is entirely roofs. Base seams and roof seams alternate.
Across a base seam, species are identical at each position. The
species sequence cannot be constant by the same signed turn test.
At a change of species the joining X is length 1, fixed on both
banks. Within each species the two X lengths differ, so this
determines each tile's left and right X lengths along the entire
row, identically in both banks. Therefore at every joint the sums
of angles on the two banks agree. Each is π. Every base seam is a
complete straight line. Two such disjoint seams bound a tiled strip,
giving a [periodic alternative](unrestricted-one-to-two-periods.md).

## Three cases by trivalent counts

Use the graph with length names as vertices and indexed corners
as edges. A trivalent star gives a closed walk of length three.
For each remaining pair mark one indexed corner per species as
follows. Every trivalent star uses a mark. Indeed after removing
the two marks the graph has no loops or triangles.

| Q | P mark | Q mark |
| --- | --- | --- |
| 04456 | 00 | 44 |
| 14556 | 00 | 55 |
| 13456 | 00 | 13 |

In a square with F tiles counted by centroid the number of triples
equals F plus the sum of valence minus four at vertices of degree
above four, up to perimeter error. This follows by the same angle
and corner counts as in the census. Hence the number of high
valence vertices, of triples with extra marks, and of marks outside
triples is of perimeter order. Pass to a whole-edge limit avoiding
all three defects. Every triple now contains one mark and every
other vertex is a quadruple with no mark.

In each of the first two cases call the marked Q angle T. Its
two incident sides have one length private to Q. Let C,G be the
two flanking angles. Every T has to meet two C or two G angles,
since the other ends of its incident rays at the vertex must
agree on the third ray's length, and the two outside lengths
differ. The Q copies supply one of each T,C,G, so both types of
triple occur by counting with boundary errors and uniform density.
Thus T+2C=T+2G=2π, making the two remaining consecutive Q angles
supplementary, impossible.

For 13456 neither 45 nor 56 can occur in a triple: each edge lies
in no triangle of the name graph and neither endpoint has a loop.
In the graph without marks the path 3,4,5,6,1 has its three internal
vertices of degree two. A closed four-step walk containing 45 or
56 therefore just retraces one or two consecutive edges of this
path. Indeed it cannot traverse the entire path and return, and
from 45 or 56 one needs at least two further distinct edges to
go beyond the path. Doubling a pair of adjacent corners would
make them supplementary. Thus both 45 and 56 occur quadrupled,
so both are right angles, again impossible.

These cases complete the stated census. No assertion here excludes
fewer distinct lengths or essential partial contacts.
