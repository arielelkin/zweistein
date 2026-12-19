# Transporting sign tests by parity at native corners

18 December 2026. Draft pending review. Uses the [short sign count](short-sign-cutoff.md),
[angular signatures](finite-angular-signatures.md), and
[cycle cancellation](pentagon-complement-cycle.md). No novelty or
specific tiling claim.

## A sign test using angle relations

Assign a bit m to each indexed native corner. Require even total on
each polygon and on every full or half native star in the purified
angular signature. Give all length labels a second, arbitrary, bit
function u. There is a signing in every purified plane tiling for which

* the change bit at a tile corner between labels i,j is
  m(corner) + u(i) + u(j) modulo two,
* comparisons within each block before bank multiplication are just
  comparisons of u.

Indeed planarize the tiling at all native vertices and take the
midpoint of each elementary side segment. Join successive midpoints
around each tile through its interior by the edges of a medial graph
(use arcs slightly inside the tile at flat corners). The faces are
the inner polygons and the regions around original vertices. Put the
corner bit on each such edge, using zero at a flat. Each face has
even sum by hypothesis. This locally finite plane cellulation has
zero sum on every finite closed walk by decomposition into simple
cycles and summing over enclosed faces. Integrate along paths from
one midpoint to give a bit at every midpoint. These bits are constant
along each native side by the flat rule, hence on each block by
positive overlaps. Adding u gives the asserted signs.

This signing need not itself be periodic. The Euler count in the
cited proof uses only occurrence signs. A periodic tiling still
replicates any forbidden physical block. In particular any number
of such tests with four changes per tile can be used, since a
permutation block pays two changes on each test.

## Five common lengths with complementary adjacencies

Take genuine convex pentagons P=AXBCD and Q=XCABD with five distinct
labels, excluding consecutive supplementary angles (which give a
periodic singleton). Use unrestricted contacts, hands and omissions.
For each admissible m integrate it separately around the two words
to get label potentials r,s, so the adjacent differences give m.
Let G be the vector space of discrepancies r+s modulo constant bits.
It is computable by binary linear algebra. Use representatives of
weight at most two.

**Claim.** If G contains a weight-two element, assume all equalities
on at most 2500 combined slots are permutations. Then tileability
and periodic existence are determined by these label identities and
the finite angular signature. This includes every G of dimension
at least two, since two distinct singletons sum to a pair. No
numerical bound on physical block sizes is asserted.

By relabeling assume the weight-two support is X,B. Indeed one of
the two cycles has the pair adjacent and one can exchange cycles,
rotate and reverse to obtain the displayed form, since their edge
sets partition the complete graph on labels. Choose m witnessing
the discrepancy and adjust constant bits so r+s is exactly supported
on X,B. Use two choices of u so the effective signs r+u and s+u
on the words are as follows in displayed slot order.

    AXBCD    XCABD
    01010    01010
    01011    01011

Here each row gives one test. In the first row the P signs read in
Q label order are 11000, differing from 01010 exactly at X and B.
The same discrepancy is preserved by flipping D in the second row.
On either species the first test agrees only at corner 4 and the
second only at corner 3, numbering corners by the preceding slot
from zero. The only possible interior bank states of free paths
are the second and third slots in each word. Here a free join
is a two-corner half-fan changing at both tile corners on both
tests with the two bank sides agreeing on both.

Use good stars (zero excess on both tests) and ordinary blocks
(complete permutations with two changes per test). Require each
transverse ray joining interior states to begin an ordinary block
with both starting sides' far stars good. At a join using an outer
flank (first or fourth slot) a whole match is forced. Indeed the
transverse signs agree on both tests, so an ordinary permutation
block has no interior bank change on either test. With unequal
labels the outer flank ends at a T where its far corner, 4 or 3,
agrees somewhere, impossible.

Each interior state has one outer flank. Two outer flanks cannot
join. Their labels A,C on P and X,B on Q are all distinct, and
repeating one repeats its agreeing far corner. Thus in a simple
cycle of accepted transitions every join is outer to inner,
by counting exactly one outer flank per state. The forced matches
viewed from the outer to the inner flank are

    P X → Q C → P B → Q A → P X.

For example P X on its A flank meets the A side of Q C, and Q C
on its X flank meets P B. Any traversal follows this cycle or its
reverse since every vertex uses one flank of each kind. Hence all
cycle counts are multiples of w=A+B+C+X. Its length dominates every
label, including D by closure. This argument requires no assertion
that these cycles actually occur.

## Accounting and transfer

Write b for complete nonpermutation blocks, p for complete
nonordinary permutation blocks, d for signed changes on the b blocks
and exceptional blocks, x for walk excess. Then

    d + x + 2p ≤ 4b + O(R).

Use both banks of the b blocks. Cut at nonfree joins (at most
d+x+O(R)) and mark interior joins failing the transverse requirements.
Their count is at most 2(b+p)+10x+O(R), by charging a failed block
end or one of at most 2k incident native side ends at a failed
k-corner star, with k≤5 times its positive walk excess. Missing walks
cost O(R). Cutting also at marks leaves at most 48b+O(R) paths.
Remove their two end slots when present and erase simple cycles
from each remaining state walk on eight states. At most 480b+O(R)
residual slots survive.

For a nonpermutation block with h residual slots the bank difference
is r'−s'+jw in multiplicities, with r',s' the two residual lists.
The length estimate gives |j|≤h. Thus there is a nonpermutation
equality on at most 5h slots, with both lists nonempty by positivity.
Already a cutoff of **2500** forces h>500, giving b=O(R).

As in cycle cancellation use rooted graph transfer at every fixed
depth, and in a doubly periodic source use replication and
[strip transfer](bank-strip-transfer.md). These prove the claim
with no periodicity requirement on the constructed bits.

## Remaining signatures

Only G zero or generated by a single singleton can remain outside
the test. The [small table replay](../searches/pentagon-corner-parity.py)
also checks all 35 two-dimensional subspaces by a different test.
The 25 choices of one agreeing gap in each word give every nonzero
discrepancy. Taking all choices in one such plane leaves at most
two adjacent interior slots on one species and none on the other.
Each surviving slot has a flank with agreeing far corner. The same
outer-flank argument then rules out any simple cycle because that
flank cannot match another state's flank without repeating its
agreeing far corner. This optional calculation is not used above.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-corner-parity.py
