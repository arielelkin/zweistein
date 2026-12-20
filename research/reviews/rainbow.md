# Independent review of rainbow triangles

19 December 2026. **Verdict — valid.**

## Claim and assumptions

I checked [the rainbow lemma](../lemmas/rainbow.md). On the regular
triangular lattice every triangle must have three distinct edge labels
and every counterclockwise vertex word must lie in one common allowed
list modulo rotation. A plane labeling implies one with a period lattice
of index at most eight. I kept reversal distinct even for lists allowing
just one of the two chiral words.

## Attempts to invalidate coverage

A cyclic run with no equal neighbors has each multiplicity at most
three. For three occurrences the positions of that label alternate.
For two each, matching the equal pairs within index parity would
require pairing three vertices. The necessary opposite pair leaves
two adjacent pairs of positions, each containing both other labels.
Matching the first positions across these pairs gives all opposite,
and crossing gives one opposite. This yields exactly three alternating,
six 3-2-1, two chiral and three other words. The first two periodic
examples cover all five balanced types upon permuting labels.

I checked the tournament completion in the case where both allowed
alternating words correspond to vertices lacking a mutual arrow.
They cannot both point to the third, so adding a mutual edge with
tail lacking that outgoing arrow preserves the outdegree restriction.
With a mutual edge already present, its tail automatically satisfies
that condition. After choosing the two alternating words as 1,2 and
the edge as 1 to 2, the edge from 0 to 1 is available or forced.
The remaining choice gives S or the image of T swapping 1 and 2.
When adding alternating words after tournament completion, any two
vertices of outdegree at most one qualify. At least two exist and
they cannot both point to the remaining vertex. A single prescribed
one can be given an incoming edge since it has at most one outgoing.

## Attempts to break the ring test

At the eastern neighbor, starting west and turning counterclockwise
visits the southeast neighbor of the center next. Thus the previous
radial label determines the first intervening edge. The two outside
edges across a perimeter edge are a permutation of the two radial
labels, so the bit for that edge is shared by its endpoints. This
fixes the order of the bit pair even before using reversal symmetry.
All six outward edges can be left free for a necessary test. A center
of a plane solution must still be allowed after each simultaneous
deletion, since the same solution witnesses all six adjacent centers.

I checked the two-round argument. In S the only possible first center
without 010 is alternating 020202 and cannot meet the 202 constraint.
In T the alternating 020202 and the word 020212 require odd numbers
of changes. For 020212 the 212 constraint is pinned to 11 on both
sides by 021 and 120. The word 010102 would have to change at 020
with both adjacent bits already one. For the other two centers,
101 and 121 force respectively 202 and 020 in a neighbor, each
absent after the first deletion.

## Exact independent replay

Run with assertions in the pinned environment (Python 3.12.16).

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/rainbow-check.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rainbow.py

The [independent check](rainbow-check.py) reads both printed tables.
It translates the six fundamental rectangles directly, placing
each edge at both endpoints. For one layer around the rectangle
the vertical translate needs coefficient at most one and the horizontal
one at most two since the skew is less than the width. Each resulting
cyclic support agrees with the table. The two given translations have
determinant mn. At every vertex the consecutive labels differ, testing
all pairs of sides for each triangular face.

I inverted the neighbor test by recovering radial triples and bits
from every rotation of each permitted neighbor word. All twelve
triples match the table including reflected entries. I tested every
one of the 16,384 subsets of cyclic words for containment of any of
the 15 periodic supports under all permutations. For each of the
159 lists with no witness I independently tried all 64 cyclic bit
assignments per center in each of two deletion rounds. All were
excluded. The remaining 16,225 lists have periodic witnesses. Both
scripts completed deterministically with no seed, solver or timeout.

## Defects, repairs and limits

No defect required repair. There is no outstanding qualification on
the stated implication. This review gives no prescribed frequencies,
no lower bound on the best index, and no claim that an unrestricted
polygon pair forces such a lattice.
