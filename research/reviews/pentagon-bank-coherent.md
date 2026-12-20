# Independent audit of the displaced common triple

19 December 2026. **Verdict valid** for the [periodic implication](../lemmas/pentagon-bank-coherent.md).
The draft has a numerical slip in its description of the finite domain,
identified below. The producer uses the correct domain.

## Claim and hypotheses

The cyclic length words are 01456 and 01234 with seven distinct
positive numerical lengths. Equal sums with at most 14 combined
terms, repetitions allowed, must have identical multisets. For genuine
convex pentagons of this kind, any plane tiling implies a doubly periodic
one with at most four tiles per translation cell. Reflections, partial
contacts and omission of a species are allowed. The two-copy escape
for adjacent supplementary angles joins a pentagon to its half-turn
along the intervening edge. The two seam ends straighten, leaving
a centrally symmetric convex hexagon with its one-hexagon lattice.
I excluded this case in the rest of the review.

## Testing the passage to good stars

Each displayed word steps around the seven-cycle in four single
steps and one three-step jump. A test agrees across a corner exactly
when its distinguished link lies in this odd step. Thus every corner
has some agreement and each test changes four times on each tile.
A complete short block has identical name multisets on the two banks.
Negating one bank guarantees both signs in its cyclic list.

I checked the use of the [short sign count](../lemmas/short-sign-cutoff.md)
against long runs, clipped blocks, and stars with several problematic
gaps. Let D count changes at blocks, X the walk excesses and b the
number of blocks in the square graph. Then D+X ≤ 14b. Each short
complete block pays at least 14 in D. By the cited gap argument every
other incidence costs at least one unit of D or X up to a total
perimeter error, using a corner agreement to absorb the subtraction
at a minimal star. The number of exceptional blocks is of perimeter
order. Hence the sum of n−14 for complete blocks of size n>14 and
all included incidences of exceptional blocks is of perimeter order.
Since n ≤ 15(n−14) for n>14, the number of nonsmall blocks and their
entire included mass have this bound. Returning to D+X ≤ 14b and
subtracting only the short minima bounds X and all short surpluses
by the same order. No angular purification is required.

For each fixed disk radius, neighborhoods of these defects have
area of perimeter order in a growing square. Use successively larger
clean disks and anchor an indexed tile. Across positive contacts
the orientation has finitely many choices and the offset is a
difference of bounded prefix sums. Paths in a fixed disk enlarged
by a tile diameter can avoid vertices and join the root to every
tile of interest, with boundedly many tiles by packing. Thus exact
indexed patches stabilize along a diagonal subsequence. Enlarging
again by 14 diameters retains complete blocks and stars, so a
collapsing segment cannot introduce a new star. This limit may
initially omit either shape.

## Hand, partial seams and singleton risk

At zero excess the exterior sum in units of π is k−2 at a full
star and k−1 at a half-fan of k native corners. A corner agreement
on some test forces this sum to be one. Each test has one agreement.
On the seven-cycle the agreement set for a direct comparison is the
odd arc between its names, with all links for equal names. Negating
one side takes its complement. At a T the two extreme sides on
the same bank have a direct comparison, and the spoke has a negated
comparison. This distinction matters even when the spoke is itself
part of a longer block.

Following the gaps gives a closed walk of agreement arcs, deleting
only empty arcs with equal endpoints. A universal block agreement
would conflict with a corner agreement. The walk uses every link
once and hence has constant direction on the cycle. Each corner
step follows its native hand in this traversal. All native corners
at the star therefore have one hand relative to the displayed words.
At a T this need not immediately include the tile contributing the
straight sector. Within a finite block all successive native tiles
on each bank agree via their T's. The two banks agree at a common
endpoint, even if the endpoint is a spoke of a different T. This
transmits the hand across every positive contact. Global reflection
then suffices.

For a nonconstant test the equal multisets require at least one
internal change on each bank. Equality in the block count gives
exactly one on each and none across the negated end comparisons.
Thus the two positive boundary readings have identical starting
signs and equal run lengths. Constant tests agree automatically.
The tests distinguish the names. The checker below also pairs lists
directly by multiset and checks all seven cyclic sign counts.

The pruning stage imposes no species coverage. Every actual ray
at a triple or a T spoke is supplied at a block end, and every
such end occurs at one of these rays, so no actual type can be
lost inductively. The eight surviving triples are all mixed.
If the limit had only T's, with N tile centers, H T's and perimeter
errors, its corner and angle counts would give 2H = 5N + O(R)
and H = 3N + O(R), impossible since N grows quadratically. Thus
both species survive before the coverage test is used.

## Independent finite enumeration and defect

The [checker](pentagon-bank-coherent.py) generates all 10³ ordered
triples, allowing repeats before sign tests and cyclic normalization.
It excludes consecutive three-corner sets by the complementary
supplementary pair. At joins it excludes a spoke with identical
indices for the same reason of adjacent supplementarity. Each
admissible join changes at least two tests. No test can change
twice internally, so length four per bank suffices. The checker
tries all indexed lists of lengths one to four with permitted joins,
then unordered pairs of equal multisets including identical lists,
testing cyclic variation directly.

The initial counts 63 and 22 and pruned counts 17 and 8 agree.
Of the 17 surviving blocks, **six** have nontrivial banks. Both
banks read the same slot pair in each case.

    (0,7) (3,7) (4,6) (4,8) (7,4) (8,3)

The other eleven are whole blocks. The draft's two mentions of
seven nontrivial blocks should read six. The search producer forms
the actual list dynamically. The independent enumeration checks
all 2^14 subsets of six nontrivial blocks and eight triples. Adding
all whole blocks with demanded ends preserves feasibility for an
actual support since these blocks impose no new demand. Equality
of supplied and demanded ray sets and coverage of all slots are
necessary. Taking the inclusion minima only after enumeration
returns exactly the six [recorded supports](../certificates/pentagon-bank-coherent.txt).

## Gluing and remaining uncertainty

The checker validates the copy toggles, including the switch on
the equal-length slots 2 and 9, self-pair switches, and the absence
of cycles in the spoke dependencies. If a spoke switches by s, a
positive path starting on copy h continues on h XOR s. Pairing its
reverse against the other path puts the opposite terminal on
h XOR 1 XOR s. For either order of the lengths a cut in the longer
side makes the three pieces of the path have lengths min(x,y),
|x−y|, min(x,y), where x,y here denote numerical lengths. Thus
the two breaks are distinct and each is opposite a straight angle.

I built the segment involution separately for all four combinations
of orders per support. Each of the 24 maps uses every segment once,
has the directed end matches with the declared copy bits, and has
two circular links for each recorded triple and each T pair with
one straight sector. This checks against a doubled vertex cycle or
an incorrect T order even when a spoke is another partial seam.
The angle equations all come from actual retained occurrences in
a minimal subset of the witness. The maps are oriented compact
flat surfaces, so any component has complete Euclidean plane
cover and a cocompact free orientation-preserving deck group.
These isometries are translations giving rank two. The lifted
face disks develop as whole pentagons with disjoint interiors.
There are at most four faces in the quotient.

Replay from the repository root with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-bank-coherent.py

The run completed in Python 3.12.16 using integer and set operations,
no solver, seed or resource cap. Apart from the prose count, no
defect or repair of the argument was needed. This review relies on
the previously reviewed sign count and lattice construction. No
metric realization, additional length word or shorter additive
identity is certified.
