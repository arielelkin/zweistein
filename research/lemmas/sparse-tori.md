# Matching both endpoint links on each side

19 December 2026. Conditional result with exact finite checks. [Independent review](../reviews/sparse-tori.md) passed.

Consider a whole-edge tiling by genuine convex pentagons P,Q, with
reflections allowed. Index P by 0–4 and Q by 5–9. The length word lists
their outgoing side names in native cyclic order. As in the
[six-length argument](pentagons-six-lengths.md), use a common subsequence
of vertex counts per unit area in growing squares. The support comprises
the types with positive limiting frequency. Below, digits give corner
multisets, ignoring order and hand.

* On 00112 and 00314, support contained in
  `0055 166 278 399 4488 5577` is impossible.
* On 00012 and 03044, support contained in either of the following
  lists is impossible. Support contained in their **union** implies
  that the shapes admit a doubly periodic tiling.

      0066 0088 155 177 258 267 3366 3388 4444 999
      0055 0077 166 188 258 267 3355 3377 4444 999

These hypotheses require zero limiting frequency of higher valences.
The general test below also handles positive frequencies there.
The result gives no realization of a metric and leaves other supports
and partial contacts open.

## Test and proof

A term is a signed cyclic link at valence three or four, or a single
ray (a consecutive ordered pair of signed corners) at higher valence.
Use the [six-length conventions](pentagons-six-lengths.md) for signs,
matching length names and identifying reversal with sign negation.
At an occurrence of corner i of a tile, read the link starting there,
choosing the traversal giving that tile positive sign. For each of its
sides record the endpoint readings A,B, in native side order. At a high
vertex keep only the central and neighboring sectors on this ray, still
listing the central sector first. For A these sectors occur in listed
order in the link, for B in the opposite order.

Enumerate all such pairs from the allowed terms, requiring the same
central species at successive native indices and

    A[1] = advance(B[-1]),     advance(j,d) = (j+d,d)

with cyclic indexing within each pentagon. Indeed the neighbor traverses
this side oppositely. To read the same side from that neighbor, rotate
each reading to start at its neighboring sector. For a positive neighbor
exchange the endpoints. For a negative neighbor keep the endpoint order,
reverse the remaining sectors at each end and negate every sign there,
including that of the first sector. This is the change to its native frame.

For each species make a directed graph with five layers, one per native
corner. Each side record gives an edge between successive layers, from
A to B. In forming graph nodes only, identify all high readings at
the same central corner. Repeat the following deletions.

1. Delete records whose neighbor record is missing.
2. Keep records only on closed paths of exactly five steps. The code
   propagates the possible start nodes forward through four layers,
   then intersects these sets with the possible return nodes in a
   backward pass. Thus the same start node must serve at both ends.
3. Drop unused terms. Drop a low link if even one of its possible
   central readings is missing among the retained records. Remove all
   records using dropped terms.

Every positive-frequency term in an actual tiling survives. To see
this, refine the subsequence simultaneously for the finitely many
records and five-step tile descriptions. Fixed shapes have bounded
diameter and positive area, so incidences lost at the boundary have
density zero. Each positive-frequency side record has an equally
frequent opposite record and lies on a positive-frequency tile
description. Every low link contributes each central reading and
every high ray contributes to side records. Consequently none of
these positive terms or records is ever removed, by induction.
The support is nonempty by area and the bounded valence for fixed
shapes. This proof uses no converse.

All steps are monotone in the allowed set. In particular let U be
any universe containing the actual support. If filtering U minus C
removes t, positive t implies at least one member of C is positive.
In the [script](../searches/sparse-tori.py), `prune(links, high)`
takes canonical signed link and ray sets and returns their surviving
subsets. For repeated use build `f = Filter(links, high)` on U and call
`f.surviving(S)` on a combined set. For t rejected from S containing t,
`f.cut(S,t)` enlarges S by blocks, subdividing failed additions down to
singletons and retaining additions only while t is still rejected.
It returns C, the complement of the enlarged set in U. Recheck with
`assert t not in f.surviving(f.terms - C)`. A cut for a restricted
universe assumes that restriction.

## Computation and periodic escape

Using all signed orders matching the lengths, the three individual
lists have 9, 13 and 13 links and all filter to empty. The union on
the second word filters from 19 to 11 links. Removing any one of
these 11 from the retained set and filtering again gives the empty
set. By monotonicity every one of them must occur with positive
frequency, so the exact multiset support is

    0055 0088 166 177 258 3366 3377 4444 999

Angles are in units of π. The first two sums of 2 imply equal
angles at 5 and 8. The next two give equality at 6 and 7. Hence
the [ten-face cell](../certificates/sparse-tori.json) has all its
required angle sums, namely `0058 167 258 3367 4444 999`.
The [cell checker](../searches/pentagon_six_lengths.py) verifies
signed face codes, the length-preserving reversed edge pairing and
all vertex cycles. Thus the flat-surface argument in the six-length
proof gives the periodic alternative. The alternative can change
the links.

Replay in the pinned environment with Python 3.12.16 and assertions
enabled. No seed, solver or timeout is needed for the finite check.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/sparse-tori.py

A regression test hides each subset of the eight signed cell link
types behind individual rays and checks survival in all 256 cases.
Discovery used the six-length search on at most ten faces with
a 10,000-call budget, adding angle multisets obtained by independently
exchanging equal angles 5,8 or 6,7. Only the verified cell is used.
The [literature boundary](../literature/two-convex-primary-boundary-2026-10-19.md)
records the comparison. No priority claim.
