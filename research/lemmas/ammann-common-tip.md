# A local obstruction to using the same pentagon twice in Ammann's pattern

19 December 2026. [Independently reviewed](../reviews/rereview-parents.md). No priority
claim. Compare [the exact coordinate specialization](ammann-two-class-reconstruction.md),
[the three convex shapes](ammann-forcing-aperiodicity.md) and
[the source comparison](../literature/two-convex-primary-boundary-2026-10-19.md).

## Claim

In the pattern below replace both pentagon roles by the same genuine
convex pentagon P, and the two hexagons by congruent genuine convex
hexagons H. Keep a single corner of P at the start of each listed
pentagon. Allow **independent** choices of hand and arbitrary starting
corners on H. Match the indicated sides and fill the indicated vertices.
Then P admits a periodic tiling by itself. This needs no shape, length,
angle or orientation inherited from the earlier realization.

Each row lists the vertices of a face in counterclockwise order.
The second column names the face. The first column remembers the
source role. Repeated vertex numbers refer to the same point.

    H6  7  20  24  25  26  27  22
    P1 12  14  34  35  36  30
    P2 13  29  32  39  37  38
    P2 14  29  38  25  24  28
    P2 15  40  41  31  30  36
    P1 16  39  32  31  41  42
    P2 17  40  36  35  43  44
    P2 19  40  44  49  47  48
    P2 20  40  48  52  50  51
    P2 21  40  51  53  42  41
    P1 24  54  26  25  38  37
    P2 37  84  85  45  81  83
    P1 38  45  85  49  44  43
    H6 39  86  47  49  85  84  87
    P1 53  86 114  52  48  47
    P1 68 115  57  53  51  50
    P2 79  27 159 160  23  22

Require equal lengths for shared sides and angle sum 360° at
25, 36, 38, 40, 41, 44, 47, 48, 49, 51, 85. These are precisely
the full vertices of this table. It suffices to impose just these
equations. The table comes from the three-deflation patch of the
[reconstruction](../searches/ammann-forcing-patchcheck.py), starting
P1 at E and P2 at G, the two 72° tips in the original metric. The claim
is conditional on this explicit pattern. In particular it requires
no assertion that every source tiling contains the table.

## The fivefold vertex

Use degrees. Suppose no periodic omission escape exists. Write the
angles of P as E,U,V,W,Z starting at the common tip. Call this order
direct and E,Z,W,V,U reversed. Let lᵢ be the outgoing lengths in
direct order, numbered 0 to 4. In all rows, slot i is the vertex
at position i, starting at 0, and side i goes to the next slot.
Use the [Type 1 and Type 2 exclusions](pentagons-six-lengths.md).
In particular no two consecutive angles are supplementary. If E and
V are supplementary, neither l₀ = l₂ nor l₄ = l₁ is possible.

At 40 the five tips of 15, 17, 19, 20, 21 give E = 72. At least one
consecutive pair has the same hand by oddness. Their shared side
gives l₀ = l₄ = A. At its other end the two angles U,Z and slot 3
of the bridging P1 sum to 360. Choose the reference hand making
this P1 direct, so that its slot 3 is W. Subtracting from 540 gives
V = 108. The remaining sides of the two P2 faces at this vertex
have lengths l₁ and l₃, in some order. They are met by l₂ and l₃
of the bridge. Hence l₁ = l₂ = B, and Type 2 gives B distinct from A.

Side 1 of 37 meets side 0 of 38, of length A. Thus 37 is reversed,
and l₃ = A. In the same way side 1 of 13 meets side 0 of 16, so 13
is reversed. The length words in the two hands are now

    direct    A B B A A
    reversed  A A B B A.

Around 40 each of the five P2 faces has side 1 matched to side 2
of a P1. Thus all five are direct. Their sides 3 meet sides 3
of the five P1 faces 12, 16, 38, 53, 68, making these direct too.

## Two views of the hexagon

Side 3 of 13 meets side 3 of 24, forcing 24 reversed. Side 1 of 14
meets side 2 of 24, forcing 14 direct. At vertex 38 the sectors of
13,14,24 give U + U + V = 360. Hence U = 126.

Read H from face 39. Its sides 0,1,2,3 have lengths A,B,B,A by the
matches with 53,19,38,37. Its angles at slots 1 and 3 equal U and W.
Indeed at 47 the other two angles are W,Z, and at 85 they are Z,U.
Here U + W + Z = 360.

On face 7 the lengths at 1,2,4 are B,A,A by matches with 14,24,79.
Its slot 2 angle at 25 is 360 − V − W = 252 − W. In the cyclic
word A B B A ? ? of face 39, a reading B A ? A in either direction
can start only on a known B. Starting at either unknown side, three
steps in either direction would land at a known B. Thus the angle
between the first two sides is either U or W. In either case
252 − W equals 126 or W, giving W = 126. Then Z = 108 and Z + E = 180,
contradicting Type 1.

The proof is by hand. The preliminary solver searches, including an
inconclusive search freeing all pentagon registrations and a first
angle probe with extra coordinate identities, are discarded. Allowing
the old E and G tips to use different indexed corners of P remains open.
The c edges run from slot 3 to 4, opposite slot 1 in these lists.
