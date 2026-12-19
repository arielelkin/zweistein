# Shared-length gate for unequal equiangular pentagons and acute heptagons

18 December 2026. **Proved**, pending independent review.

Let P be any convex equiangular pentagon, with arbitrary positive native
side lengths, and Q any convex heptagon with interior angles 2,3,4,4,4,4,4
in units of 36°. Both hands and partial contacts are allowed. If the pair
tiles the plane, **each prototile has at least three native side slots
whose lengths occur on the other prototile**. This counts side slots,
including repeated lengths. In particular a candidate with five distinct
pentagon side lengths must share at least three distinct lengths.

Use the [boundary-parity equality rules](golden-filler-parity.md), which
hold away from O(R) tiles and stars in squares of side R, allowing an
O(R) boundary error. Discard fixed-radius neighborhoods of these defects
so that every retained side and its endpoint stars are clean. Such
discard still costs O(R). Let p,q be tile counts, let z count 2233 stars
and let f,g count F23 stars with P,Q as host, respectively, in the same
square. The cost accounting gives

    p = q + 2z + f + g + O(R).

In detail, each Q corner of size 3 pays a P cost at 334, each 2233
pays two native P costs and each F23 pays once, either on its P host
or at its native P corner against a Q host. These possibilities
account for every P cost. Also q has order R². Indeed the parity
lemma gives 9q−5p as the sum of star charges D up to boundary error.
Only stars containing a Q can contribute a nonzero charge, since P
corners of size 3 alone cannot sum to 5 or 10. Thus p=O(q+R),
and positive tile areas and bounded diameters imply p+q has order R².

Each retained P has exactly three positive-length PQ contact intervals.
If it pays at a native corner, its five sides have no interior switches,
and four corner changes with one equal PQ pair give three Q sides.
If it pays at a side switch, all five native corners change label and
there is one switch in the interior of a side, yielding six alternating
intervals. Any side subdivision in the clean region is F23 and changes
label regardless of the host species, since its two native corners
belong to P and Q. In particular there are no hidden same-species
subdivisions within these intervals.

A PQ contact interval failing to coincide with the entire native side
on one or both participants must end at one or more flat hosts. Each
flat host has exactly one PQ contact interval ending there. Therefore
the number of PQ contact intervals that are full native sides on both
participants is at least

    3p − f − g + O(R) = 2p + q + 2z + O(R)
                       = 3q + 6z + 2f + 2g + O(R).

If P had at most two side slots agreeing in length with Q, the count
could be at most 2p+O(R), contradicting the q term. If Q had at most
two slots agreeing with P, the count could be at most 2q+O(R).
This proves the gate without an equal-length stagger argument.

For comparison, when a retained P hosts F23 with its PP interval ending
at the host native endpoint, the other P must reach or pass that endpoint.
If it fell short, a second subdivision would charge the host twice.
The equal-metric proof forces passage by the other P, but here exact
coincidence is possible when the other P side length equals the PP
interval. The shared-length bound allows this case and requires no
positional limit of clean disks. It leaves unresolved the existence
and shape-only forcing problem for pairs with at least three shared
slots on both polygons.

## Periodic escape when both counts are three

Suppose further that there are exactly three shared slots on each
prototile. Then any admitted plane tiling implies a tiling with a
nonzero translation.

The bound of 3q on the number of whole PQ contacts gives
z+f+g=O(R). After excluding fixed-radius neighborhoods of these and
the parity defects we obtain arbitrarily large disks of wholly
edge-to-edge contact, with no 2233. Normalize a tile near the center,
and take a diagonal limit of constant adjacency balls. At whole seams
there are finitely many relative poses. The balls exhaust the plane
since the number of tiles meeting a fixed disk is uniformly bounded,
and a path in that disk can be chosen to avoid vertices and pass
transversely through sides. Every P in the limit has three PQ sides
and both its private sides are PP. Every Q 3 marks a PQ to QQ
transition. Every Q needs another transition, and transitions at
4 pair one-for-one with the transitions at 3. Therefore another
clean-disk limit, removing the O(R) tiles with extra transitions,
gives exactly two transitions per Q. Its PQ arc length is at most
three by the metric hypothesis, and the total of these lengths is
3p=3q+O(R). Removing another O(R) exceptions and taking the same
kind of limit gives exactly three PQ sides for every Q.

The [bank lemma argument](golden-filler-chains.md#repeating-between-chains)
before the center-path calculation uses only that each Q arc has
three sides, that P has nonadjacent PP sides separating a single
and a double PQ run, and that at a PP endpoint the incident Q
continues to the next P. These hypotheses hold in the current
limit. More explicitly, on the bank with a double for a given P,
the cost between its two PQ sides leaves one side of the next Q
arc on that P and exactly two more before the next cost. The next
P must have a single on that bank, since a double would contribute
only one side before the cost. The P across the other PP side
also has a single on that bank by the reverse argument. Thus
adjacent P copies have their doubles on opposite banks.

If the two PP lengths are distinct, the two copies sharing a PP
side meet the same native slot. If they are equal, they can be labeled
to meet the same slot using a reflection symmetry of P. To see the
symmetry, take the unique reflection permutation of the five edge
indices that swaps the equal pair and fixes a third index. Project the
edge closure equation perpendicular to the fixed edge direction. The
equal pair cancels and the last two edge directions have nonzero
opposite projections, so those two side lengths are equal as well.
This length symmetry gives an actual reflection of the polygon, since
all turns are 72° and reversing the reflected edge traversal restores
the original edge word and turn angles. The two possible seam
isometries of that slot into itself, sending the interior to the
opposite half-plane, are reflection in the side line and the
half-turn about its midpoint. Reflection preserves the endpoint
on whose bank the double lies. Thus every PP seam instead uses
the half-turn. The chord of each P joining its two PP midpoints
extends straight across both seams. It follows that chains fill
disjoint parallel straight lines, with the same period length,
twice the length of that chord. There are infinitely many chains
since each Q meets P. The directed chain arrangements belong
to finitely many translation classes. Indeed choose a placement
of one P so the ordered chord points along the common axis.
The orthogonal part of this placement has just two choices and
the rest of the chain is forced by the half-turns. Two different
chains therefore match by a translation of the entire chain.
Cut along their chord lines and repeat the closed strip between
them by that translation. Both boundaries consist of identically
placed chain cuts and no other tile interiors meet the cuts.
The strip copies cover the plane and reassemble the boundary P
copies, giving the desired periodic escape.

This result rules out the smallest joint shared-slot inventory.
Larger inventories remain open.


## At most five shared Q slots in the whole-edge subcase

With at most five shared Q slots, a whole-edge tiling would again
admit a clean limit with one PQ arc per Q and with 2233 retained.
The Q arc has n whole PQ sides, where

    sum_Q n = 3q + 6z + O(R).

Its two ends are at 3 and 4. The QQ side at 4 matches another Q
at that copy at 3. If both sides at 3 are shared, every Q has two
shared QQ end sides and hence n≤3. The two end sides are distinct
since n≤5 and Q has seven sides. With four shared slots the stronger
bound n≤2 gives a contradiction. With five shared slots the count
forces n=3 and z=0 except for O(R) tiles and stars, so a clean-disk
limit gives n=3 throughout and no 2233. If both sides at 3 are
private, no arc can start there.

If exactly one side at 3 is private, it must be the first QQ
side, so the last QQ side is private as well. The PQ arc from
3 is therefore exactly the consecutive run of shared slots
starting at 3. Its fixed length n is at most five. If the 2
corner is inside the arc, it lies in 2233 on every Q and the
count forces n=6. Otherwise z=0 and the count forces n=3.
In particular, when P has exactly three shared slots, the
half-turn chain proof applies to this whole-edge realization
and gives a periodic escape.

This eliminates a whole-edge construction with exactly three
shared P slots and at most five shared Q slots. An unrestricted
tiling of such a pair could still require F23 contacts. For
four shared Q slots the gate gives 6z+2f+2g≤q+O(R), which
allows positive density of flat contacts. Endpoint coincidence
at a P-host division and QQ-side length offsets at a Q-host
division remain the cases to address.
