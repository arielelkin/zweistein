# A displaced triple of common pentagon lengths

19 December 2026. [Independently reviewed](../reviews/pentagon-bank-coherent.md). No novelty or
example claim.

Take two genuine convex pentagons with side lengths in cyclic order

    P = 0 1 4 5 6       Q = 0 1 2 3 4.

Here digits refer to seven distinct positive lengths. Assume that
any equality of sums of two nonempty lists of these lengths with
at most 14 combined entries, repetitions allowed, is a permutation.
If the shapes admit a plane tiling under the unrestricted rules, they
admit a doubly periodic one with at most four tiles per translation
cell. This pattern shares a consecutive triple of length labels
but their middle labels differ. It is not aligned in the sense of
[the triangle-free theorem](bank-marks.md).

Discard consecutive supplementary corners by the
[two-copy singleton alternative](pentagrid-pentagon-angular-reduction.md).
The two-copy construction uses the paired hexagon's lattice.
The proof below also needs both species present in the filtered
tiling. In fact one alone would have a whole five-cycle of signs,
with no possible triple in the final list as checked below. Equivalently
apply the filtered argument even when the starting tiling uses
only one species.

## Seven sign tests

In the abstract seven-cycle of names in numerical order take one
sign vector per link, equal across that link and alternating across
the other six. Each pentagon skips two consecutive labels. A corner
of a tile spans an odd path of one or three links and agrees in
exactly the tests indexed by that path. Thus each test has exactly
four changes on each pentagon. All corners agree on some test.

Recall the [short sign count](short-sign-cutoff.md). Form blocks of
native sides along straight runs by cutting at every simultaneous
endpoint. Multiply the signs on one bank by −1 when measuring
changes in the cyclic block list. At a full star compare the two
signs across each corner, and compare the two sides at each
intervening ray after negating one. A T has an additional comparison
between its two outer sides on the same bank without negation. The
excess is the number of agreements less 2 plus the sum of the
native exterior angles in units of π.

We may take a plane tiling with all of these properties.

* Every block has at most 14 incidences total and exactly two
  changes on every test.
* Every star has zero excess on every test. Thus it is a full
  triple or a T with two native corners, with exactly one agreement
  per test. Indeed some corner agrees on some test, so the exterior
  sum cannot be 2π or more.

To see the simultaneous conclusion, every short complete block
has at least two changes per test by the permutation hypothesis.
All corners have a possible agreement, so the basic 2t estimate
in the cited count, t=7, applies directly without angular purification.
The total mass of long and exceptional blocks in a square of side R
is O(R), as is the excess from stars and short blocks. Discard these
defects in growing disks and stabilize the indexed patches. Bounded
bank lists give finitely many relative frames across each positive
contact by prefix subtraction. Packing bounds the number of side
steps needed in each fixed disk as in the aligned argument. This
retains the good blocks and stars exactly.

## A common orientation

View each agreement set as an arc on the seven-cycle with endpoints
the two names compared. The corner agreement set is its native
odd arc described above. For two distinct names the unnegated
agreement set is the unique odd arc between them and the disagreement
set is the complementary even arc. This follows by counting alternations
along the odd arc. For identical names the agreement is universal
and disagreement empty. A universal agreement at a block gap is
impossible since a corner also agrees. Each empty agreement has
coincident endpoints.

Traverse the gaps in order around a star. Each nonempty agreement
arc follows from one endpoint to the next, and the arcs partition
the seven links, since exactly one gap agrees on every test. Their
oriented concatenation therefore travels once around the seven-cycle
without reversing. In particular all native sectors at this point
have the same hand in their displayed indexing. This transmits
across a block by the successive T's on each bank and the common
end stars. Connectivity across sides makes this a single hand.
Reflect globally so that both displayed words are counterclockwise.

The final list below has no full triple of one species. A singleton
limit is thus impossible. Indeed full stars occur by angle counting,
since T's alone would require two native corners per π whereas the
pentagons supply five per 3π. In applying the list to a singleton,
the initial and pruning tests come before the requirement to cover
all ten slots.

## Enumerating oriented blocks and triples

Use indices 0 to 4 for P and 5 to 9 for Q, different from length
names. Let W be the concatenated word above and write i+1 or i−1
within the appropriate pentagon. Corner i is between side i and
side i+1. Write D(i,j) for the set of tests distinguishing names
Wᵢ,Wⱼ and C(i) for its complement when j=i+1. A ray (i,j)
starts at the initial point of side i and terminal point of side j.
An ordered triple of corners in incoming-to-outgoing traversal has
rays (x+1,y) for consecutive corners x,y, cyclically. The C sets
of its corners and D sets of its rays must partition the seven
tests. No corner repeats, and three consecutive corners of a single
pentagon would leave consecutive supplementary corners.

Read each bank following the positive tile boundaries, so the two
banks of a block are read in opposite physical directions. At a bank
join x,y, the T has corners x and y−1 and spoke (x+1,y−1). Hence

    C(x), C(y−1), D(x+1,y−1)   partition D(x,y).

In particular adjacent names differ. A spoke (i,i) would force
consecutive supplementary corners and is excluded.

Both banks have the same multiset of names. For a test with both
signs present, each bank must change internally. The two-change
condition forces one change per bank and opposite starting signs
when read in a common physical direction. Thus in positive tile
order the two sign sequences coincide, including the change
position by the multiset equality. For constant signs this is
automatic. As the tests distinguish all names, the two positive
bank words agree position by position. Also the D sets at successive
joins within each bank are disjoint.

[Exact enumeration](../searches/pentagon_bank_coherent.py) and
[transcript](../certificates/pentagon-bank-coherent.txt). Enumerate
all successive slot lists using the join rule and disjoint D sets,
starting with any slot. The nonempty new D at each step bounds
the recursion. Pair any two such lists u,v of the same name word,
including duplicate lists. The supplied end rays are

    (first u, last v), (first v, last u).

The required rays are the spokes and the rays of triples. Delete a
block if one of its required rays has no supplier or one of its ends
is never required. Delete a triple if it needs an unavailable ray.
Iterate to stability. Every actual block and triple survives.

The initial 63 block types and 22 triples reduce to 17 and eight.
Every remaining triple is mixed. Of the 17 blocks six have
nontrivial banks. Enumerate subsets of these six and the eight
triples, requiring exact equality of the sets of supplied and
required rays after adding all whole blocks whose two ends are
required. Require coverage of all ten slots. Adding those whole
blocks cannot remove any coverage or add any requirement. The
actual used types therefore contain an inclusion-minimal feasible
subset. There are six. All computations use finite integer sets
in pinned Python with no seed or resource cap.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_bank_coherent.py

## Four faces in each case

For each minimal subset the transcript gives two triples, two
nontrivial ordered banks, and the ordered rays at which to switch
copy index. The following prescription is checked for every row.

Use two copies of each face indexed by a bit. Each nontrivial
block has the same two-slot list x,y on both banks, with distinct
length names at x and y. The two triple corner lists and the two
T pairs x,y−1 partition the ten corners before copying. Thus all
their angle equations hold at the assumed metric by occurrence.
Together the triples and T's demand eight distinct rays. Two are
the ordered pairs x,y of the nontrivial banks. The remaining six
are closed under reversal, with equal names on each pair. The six
outgoing slots and the four slots from the two banks partition
all ten sides.

Glue whole pairs (i,j) in opposite boundary directions. Change the
copy index exactly when i=j or the unordered pair is {2,9}. Write
b(i,j) for this bit. Both directions agree, and a slot paired
to its own index always goes to the other copy.

For a bank x,y first process its spoke (x+1,y−1). This is a whole
pair or the end of the other nontrivial block, with no cycle of
dependence as checked in the code. With the spoke processed,
side x of copy h continues collinearly into side y of copy
h + b(x+1,y−1) modulo two, since the two sectors sum to π.
Pair this path to the path starting on the other copy of x by
reversing arclength. The equal totals are automatic. The resulting
ray (x,y) therefore has bit

    b(x,y) = 1 − b(x+1,y−1).

The distinct lengths ensure that each interior break now meets a
side interior. Cutting at both breakpoints gives ordinary segment
gluings. Around either full triple the sum of the three ray bits
is even. Thus it produces two circular links with the specified
three corners each. The half-fans have a straight sector opposite
and also have circle links of total angle 2π. All sides are used,
so the resulting compact oriented surface is flat. The Euclidean
universal cover of any component gives a plane tiling with a
rank-two translation lattice, as in [the whole-edge proof](distinct-whole.md).

Other shared length orders, repeated lengths within a species and
shorter additive identities are outside this conclusion.
