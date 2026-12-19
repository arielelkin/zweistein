# High-rank pentagon and a partner with at least seven sides

18 December 2026. **Proved internally, awaiting independent hostile
review.** Suppose a rank-five pentagon A and an n-gon B of length
rank at least five have joint rational length rank eight. Assume neither
tiles alone. In unrestricted plane tilings by the two shapes,

* n ≥ 8 is impossible,
* n = 7 implies a doubly periodic alternative.

These are implications, without an existence assertion for any metric.
No strict obtuseness hypothesis. Use the [winding result](winding-and-blocks.md)
to choose a tiling with fixed hands, full triples, two-corner T's and
bounded blocks. Orient both prototypes in those hands. The argument
below works for any such tiling under the rank and singleton assumptions.

## Counts

Use A,B also for numbers of tiles in a square of side R. All counts
are up to O(R) errors, by packing and the uniform block bound. Both
species have positive lower quadratic counts by singleton exclusion.
Counting corners and angles gives full and T counts

    F = A + (n−4)B,     H = A + (6−n)B.

Each unequal comparison between two native corners is a mismatched
block end. If M counts these comparisons and L the blocks with just
one internal T, then M ≤ H + L, since all other mismatched blocks
have at least two internal T's. The total number of native sides
outside whole-side matches is H + M, counting sides on both banks
(two more sides than internal T's per mismatched block).

Let s count B slots having lengths of A, with multiplicity. Distinguish
three B slots independent modulo the A span. Thus s ≤ n−3.
Every one-T block uses at least one B slot outside these three and the
s shared slots, because otherwise its one-against-two length relation
would involve only eight independent lengths. Positivity forbids
cancellation of the sole length on one bank with a length on the other.
Consequently at most 2H sides of A are outside whole-side matches,
after subtracting at least L such sides of B.

As in [the pentagon count](coherent-pentagon-pair.md), at most two
sides of each A can match a whole side of A, because they cannot be
adjacent. Thus at least 3A−2H sides of A must match B, giving

    (n−6)B ≤ A ≤ (s + 12−2n)B ≤ (9−n)B.

This rules out n ≥ 8. At n = 7 it leaves s = 3 or 4.

In what follows any finite list of local exceptions of count O(R)
may be removed by choosing growing clean disks and stabilizing local
patches as in the winding proof. The bounded blocks have finitely many
relative offsets. Alternatively all local implications can be read up
to O(R) exceptions, since passing to bounded neighborhoods preserves
that bound.

## Four shared slots

The three private slots are independent modulo A. All eight distinct
lengths form a basis, hence L = 0. At least F−M ≥ 4B full stars have
all three rays matched. In such a star the three native corners trace
a directed three-step circuit on the labels, since counterclockwise
prototype orders are fixed and each paired side is traversed oppositely.
A pure A circuit is impossible. A mixed circuit uses exactly two AB
rays and so all mixed matched triples together number at most C, where
C counts whole AB side pairs (two endpoints per pair).

There are at least two distinct shared labels, since C ≥ A+2B and
A ≤ 2B. If only two, then C ≤ 2A gives A = 2B and C = 4B. If four,
there is no B-only three-step circuit in a simple seven-cycle, giving
C ≥ 4B again.

Suppose three distinct shared labels occur, with u repeated on B.
Then C ≤ A+2B, so equality holds. In particular every other shared
B slot matches A. There are at least 2B−A pure B matched triples.
The only possible directed three-step circuit in B is a length-three
path from u to the other u (the complementary path has length four).
Every pure B matched triple therefore consumes two B endpoints labeled
u. Precisely 2B−A B sides labeled u are left outside AB matches.
Thus every endpoint of each such remaining side must be in a pure B
matched triple. This is impossible for even one such side in a clean
window, since only one of its two indexed corners is on the three-step
path. Hence again C = 4B.

Now every shared B slot matches A, and both endpoints of each such
match are at matched full mixed triples, since there are no pure B
matched triples left. Private B slots are unique. A private slot next
to a shared slot must match its own index at that triple. Its other
neighbor must be shared too, because the mate presents that other
neighbor to A at the same triple. Thus the four shared positions in
B are separated by three one-private gaps and one direct step.
Each one-private gap in directed B order from x to y requires the
directed A step y to x at its mixed triple. The remaining direct B
step requires two consecutive A steps in reverse connection. Walking
these A paths in reverse order of the gaps takes five forward steps
around a simple five-cycle, so all four shared positions are distinct.
The four triples are exactly the four legal triangles of the ring
in [the flat torus construction, §4](distinct-length-obtuse-pentagon-higher.md).
That construction uses only the reversed shared orders, lengths and
angle sums just proved. It supplies a doubly periodic tiling here.

## Three shared slots

Now A = B, H = 0 and C = 3B in the count convention. Pass to clean
disks. All edges match whole, the three shared B slots match A and
every A has two nonadjacent same-species matches. The three shared
labels are distinct since two slots on B of one label would exceed
the one-slot capacity of A. The remaining two private A labels are
therefore exactly its two same-species matches. Write A in cyclic
order as u,p,v,q,w with p,q private.

The half-turn mates at p,q require directed steps v to u and w to v
on B. Thus B in cyclic order reads w,v,u,X,Y,Z,T with the last four
slots private. At the A corner w to u the matching B corners must
be u to X and T to w, hence X = T. The other lengths Y,Z and X
are distinct by independence modulo A. The remaining three B
corners X to Y, Y to Z and Z to X must form a full triple, since
none is incident with a shared length and their directed cycle has
no alternative. Thus all four required angle sums equal 2π.

Take two copies of each oriented tile with indices 0,1. Pair the p
and q sides between copies of A and the Y and Z sides between copies
of B. Pair X with the other X within each B. Match u and w between
like indices across species and v between unlike indices. Reverse
boundary traversal in each gluing. The vertices have circular links
of three sectors. Indeed on following any of the four directed
triangles, every transition is forced by its indexed side pairing
and the parity of index changes is even (two on the p, q and YZ
triangles, zero on the remaining triangle). The corners in each
triangle are distinct. Hence the links close after exactly three
steps. As in the ring construction, this connected closed orientable
flat surface has eight vertices, twelve edges and four faces and is
a torus. Its universal cover gives a doubly periodic tiling.

For n = 6 see [the companion proof](coherent-hexagon-partner.md). No new
numerical metric, search or priority claim.
