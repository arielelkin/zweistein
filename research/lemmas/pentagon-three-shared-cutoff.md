# Short blocks for two pentagons with three shared labels

18 December 2026. Internal proof awaiting hostile review. No priority
claim or new tiling. Uses [the directed sign test](short-sign-cutoff.md)
and the [consecutive supplementary escape](coherent-pentagon-pair.md).

Let two genuine convex pentagons each have five distinct side lengths,
exactly three of them shared, and neither have consecutive supplementary
angles. Suppose that among their seven length labels every equality
of two nonempty lists of at most 160 entries **combined** is a permutation,
allowing repetitions. Then if the pair tiles, it has a tiling with
at most 160 incidences combined per block. If it tiles periodically it
has such a doubly periodic tiling. Both assertions allow arbitrary
contacts and hands. Thus for this class the angular signature and
the indicated short data suffice for both existence questions.
If a consecutive supplementary pair is present the singleton escape
already gives a periodic tiling, without asserting this cutoff.

Equivalently the short hypothesis here is formal rank seven at
combined cutoff 160, under the stated three-label overlap. No lower
bound on physical rational rank is imposed. The cutoff is independent
of both the angles and side ratios.

## Signs

Between the three shared slots consider the three paths on the
pentagon cycle, indexed by the unordered pairs of shared labels.
Use the path with no other shared slot in its interior. Each path
has length the number of corners it traverses. The three lengths
are a permutation of (3,1,1) or (2,2,1). A sign word changing at
four corners has one exceptional corner where it agrees. The ratio
of endpoint signs across a path is (−1) raised to the path length,
negated if the exceptional corner belongs to the path. Conversely
choosing the exceptional corner specifies the word up to reversal
of every sign.

If path parities coincide between the two pentagons, the two
exceptional corners may be chosen anywhere in corresponding paths.
Indeed the three shared ratios coincide, so a global reversal on
one pentagon makes the signs on all shared labels identical. Take
tests covering all corners this way, at most ten tests by selecting
one for each corner. Every short block with equal bank lengths
passes the sign test because both lists use the same multiset.
Thus the basic 2t bound suffices.

Otherwise the parities differ on exactly two paths, since each
pentagon has odd total length. Now the exceptional corners can
be chosen arbitrarily on these two paths, one in each, in either
allocation to species. The same ratio check works. Choose tests
covering every corner of those paths, at most eight tests since
the third path has at least one corner per pentagon. The corners
always changing are precisely those in the remaining path on
each species.

## Free arrows

Consider the directed weakening in the cited test. An interior
side state of a directed walk has both endpoint corners always
changing, hence is strictly internal to the remaining path.
That path has the same parity on both species. If even it has
length two on each. In this case each species has just one
possible internal slot. Defer this case.

If odd, there are either no internal slots, or two **adjacent**
ones on just one species. Indeed both paths of length three
would leave (1,1) on both sides, contrary to different parities.
The two adjacent slots have opposite signs, so a sequence of
interior states must repeat the same slot. Three such states in
succession are impossible. At a join of that slot with itself,
two different endpoint angles summing to π would give consecutive
supplementary angles. Thus the same indexed endpoint occurs twice
and its angle is right. Two such joins on opposite ends of a
state would again give consecutive supplementary angles. The walk
therefore has at most three arrows, including the two ends.
Consequently 2+2·3+4·2t ≤ 160 suffices.

## Even remaining path

Write the cycles, choosing hands as needed, as

    A = U X V P W      B = V Y U Q W

where U,V,W are shared. Denote the top corners WU,WP,PV of A
by a,c,d and UQ,QW,WV of B by b,e,f. Use all five sign tests,
indexed by their pairs of agreeing corners

    (a,f), (c,b), (d,b), (c,e), (d,e).

Always take U,V positive, so X,Y are negative. W is positive on
the first test and negative otherwise. P and Q also take both signs.

A good physical star has zero walk excess on every test.
At such a star at most one gap agrees per test, and the presence
of any agreeing tile gap on any test forces a full triple or
two-corner half-fan by the turn sum. In particular no top corner
can repeat. Call a block ordinary if finite and complete, with
at most 160 incidences and exactly two block changes per test.

Consider consecutive interior states in a free path. These states
must be X or Y. At their two-native junction there is a transverse
ray with starting labels among U,V. The following alternatives hold
if the transverse block is ordinary and the star at the endpoint of
its shorter starting side (common endpoint if equal) is good.

* Equal states are impossible. The joined ends of X with X, or Y
  with Y, must be the same indexed endpoint since consecutive
  supplementary angles are excluded. Thus their transverse sides
  match whole and repeat a top corner at the far end.
* Different transverse labels are impossible. The ordinary block
  uses the same multiset on both banks. If any test shows both
  signs on one bank then each bank has an internal change, in
  addition to the change across the starting ray after bank
  multiplication. Thus all sides in the block have the same signs
  as U,V. The shorter starting side ends at a T with a universally
  agreeing same-bank gap and a top corner agreeing on some test,
  impossible.
* Therefore X joins Y and the transverse seam is U/U or V/V.
  Call this an aligned join.

Suppose two successive joins between interior states are aligned
with good far stars. This uses one seam of each kind. Both pairs
of bottom angles at these seams sum to π. Consequently

    a+b+c+d+e+f = 4π,

writing corners also for their interior angles. The two far stars
involve respectively a,b and d,f. At least one is a full triple,
since if both were T's we would have c+e=2π.

At a full triple with a,b the third corner must be e. Indeed a
and b already use up the first three tests, so the third is either
e or a bottom corner. But the latter has constant signs on its
two sides. Across the ray of W its neighbor must have W's sign
on each of the first three tests to avoid an extra agreement
after bank multiplication. This is impossible. At a full triple
with d,f the same argument applies with the first test and both
tests containing d, forcing c. Thus in either case

    a+b+e = c+d+f = 2π.

## Periodic alternative from two aligned joins

Take one A and one B in the displayed boundary orders, and glue
U to U and V to V in opposite boundary orientation. The result
is an annulus (two disks joined on two disjoint boundary arcs).
The X,Y boundary has two straight joins. The other boundary is
a four-edge cycle P,W,Q,W with corners in order

    (d+f), c, (a+b), e

starting just before P. Use two such annuli and identify their
four-edge cycles by the reversing isometry of boundary length
that matches P to P and Q to Q exchanging endpoints, swapping
the two W edges. Each join now has total angle 2π. Finally match
the two straight boundary circles in opposite boundary order,
using their identical X,Y lengths. All links are circles with
angle 2π. The connected compact oriented flat surface develops
on its universal cover to a doubly periodic plane tiling as in
[the coherent cases](coherent-rank-eight.md). Each seam is a
whole match, so this also meets the block bound. The prescription
is conditional on angle sums and gives no specific metric example.

## Accounting without an a priori block bound

Assume these angle conditions for the annulus do not hold. Use
the square graph in the short sign test. Let B₀ count complete
blocks with more than 160 incidences, and E₀ exceptional blocks
(incomplete or unbounded), with E₀=O(R). All other blocks cost
at least 10 changes across tests by the permutation hypothesis.
Hence, writing X₀ for total walk excess, D₀ for total changes
on oversized and exceptional blocks, and P₀ for the number of
remaining blocks failing ordinariness,

    D₀ + X₀ + 2P₀ ≤ 10 B₀ + O(R).

Use both banks on every oversized or exceptional block, with
the included incidences split into contiguous strings. There
are at most 2B₀ + O(R) strings by the boundary collar estimate.
Cut these strings at all h nonfree adjacencies. As in the
directed test, h ≤ D₀+X₀+O(R) because each adjacency costs a
change or uses its own interior T walk excess. For the resulting
free paths mark joins between interior states where the transverse
block is not ordinary or the far star is not good, including
missing stars. The number m of marks satisfies

    m ≤ 2(B₀+P₀) + 5X₀ + O(R).

Indeed a transverse ray uses one end of its block. Charge each
bad far star by the top corner on the shorter starting tile
(choose either at equality). Such a corner occurrence is used
at most once, since it is on a unique U or V side and specifies
its opposite endpoint. At a bad star with k native corners,
the excess on all tests together is at least one and at least
k−4 by the turn formula. Hence k is at most five times that
excess. Missing walks are confined to a fixed boundary collar,
as the charged corner is within one transverse side of the join.

A free path with l states has at least l−3 joins between interior
states. Two consecutive unmarked such joins would give the
annulus. Thus l ≤ 4 + 2 times the number of marks on this path.
For total incidences n on the oversized and exceptional blocks,

    n ≤ 4(2B₀ + h) + 2m + O(R) ≤ 152 B₀ + O(R).

Since n ≥ 161 B₀, we have n=O(R). The clean disk and periodic
arguments of the short sign test give the claimed bound in both
cases, finishing the proof. Other label overlaps and further short
equations are outside this result. No decision for the finite
signature list is implied.
