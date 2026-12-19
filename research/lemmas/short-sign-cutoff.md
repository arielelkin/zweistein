# A finite sign test that cuts off unbounded banks

18 December 2026. The [initial review](../reviews/short-sign-cutoff.md) and
[formal rank audit](../reviews/short-sign-cutoff-metric.md) confirmed the argument. Analytic,
no novelty claim. Uses [block sign variation](block-sign-variation.md)
and [finite angular signatures](finite-angular-signatures.md). This
extends the mechanism of [winding and blocks](winding-and-blocks.md).
No monohedral classification or lower mixing bound is needed here.

## Test

Fix the indexed side counts and the finite angular signature, with cutoff M.
Use t ≥ 1 assignments of signs ± to the native slots. Require

1. On every species each assignment has at least four cyclic changes.
2. On any two lists of native slots with equal length totals and at most
   2t slots **combined**, each assignment has at least two cyclic changes
   when read along the first list, then backwards along the second with
   signs negated. Both lists are nonempty.
3. At each possible native star in the signature (full 2π or half π),
   at least one tile corner has its adjacent signs agreeing on some
   assignment, **or** the sum of exterior turns there is at least 2π.

If a tiling exists, there is one with at most 2t sides **combined** in
every block. If a periodic tiling exists there is a doubly periodic one
with this same bound. All contacts and hands are allowed. The signature
consists of the two kinds of angular equalities and length tests in item
2. Hence for any fixed bound on t this class admits a computable finite
reduction preserving both existence claims. In particular these tests use
no large length coefficients, even in hypothesis 2. They concern only
signs and can be enumerated as a finite Boolean problem.

Condition 3 only needs checking at full triples and two-corner half-fans.
One may restrict it to stars demonstrated possible by any additional
necessary condition for a purified witness. Repeated copies of an indexed
corner must be allowed. A stronger, simple condition is that each corner
can agree somewhere. A weakening using a directed graph is given below.

## Proof

Choose an angularly purified tiling, doubly periodic with periodic labels
in the periodic case. Use the full plane graph in a square of side R
from block sign variation, with all slots and one edge per incidence.
An exceptional block is incomplete (some incident tile omitted) or
unbounded. There are O(R) such blocks. Every other block is complete.
Let b count all blocks in the graph. Use the cyclic orders from the
interval contraction, with a sign multiplier + on one bank and − on
the other. Write D for the total number of block gap changes over all
t tests, and X for the sum over all tests and walks of the excess

    # unchanged gaps − (2 − Δ/π),

where Δ sums the tile turns along the walk. These excesses are nonnegative
integers by the parity argument of block sign variation. Its Euler count
with item 1 gives

    D + X ≤ 2tb.

Call a block short if complete with at most 2t incidences. Its block
changes already contribute at least 2t by item 2. Indeed the rotation
goes along one bank and back along the other.

We claim that **every** block gap on every other block costs at least
one, apart from O(R) gaps altogether. A gap changing on some test costs
one from D. For the other gaps use X. Each interior physical star gives
a distinct walk in this full graph, with all its block and tile gaps.
In fact paired native rays are successive across the two banks at
the end of their block, and at a half-fan the outside native sides are
successive along one bank. The successive corner gaps then close the
walk. For stars a distance greater than twice the maximum diameter from
the square boundary all these incidences are present. Only O(R) tile
gaps remain by packing, hence O(R) block gaps, since walks alternate.
On a physical star with Δ ≥ 2π a single test pays from its excess
for every block gap universally unchanged. On the other physical stars,
choose the test from item 3. Its tile agreement pays for the subtraction
of one, leaving at least the number of universally unchanged block
gaps. No excess is used twice. This proves the claim, even when several
long blocks end at the same star.

If a block has n included incidences it has n cyclic gaps. Thus

    Σ_complete long (n − 2t) + Σ_exceptional n ≤ O(R).

In particular the total number of sides included on all these blocks
is O(R), since n ≤ (2t+1)(n−2t) on the first sum. Any side on an
unbounded or too large block in a doubly periodic witness would replicate
with positive quadratic density, impossible. In the general case choose
expanding disks without any such sides by packing. Pass to a plane limit.
The bounded blocks on these disks imply a finite set of relative isometries
at positive side contacts by prefix subtraction. Equivalently a positive
contact in the limit persists on smaller subsegments by compactness, and
its bounded opposing side lists pass to a subsequence with the same
common endpoints. New simultaneous endpoints can only split these blocks.
This gives the required bound everywhere. The angular purification
persists in this limit by the zero-weight merging argument of finite
angular signatures.

The transfer theorem there uses only the preserved stars and these short
block equalities. There are no line laps to check. The periodic transfer
uses the finite quotient. For prescribed t, enumerate signatures and
assignments and choose one algebraic realization per passing realizable
signature by the semialgebraic tests there. This works even if a species
is missing. Repeated identical sign tests can also be deleted, using
the smaller cutoff in item 2, so t ≤ 2^(p−1) suffices for the union
of these classes with p total slots (global sign reversal is immaterial).

## Two-dimensional illustration

Suppose a real plane of slot assignments restricts with rank two on
each species, every slot evaluation is nonzero and consecutive evaluations
are never negative multiples. Suppose every generic assignment has at
least four changes on each species, and all assignments balance equal
length lists through 2m combined slots, where m is the number of distinct
projective slot evaluations. Then take t=m, one generic test per interval
of the projective circle cut by their kernels. A cyclic sign pattern is
defined up to global reversal. Every corner can agree on some test and
every balanced short block contains both signs after bank multiplication.
Thus 2m suffices without assuming balance on longer blocks. In the resulting
tiling every block now balances the whole plane, so the subsequent winding
argument applies with that plane (its actual use of rational linearity in
the sign counts is only through block balance and physical perturbation).

## Directed graph weakening

Drop item 3. On the directed native side states (each slot in both
directions) draw an arrow for a transition on a bank through a two-corner
half-fan of the signature if both extreme sides agree with each other on
every test and **each** corner changes on every test. Let a be the
maximum number of arrows of a directed path if this graph is acyclic.
Increase the cutoff in item 2 to

    B = 2 + 2a + (a+1) · 2t.

Then the same conclusion holds with B replacing 2t, and the same finite
reduction for fixed counts and bounded t.

Indeed on a complete long block the n−2 same-bank gaps at interior T's
all cost one as before except possibly at arrows. For a two-corner
half-fan with no agreeing tile test and universal same-bank agreement
the transition is an arrow. Each consecutive string of arrows has
length at most a. Thus at least (n−2−2a)/(a+1) gaps cost one. Only
O(R) gaps in aggregate can be missing their interior-star walks, and
the arrow test itself uses actual stars even there. Ignore exceptional
blocks in this estimate, subtracting their budget 2t·O(R). It follows
that Σ_complete long (n−B) ≤ O(R). For exceptional blocks on the
two banks, the included sides come in O(R) contiguous strings in total.
Indeed each broken adjacency has an included tile in a fixed boundary
collar and each exceptional block can supply at most two first strings.
The same arrow argument on these strings bounds their total size by
O(R), since the cost left after complete blocks is O(R). The limit
and transfer steps are unchanged.

Neither test controls signatures for which no such assignment family
exists, or arbitrary cycling through the residual arrow graph.

## Short rank corollary

Write p for the total number of indexed sides. Quotient the real space
on their formal symbols by the span of true equality differences with
at most 2p slots **combined**. Call the quotient V, its dimension q,
and the two species spans E,F.

**If q ≥ 8 and dim E, dim F ≥ 5, then the 2p cutoff suffices for both
existence claims.** No lower bound on the actual rational rank of the
lengths is required. This is a finite signature criterion even if long
equations bring the true length rank far below eight. All assumptions
are checked by rational linear algebra.

Indeed put three moment rows on each species as in
[cyclic moments](cyclic-moment-rank.md). Each row in V is the sum of
the corresponding side symbols with coefficients from one coordinate
of a_i (1, cos θ_i, sin θ_i), where the directions are distinct in
cyclic order and a_i are arbitrary positive weights.

For each independent pair of side symbols of the same species pass to
the quotient by that pair. The two species images there have dimensions
at least three, with sum of dimension at least six (meaning the
dimension of their linear span). One can select three symbols of each
making six independent images. To see this, project the first species
modulo the second. If this gives at least three dimensions, choose
three independent projected symbols then take any three independent
from the second. Otherwise take a basis of that projection from the
symbols and extend to three independent first-species symbols before
projecting modulo the second. Their span intersects the second in
dimension three minus the projection rank, leaving at least three
available dimensions there. For weights one on these six and zero on
the others the moment rows are independent modulo the pair, since
three distinct circle points are affinely independent. Hence a nonzero
minor polynomial gives the same conclusion for generic positive weights.
There are finitely many pairs, so one choice works simultaneously.

The annihilator of the six rows has dimension q−6 ≥ 2. Restrict to a
generic two-dimensional subspace there. Every independent pair under
consideration still gives independent evaluations by the same nonzero
minor argument, now on the two spanning functionals. Every side symbol
is nonzero since true lengths evaluate it positively. Any dependent
pair consists of positive multiples for the same reason. Under the
stated bounds each species has rank at least two, so each slot belongs
to an independent pair and is visible.
Thus no consecutive
evaluations are negative multiples. The moment equations imply four
or more changes for every nonzero restriction by chord separation as in
the cited proof. The two-dimensional illustration applies, since m ≤ p.

This corollary imposes no claim that the resulting tiling has a period.
It supplies a computable finite list preserving the two existence
questions on the stated class even when no tiling of either shape alone
has been ruled out.

## Consequence for one formally free pentagon

Continue with q ≥ 8, dim E, dim F ≥ 5 at combined cutoff 2p.
Suppose one species is a pentagon and neither tiles alone. Then
tileability implies q = 8, the partner has six or seven sides, and
a doubly periodic alternative exists.

Here are the details for using the prior rank-eight arguments with
a formal quotient. By the corollary choose a tiling with every block
having ≤ 2p incidences. In that tiling **every** element of V* balances
**every** block. Hence block sign variation applies on V*. In particular
the codimension test of [cyclic moments](cyclic-moment-rank.md) gives
q ≤ 8 by imposing the six moment constraints. In using that test, mixed
blocks are already abundant in this same tiling. Indeed by singleton
exclusion both species occur in every disk of sufficiently large fixed
radius, hence a path in the disk gives a mixed contact, and its block
has bounded diameter. Use disjoint enlarged disks to count them.
Thus the mixed-walk proof there does not have to change tilings to find
mixed blocks. The physical length assignment belongs to V*.

Take the plane of generic moments in the corollary. Now every assignment
on the plane has exactly four cyclic changes on each nonzero restriction
by variation, since neither singleton tiles. The proof of
[winding and blocks](winding-and-blocks.md) applies from this chosen
tiling, retaining only bounded blocks in clean disks and stabilizing
exact indexed patches, so all block sums still hold in V. This gives
the coherent fixed hands and independent adjacent evaluations required
in [the rank-eight analysis](coherent-rank-eight.md).

For clarity, the following verifies the uses of independence in that
analysis. Equal side lengths coincide exactly in V by the two-term
tests, and the same holds for any equality of up to four terms in
total. In [the two pentagons argument](coherent-pentagon-pair.md),
the intersection of E and F has dimension two, and if two labels
are shared, the eight distinct symbols are independent, ruling out
any one-against-two sum. In [the higher-partner count](coherent-higher-partner.md)
three partner slots independent modulo E exist, and a one-T block
must involve a slot outside the resulting eight basis labels. All
subsequent whole matches and label counts are physical. In
[the hexagon argument](coherent-hexagon-partner.md), dim F ≥ 5 permits
at most one repeated label on the hexagon, of multiplicity two. When
there are eight distinct labels they form a basis, and the alternating
sign test is valid by block balance on V*. When nine labels have the
one-T relation, every two-T block equation holds in V and is therefore
a multiple of it, which suffices for the swap test. No longer formal
independence enters the closing torus constructions. They use the actual
lengths and angles. This gives the stated implication without any claim
that q is the rank of the physical lengths over the rationals.
