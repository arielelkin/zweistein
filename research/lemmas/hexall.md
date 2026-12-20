# Four lengths suffice for a periodic alternative for two hexagons

19 December 2026. [Independently reviewed](../reviews/hexall.md).
No realization or priority claim. No assumption on arithmetic relations
among angles or among lengths.

**Theorem.** Suppose two genuine convex hexagons have at least four
different side lengths among their twelve sides. If the pair tiles the
plane, allowing all isometries, partial contacts and omission of a
species, it admits a doubly periodic tiling. The alternative can change
all contacts and need only use one species.

## Reduction and notation

Use the [defect-free limit and honeycomb theorems](hexagon-limit-and-periodicity.md).
The original tiling supplies a trivalent whole-edge tiling, combinatorially
a honeycomb. If either species tiles alone, use the monohedral hexagon
classification and its periodic constructions as imported there. Otherwise
both occur. Use the [indexed honeycomb encoding and flat development](two-hexagon-global-sft-encoding.md).
The dual lattice has neighbor vectors

    D0,…,D5 = (1,0),(0,1),(−1,1),(−1,0),(0,−1),(1,−1).

Number the native corners of the first hexagon 0 through 5, and of the
second 6 through 11. Arithmetic on an index stays in its own block
modulo six. Side i starts at i and ends at i+1. A label (i,h), h = ±1,
puts native corner i+hk at slot k, the corner shared with the neighbors
in directions k and k+1. The corresponding slots in these neighbors
are k+2 and k+4 respectively. Each of the 24 labels is permitted.
The side from slot k to k+1 meets the neighbor in direction k+1.

Since a field missing one species would yield a singleton tiling,
both species are present within bounded lattice distance of every cell.
Indeed otherwise centers of larger and larger disks missing a species
could be moved to the origin and a subsequence taken in the finite
alphabet. A mixed vertex is also present within bounded distance,
by following a path between cells of the two species.

## A case of straight rows

Handle the word pair 001223 and 000000 separately, where digits
stand for distinct numerical lengths. Sides 2 and 5 of the first
species each meet their own index. Neither match can exchange its
two endpoints. At such a match the two other rays at an endpoint
would have labels 0 and 2, and no corner has this pair. Thus each
match reflects that tile across the side.

These two sides are opposite in the cyclic order. Following them
in both directions draws a complete straight row of first-species
cells in the **dual lattice**. All labels on this row repeat with
period two. Indeed the native side facing forward alternates between
2 and 5 and the hand alternates, which fixes the label. Distinct
row directions would intersect at a dual lattice cell, impossible
since its two designated sides specify one direction. There are
infinitely many such rows by bounded-distance presence. In coordinates
parallel and transverse to the rows, take two rows with identical
labels including phase. Repeat the intervening strip transversely,
using just one copy of the repeated boundary row. Every elementary
triangle is copied intact since it meets at most two successive rows.
This gives a field with one period. For completeness, with that
period fixed, read the field along the other coordinate as a sequence
of finite columns. The constraints involve at most two consecutive
columns, so a repeated column allows periodic repetition in that
direction too. Flat development gives the conclusion. This argument
does not require the two sides to be parallel in the native polygon.

## Necessary conditions for the other words

Write the numerical lengths as a word of twelve indices, identifying
precisely equal lengths. A vertex link is a cyclic triple of signed
corners. A positive corner i traverses from side i−1 to i and a negative
one from i to i−1. Adjacent lengths must agree, including at the wrap.
Identify rotations and reversal with all signs negated. At each
transition record the ray by the unordered pair of its native incident
sides, specifying the start or end of each. Its far ray is obtained by
flipping both bits. Repeatedly remove links with a ray whose far ray
is missing. No actual link disappears, by induction using the actual
remote endpoint. All twelve corners and at least one mixed link must
survive.

Assume that no doubly periodic tiling exists. Put aᵢ equal to the
angle in units of π minus 2/3. Each block sums to zero. If sides
i and i+3 have equal lengths, require

    aᵢ₊₁ + aᵢ₊₂ + aᵢ₊₃ ≠ 0.

Otherwise use two equally oriented copies of that face. Pair those
two opposite sides within each copy and match each remaining side
to its own index on the other copy, reversing boundary direction
throughout. The links consist of the displayed triple and its
complement, each twice. This gives a periodic tiling by the gluing
argument below.

Take counts over growing squares of the dual lattice, normalized
by the number of first-species cells. Count each vertex once by any
consistent choice of incident cell. Boundary discrepancies are of
perimeter order, and both species and mixed vertices have positive
lower density by bounded-distance presence. Pass to simultaneous
subsequential limits. Let m > 0 be the relative count of the second
species. Give each surviving link a nonnegative real weight, its
limiting count. Require all of the following.

* Each native corner, counted with multiplicity over links, has total
  weight 1 or m according to its species.
* Each ray has equal weighted count to its far ray, counting
  multiplicities.
* The mixed links have positive total weight.
* Each link of positive weight has sum of its three a values zero.

The first three lines count corners, sides and mixed contacts.
The last follows from the actual angles. These implications are
linear real arithmetic with disjunctions.

## Excluding spurious supports

A link of positive weight occurs surrounded, to any fixed finite
radius, only by positive-weight links at some occurrence. Indeed the
total number of zero-weight vertices in a fixed enlargement of a
counting square is subquadratic. Each can spoil only boundedly many
possible centers. The same applies with either species as center.

A patch certificate specifies a subset S of the surviving links, a
root and a lattice radius r. It asserts no labeling of the radius-r
hexagonal disk has the root and all its internal elementary triangles
in S. Each test is checked by exhaustion of labels. A species root
may be fixed in positive hand at its initial corner by a symmetry of
the lattice. A link root (c,j,k) in S puts c at slot 0 of the origin,
k at slot 2 of D0 and j at slot 4 of D1. Any occurrence can be moved
to this position by translation and dihedral symmetry, which also
accounts for reversing traversal and negating signs. The necessary
condition is therefore that some link outside S has positive weight
or, for a link root, that the specified root has weight zero.

## Conditional periodic witnesses

A gluing lists faces ±1, ±2 and an involution on outgoing edges
numbered consecutively from zero. Read each face from its own first
native corner with step given by its sign. Match equal lengths in
pairs with opposite boundary traversals. The link permutation sends
each edge to the successor of its mate. Verify fixed-point-free
matching and link cycles of size three. Impose that some such cycle
has nonzero sum of its a values.

Indeed, if every sum vanishes, each link is circular and has angle
2π. The gluing then gives a closed oriented flat surface, also at
vertices. A component's complete simply connected flat universal
cover is the Euclidean plane. Its deck transformations are free
orientation-preserving isometries, hence translations, forming a
rank-two lattice by compactness. The lifted polygons give the
required tiling. This uses the given actual polygons, so the
conditional gluing needs no independent existence test for metrics.

## Finite verification

The [verifier](../searches/hexall.py) generates restricted growth
words by assigning each side an earlier length or the next new one.
Require a shared length since the field is mixed. Canonicalize
each polygon separately by minimizing its word, renamed in order of
first occurrence, over the dihedral group. Sort the two internal
patterns by number of names and then lexicographically. These
operations are reindexings, with independent reflected reference
choices allowed. After link pruning the verifier compares the exact
set of surviving word orbits to the [certificate](../certificates/hexall.json)
plus the straight-row case. The orbit key minimizes the jointly
renamed pair over both dihedral actions and exchange.

| Pooled lengths | Mixed after pruning | Linear systems | Gluings | Patch exclusions |
|---|---:|---:|---:|---:|
| 4 | 1363 | 1362 | 2962 | 231 |
| 5 | 860 | 860 | 916 | 8 |
| 6 | 241 | 241 | 190 | 0 |
| 7 | 30 | 30 | 21 | 0 |
| 8 | 3 | 3 | 2 | 0 |
| 9–12 | 0 | 0 | 0 | 0 |

For a word the two lists are gluings and patch exclusions. Each
exclusion is a hexadecimal mask for S, a root number, and r. Bit
zero is the lexicographically first surviving link after minimizing
each link under the specified equivalence. Root 0 or 6 specifies the
species, otherwise subtract 12 to obtain a link index. The verifier
checks every gluing directly, exhausts the indicated disks and asks
Z3 for infeasibility of each final linear system. The solver is
trusted for that exact arithmetic decision. No bounded failure to
find a torus gives an exclusion.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall.py

The [producer](../searches/hexall_produce.py) is optional for replay.
It generates the same domain using partial injections of the internal
names, then repeatedly asks for a linear model and seeks a gluing
or a failed patch to exclude it. It tries partial matchings starting
from a single face, then for four lengths can search quotient lattices
with periods (n,0),(s,m) of index nm up to 36. Failed patch tests
use radius two or three and greedily enlarge S. Partial search budgets
are in the source. Overruns can only skip a test or abort production.
Neither completeness of this heuristic nor identity of the
particular certificates is required by the verifier.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_produce.py

Python 3.12.16 and Z3 4.16.0 in the pinned environment. No randomized
choices or time limits in verification. During production the first
seven-second solver cap timed out on 000102/000003. A rerun with
300 seconds per query finished. The separate straight-row case
also timed out in reconnaissance and uses only the proof above.

No conclusion here covers arbitrary pairs using at most three lengths
or pairs involving a pentagon.
