# Cairo pairs with three or four common arms

18 December 2026. **Exact finite exclusion, independent review requested.**

Two Cairo pentagons with four distinct native arms per species and
three or four common arm lengths cannot be aperiodic. Together with
[zero and one](partial-contact-cairo-one-shared-classification.md)
and [two](cairo-ring.md), this excludes every internally distinct
Cairo pair. These hypotheses concern native lengths, with no restriction
on partial contacts, reflections or omission. The
[private arm theorem](partial-contact-cairo-private-arms.md) excludes
tiling by either species alone. This is a restricted result.

## Exact event domains

Use the words and conventions of [the ring construction](cairo-ring.md).
The [reviewed generic classification](partial-contact-cairo-generic-repeated-pattern-dichotomy.md)
gives the complete cross pattern inventory, including ordered D/D words
with three or four common labels. Discard forced extra equalities, and
patterns already covered by the swapped or Y cone. Those sufficient
constructions hold over all positive metrics of the pattern. Identify
the two independent native reversals and species exchange. An identity
matching of all four letters gives identical words, outside the pair
definition. The remaining representative IDs in the
[registry](../certificates/partial-contact-cairo-generic-repeated-patterns.json)
are 90,91,92,95,96,99,100,121,122,124,188. The first ten have a
three-dimensional closure kernel, the last two-dimensional.

Write L for the ten side forms in native order, first the eight arms
then the two bases. Arm i has perpendicular partner i XOR 1 in indexing
from zero. Associate to an arm i all sums of i and j with equal
perpendicular lengths. Associate to a base its own length. The
[two-T switch](partial-contact-cairo-two-t-switch.md) implies that
two side slots incident at a 120° vertex along the same ray must
have a common listed value, or be equal whole arms. These are necessary
conditions only.

By the generic classification, a hypothetical tiling must satisfy at
least one additional equality between distinct listed forms. For each
metric consider the intersection of **all** listed equalities there.
It has positive dimension by positivity. It is a single hyperplane or,
in dimension three, possibly the line cut by two independent planes.
The [first pass](../searches/cairo_dense.py) enumerates these objects
using normalized nonzero differences and cross products, normalizing
lines by the first native arm, which is positive. Each object represents
only points having no further equality, though it may be tested with
weaker restrictions. Remove forced extra arm equalities. Check positivity
on a line directly and on a plane by intersecting the ten strict half
intervals at first arm one. Remove a stratum when any native 120° corner
fails to participate in a triple of oriented native 120° corners with
the necessary ray matches. The central corner can be fixed in direct
orientation by reflection of the triple. The remaining
[324 objects](../certificates/cairo-dense.json) comprise 290 lines and
34 planes.

## Sufficient periodic witnesses

For each retained object, try both native reversals independently and
species exchange. Let B be its reordered ten-row matrix. For each known
carrier X with d columns, test whether X times the first d rows of B
is B itself. A hit proves membership for every positive metric, since
all ten actual lengths agree. This handles 142 objects, as follows.

| Carrier | Hits |
|---|---:|
| orbit0 flat23 | 54 |
| orbit0 flat11 | 52 |
| orbit2 flat23 | 16 |
| orbit7 flat12 | 15 |
| orbit6 flat239 | 2 |
| orbit6 flat142 | 1 |
| separated 46 | 1 |
| separated 49 | 1 |

The first four positive cones are linked in the
[three-parameter synthesis](partial-contact-cairo-mixed-quotient-stratum-reduction.md).
Use [full 142 and high 239](partial-contact-cairo-mixed-quotient-seven-stratum-reduction.md)
together with [low 239 and both separated domains](cairo-ring.md).
In particular, no internal arm equality is present in the separated
cases, so the exceptional value described there is impossible.
The other tested matrices, for 459,575,759, have no hits.

## Necessary propagation

For each remaining plane at first arm one, split at every zero of a
nonconstant native length or arm difference, using a midpoint in each
bounded interval or one unit past an extreme cut. Ignore nonpositive
intervals. Every omitted endpoint violates positivity or introduces
a new arm equality. We do not need to cut at additional event equations
because they are treated on their own lower strata. On the given open
stratum all contact decisions below are constant in each such interval.
A line has just its normalized point.

Build all optional side partitions as follows. Keep each whole side
as an option. A split base must equal a two-arm event and is split into
its two ordered arms. A split arm i has one endpoint of 120°. Starting
there, it must first meet a shorter arm j with a common event sum.
Use that shorter length then the residual i−j. This exhausts the
possibilities by the two-T theorem. In particular a split base lies
opposite two **whole** arms with a T between, and a switch between
unequal arms at a triple gives exactly two T's, one on each bank.
An actual split arm cannot begin opposite a base since in that case
it is itself a whole member of the base's bank.

Take the Cartesian product over the five sides separately per species
and include both orientations. Corners inserted at cuts have angle
180°. Atomic edges across a seam must have identical length forms.
Indeed an atom touching a 120° point has a native length on the other
bank or is a base against a base, covered by the given native equality
pattern and event equations. The only other atom runs from T to T in
a switch. Its two lengths M−m and n−q are identically equal on this
stratum since m+n=M+q is precisely the switch event equality.
Thus an accidental equality of residuals does not remove any tiling.

For each oriented atomic edge d keep possible opposite edges M[d]
with reversed endpoint order. Require matching 120° status at each
endpoint and combined angle at most 270° there. Each actual pair
passes because the third angle is at least 90°. Let P,N be previous
and next edges in a face. Suppose i starts at a vertex and q is the
opposite of P[i]. A choice r opposite i is locally supported if
the vertex can be closed by the sectors starting at i,q,N[r], with
an optional fourth right angle. In the three-sector case N[r] must
be opposite P[q]. In the four-sector case insert a sector t opposite
P[q] and require N[r] opposite P[t]. All sectors then have 90°.
Both rules use current mate sets and exact angle sums.

Around a face keep only choices on a cyclic sequence satisfying these
transitions. For each possible initial mate the code propagates forward
through the cycle, then marks supported choices backwards if the final
mate agrees with the initial one. Remove unsupported choices in both
directions and delete faces having an empty slot. Iterate to stability.
Inductively an actual plane tiling loses none of its occurrences, since
each occurrence has its actual cyclic neighbors and complete vertex stars.
All **224** tested chambers reduce to no face. Thus every admitted metric
has already been supplied a periodic alternative.

## Replay

Locked Python and Sage over Q(√3), positive embedding, exact arithmetic
with no seed, timeout or solver. The [second pass](../searches/cairo_dense_test.py)
uses [run in the ring producer](../searches/cairo_ring.py).
[Results](../certificates/cairo-dense-results.json) list each object by
pattern and enumeration index. Carrier hits include the reversal and swap
bits and target ID. Rejections include the chamber, sample kernel point
and initial variant count before reflection. The largest two inventories
are diagnostic output, fully tested. Propagation is replayed rather
than preserved as separate deletion traces.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_dense.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_dense_test.py
