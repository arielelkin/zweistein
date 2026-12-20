# Three shared lengths with differing path parities

19 December 2026. Computer-assisted proof, internally checked. [Independent
hostile review](../reviews/bank-parities.md) passed. No claim of priority or specific metric realization.

## Statement

Let two genuine convex pentagons each have five distinct side lengths,
exactly three shared. Between each pair of shared labels take the path of
side slots avoiding the third shared label, counting the corners traversed.
Suppose at least one of the three path lengths differs in parity between
species. Assume every equality of two nonempty length sums with **at most
160 terms combined** is a permutation, allowing repetitions.

If these shapes tile the plane, they admit a doubly periodic tiling.
The hypothesis on a witness permits partial contacts, reflections and
omission of a species. If there are no consecutive supplementary angles
in either pentagon, there is also a finite criterion for tileability.
At least one of the 31 systems of angle sums in the
[gluing list](../certificates/bank-parities.json) must hold, and each
system suffices, using the corresponding names and order of labels.
These are conditional gluings. Realizability and irredundancy of the
angle systems are not required.

A consecutive supplementary pair gives the
[periodic singleton](pentagrid-pentagon-angular-reduction.md), so exclude
this case throughout. The only possible path lengths are permutations of
(3,1,1) and (2,2,1). With differing parities there are three choices up
to renaming labels, reversing and rotating cycles and exchanging species.
If one species has a three-corner path, the other's unique one-corner
path corresponds to a one- or a three-corner path of the first. Otherwise
the one-corner paths are different. The shared labels are 0,1,2.

    words           common-parity path lengths     systems
    01234 01526                1,1                    5
    01234 02516                3,1                   15
    03142 05126                2,2                   11

## Exact local restrictions

Use the [three-shared cutoff](pentagon-three-shared-cutoff.md) to choose
a plane tiling in which each straight block has at most 160 side
incidences combined. This is the only use of the numerical cutoff for
necessity. One splits a straight boundary run at every simultaneous
breakpoint of the two banks of native sides. Thus the two bank lists
in a block are permutations and every interior break is a T, where
one side runs straight through the vertex. All other vertices are full.

At a full star compare the labels on the two native sides meeting on
each ray. At a T do this only on the rays *between* native sectors,
then compare the two remaining outside sides separately. A ray with a
comparison between sectors is an end of a block. Equal lengths force a
whole match. Distinct lengths imply the block has at least two sides
on each bank, with both ends mismatched.

Count in squares of side R, allowing O(R) errors from a fixed-width collar
by bounded block size and positive tile area. Let N, F and H count tiles,
full stars and T's. With k denoting the number of native sectors,

    2F + H = 3N,       Σ k = 5N

by summing angles and corners. For any assignment of signs to labels, let
A count rays between sectors with different signs, and C count T's with
different signs on the outside sides. Then A ≤ C block by block. If the
sign is constant in the block, both counts vanish. If mixed, each bank
has an internal change, whereas only two ends are available.

Take every sign assignment having exactly four changes on *each* cyclic
word, up to simultaneous sign reversal. On the first, second and third
word pairs there are 8, 4 and 5 such tests. At each star count

* native sectors with agreeing signs,
* rays between sectors with different signs,
* at a T, one more if its two outside signs agree.

The resulting number is at least 4−k at a full star and 3−k at a T.
Indeed it has parity k at full stars and k+1 at T's, by following the
closed sign sequence around the star. The bounds are positive only at
full triples and two-sector T's. This is the star count of
[sign variation](block-sign-variation.md) directly on physical gaps.
Its sum is N+A+H−C since every tile has one agreement. The lower bounds
sum to 4F+3H−5N = N+H. Thus on each test the total star excess and block
slack C−A are both O(R). Only O(R) stars or blocks can fail equality on
any test.

Take a subsequence of growing squares on which the tile and star counts
divided by N converge. Packing and the minimum angle bound ensure bounded
ratios and finitely many star types. All positive-frequency stars must
give equality on every test. Consequently they are full triples or
quadruples, or T's with two or three sectors. Moreover the only possible
positively frequent blocks with mixed signs on a given test have
different signs at both ends and exactly one internal change on each
bank. Any bounded-distance neighbor required by a positive-frequency
star also has at least one positive-frequency type among its finitely
many alternatives, by bounded local multiplicity. There is no assumption
of a globally periodic witness or of strictly positive frequency for
both species.

## Necessary conditions in the computation

[The coverage calculation](../searches/bank-parities.py) uses corner i
just before slot i, with A numbered 0 through 4 and B 5 through 9. Index
arithmetic is cyclic within each species. A dart (i,d), d = ±1, selects
the side of corner i going to corner i+d. Reversal changes d at the
corner, and flip sends the dart to (i+d,−d) on the same side. A sector is
encoded by its first dart, its second being the reversal. Enumerate
all sequences on these 20 symbols for the four allowed star sizes,
quotienting by simultaneous order reversal and sector reversals, also by
cyclic rotation at full stars. Keep exact star counts on all tests,
pruning prefixes when a test would count twice. Exclude two consecutive
indices at a two-sector T and three consecutive indices at a full triple
since either would give supplementary neighbors on one pentagon.

Repeatedly delete a star failing any of these endpoint checks. A whole
ray requires a ray with both darts flipped. A mismatched ray requires
each flipped dart to be an outside dart of a T, since neither bank has a
single side. A T outside dart must flip either to another such dart or
to a mismatched ray. By the frequency observation these deletions preserve
all stars of positive frequency.

Use nonnegative real variables for the two tile proportions summing to
one, and for the remaining star counts per tile. The replay uses
`unrestricted=True`, so either species and any star can be absent.
Take real angles in units of π strictly between zero and one with each
pentagon sum three and no adjacent pair summing to one. Impose the following.

1. For each indexed corner, its total sector count equals its species
   proportion. A positive star count implies angle sum two at a full
   star, one at a T.
2. Each unordered pair of whole ray darts occurs as often as its flipped
   pair. For each dart the total of mismatched and outside occurrences
   equals the corresponding total on its flip, by counting nonwhole sides.
   Mismatched rays number at most H since each nonwhole block has two
   mismatched ends and at least two internal T's.
3. Impose A ≤ C on all 63 nontrivial cuts of seven labels up to complement.
4. Write D(x,y) for the subset of simultaneous tests on which labels x,y
   differ. Fix a dart with label x. For each set S of the form D(x,y)
   with y distinct from x, and also the full test set, count occurrences
   of this dart at mismatched rays whose two labels differ only on tests
   in S. This count cannot exceed the number of occurrences of its flip
   as a T outside dart where the two outside labels differ only on tests
   in S. Indeed in a block with equality on every test the signs occurring
   on an individual bank can differ only on tests distinguishing the two
   starting sides. Charge each occurrence to the first interior T of its
   bank, using its own flipped dart. Two opposite ends may use the same T
   but then use separate darts. Exceptional blocks affect only O(R) counts.

For each listed gluing for this word pair add the disjunction that at
least one of its angle sums fails. The entire formula is linear real
arithmetic with Boolean connectives. No geometry closure or metric
realizability assumption is needed to rule out the conjunction.

    words           stars     after endpoint tests     uncovered
    01234 01526      126               88                UNSAT
    01234 02516      390              310                UNSAT
    03142 05126      388              310                UNSAT

Thus every witness supplies the angle sums of at least one gluing.
This step relies on the exact SMT results, with no independent proof
trace of UNSAT.

## Verifying the converse

Every entry in the list gives the two words and a list of stars with
face numbers. For example `["TA12 B25","01"]` means a half-fan from A
side 1, copy 0, through the spoke comparing A side 2 with B side 2,
ending on B side 5, copy 1. Each F entry closes cyclically. The required
angle equations are exactly one half-turn per T and two per F.

[The independent gluing checker](../searches/bank-parities-check.py) uses
these strings alone. Every corner of every face occurs once. Pair the
incident side ends at all rays between sectors. At a T splice the two
outside ends instead, recording a continuation along a bank. From any
paired ray walk the two indicated sides to their other endpoints and
continue through splices until reaching another paired ray. Check that the
ends there are paired with one another, the two lists are permutations,
and proper nonempty prefixes on opposite banks never have identical
multisets. Since a block in the list has at most three sides per bank,
the length hypothesis excludes simultaneous interior breaks. Each side
is consumed exactly once, including on whole matches. The 31 maps
use 26 four-face and five six-face lists, with 221 whole blocks, 48
two-against-two blocks and six three-against-three blocks in total.

Identify each pair of banks by distance from the indicated starting
ray after subdivision at the combined breakpoints. At whole or partial
block ends the identifications are exactly the indicated ray pairings.
Each full star has a circle link of angle 2π. At each interior break
the T sectors form the specified half-fan, closed into a circle by the
opposite side interior. This remains true if a spoke at a T itself begins
a partial match. All segment interiors have disk neighborhoods. Thus
each component is a compact flat surface. The oriented double cover
if needed, followed by universal development, gives a doubly periodic
plane tiling as in the [flat development argument](three-angle-whole.md).
The construction allows reflected faces.

## Replay and provenance

Use the repository lock, Python 3.12.16 and Z3 4.16.0 with defaults,
assertions enabled, no explicit seed or timeout. All three commands
completed. The proof uses the first two.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/bank-parities-check.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/bank-parities.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/bank-parities-glue.py
```

The [copy search](../searches/bank-parities-glue.py) reconstructs the
assignments by permuting occurrences of each corner index among the
copies, fixing the first index per species by renumbering. Its inputs
are the expanded stars in the list. These were selected by iteratively
finding feasible supports and excluding their angle systems, initially
requiring both species and some mismatches. Integer star multiplicities
were chosen from small rational solutions or a subset of the support,
then an extra whole map was added on removing those requirements.
The proof checks coverage from scratch and does not rely on that
selection process. A preliminary copy search permitted a whole side to
fold onto itself. The independent checker caught this, and the search
now forbids the fold. All preliminary assignments, reduced constraint
experiments and solver timeouts are discarded reconnaissance.

The result gives no realization for any particular angle system and
does not treat additional short length identities, other overlaps or
the unrestricted two-polygon problem.
