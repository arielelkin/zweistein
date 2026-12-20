# Five pooled lengths and at least four on each pentagon

19 December 2026. [Independently reviewed](../reviews/pentagons-five-more.md).

**Claim.** Take two genuine convex pentagons using at least four
different side lengths each and at least five lengths in total.
If there is a whole-edge plane tiling then there is a doubly periodic
tiling under the unmarked rules. Both hands are allowed. The
alternative may omit a species.

## Cases

Use the [six-length argument](pentagons-six-lengths.md) when there
are six or more lengths and the [distinct-length result](pentagons-distinct-whole.md)
if neither pentagon repeats a length. For exactly five lengths take
the remaining canonical inputs of the [palette census](pentagon-rail-palette.md)
and remove the cases with simultaneous [marks](pentagon-marks.md).
There are 19 words with at least four distinct lengths per pentagon.
Use the separate [pair argument](five-1134.md) for 00123 and 01134.

On each of the 18 others use the necessary conditions and the
conditional cell criterion of the [six-length proof](pentagons-six-lengths.md).
These arguments use no six-length hypothesis. In particular assume
neither singleton tiles, allow all reflected links and use high
vertex rays of arbitrary valence in the relaxation. Two inputs use
the following additional count condition.

## Conditioning on a single neighbor

For each species keep the indexing of the six-length proof. Describe
the ring about each vertex from the point of view of a central tile,
giving that tile positive sign. Use the reversal of a signed list
with all signs flipped for a negative central occurrence. At each
side i of the central tile record as state the signed corner of its
neighbor at the start of i, using the link convention from the
six-length proof. If at a low vertex the central sector (i,+) is
preceded by (j,d) and followed by (k,e), its states on the preceding
and following sides are

    (j+d,d), (k,e),

with cyclic arithmetic on each species. Indeed the preceding neighbor
traverses the shared edge opposite to the central tile. At high
vertices retain the separate counts of the incoming and outgoing
states, using a common dummy intermediate state at that indexed
corner. Both counts are obtained from the high ray variables. Read
each unoriented ray in both traversals, retaining the positive central
occurrences. This counts both ends even if the ray is invariant
under reversal. A low corner contributes one transition from the
preceding to the following side. A high corner contributes two
successive transitions via the dummy.

For each central species fix as anchor the side with least frequent
name among all ten slots, breaking ties by lowest index. Split every
transition count by the state of this same tile at the anchor.
Disallow any term whose specified incoming or outgoing state there
differs from the conditioning state. Within each part require
conservation at every side and state and every dummy intermediate
state, counting transitions leaving and entering equally. Use
nonnegative real variables. These conditions are necessary because
each tile supplies a closed walk of transitions with its own single
anchor state. Passing to a common subsequence of normalized counts
justifies all totals. No converse for the transition system is used.

## Certificate and replay

The [78 cells](../certificates/pentagon-five-more.json) consist of
40 cells with four faces, 22 with six, 12 with eight and four with
twelve. Some cells have six sectors at one vertex. Verification of
each link sum is required regardless of valence. The [coverage
script](../searches/pentagon_five_more.py) checks the domain, checks
every pairing and derives the angular system of each cell. It asserts
that each such system fails somewhere. Together with the necessary
conditions this gave UNSAT on each input. Only 0012301442 and
0012312413 use the [anchor condition](../searches/pentagon_high_stars.py).
This is an exact linear real arithmetic check with Boolean connectives.
No separately verified UNSAT trace is provided.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_five_more.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/five-1134.py

Use the repository lock with Python 3.12.16 and Z3 4.16.0, default
settings, no explicit seed or timeout, assertions enabled. Discovery
used the six-length gluing search on models, adding multisets of
five to nine corners from high incidences when their angles summed
to two. These bounds are discarded heuristics. Neither the necessary
conditions nor the proof of coverage puts a numerical cap on the
valence in an actual tiling. No new metric realization or priority
claim.
