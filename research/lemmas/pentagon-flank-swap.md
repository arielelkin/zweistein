# A compulsory swap at a far half-fan

18 December 2026. [Independent review](../reviews/pentagon-flank-swap.md) passed under the cited hypotheses. No priority
claim or new metric witness. Uses the [short sign count](short-sign-cutoff.md)
and [common flanks](pentagon-common-flanks-cutoff.md).

Take two genuine convex pentagons whose length cycles in some hands
are

    P = C D A X B       Q = A Y C D B.

Letters denote six distinct lengths. Equivalently this is the pair
AXBCD and YABDC up to reading direction and starting slot. Assume no
consecutive supplementary angles and no equality of two nonempty
length lists with at most 2000 entries combined except permutations.
Every tileable such pair admits a tiling with at most 2000 combined
incidences in each block. Every periodically tileable such pair admits
a doubly periodic tiling with the same bound. These existence claims
allow unrestricted contacts and reflections. Thus finite angular and
short equality signatures suffice here. The finite list is undecided.

Number corners 0 through 4 by the slot just before them. The signs in
alphabetical order ABCDXY, and corresponding agreeing corners, are

    +++---    P4 Q4
    +-+-+-    P2 Q3
    +-+---    P3 Q3

Each test changes four times around each tile. Use ordinary blocks,
good stars, free joins and interior states as in common flanks with
the new cutoff and tests. At each join of interior states require
the transverse block ordinary and **both** starting sides' far stars
good. Transverse starting labels agree in sign on every test.
Therefore if the labels differ, both banks of that transverse block
use only those same signs throughout, by the permutation and two
changes argument. Both starting sides end at internal T's, so both
their far corners must always change.

The interior slots are P's D and Q's Y, both always negative, and
Q's C, always positive. A string of interior states using C therefore
uses that slot alone. Three consecutive C's are impossible since
an equal-slot join must use the same end twice to avoid supplementary
consecutive angles. It would take two consecutive right angles.

For D and Y the transverse sides are A,C. At D both far corners
P2,P4 agree somewhere. Hence every join involving D matches its
flank whole. It cannot join D, since repeating the same far corner
would violate goodness. Thus any D with two unmarked neighbors
joins Y at both flanks, giving

    P0+Q1 = P1+Q0 = π

where corners in equations stand for angles. Three consecutive Y's
alone are impossible by the same right-angle argument as for C.
Consequently any four consecutive unmarked interior joins force
these two angle identities, by inspecting the inner three states.

## The A join

Its good far star contains P2,Q4 and thus is a triple or two-corner
half-fan. In a full triple, tests 1 and 2 have an agreeing tile
corner already. Along the B ray the third corner must face B with
a side positive on test 1 and negative on test 2. Along the X ray
it must have the opposite signs on those tests. Only B and X,
respectively, meet those specifications. The third corner is P3.

This yields the periodic alternative. Glue C/C and A/A with opposite
boundary orders, forming the annulus with straight D,Y boundary as
in common flanks. On the other boundary the order starting at the
A join is X,B,D,B. The A join is complementary in a full turn to
P3, and the C join is complementary to Q3 by summing all angles.
Glue two copies of that boundary reversing each X and D between
copies and swapping the B edges. Match the straight boundaries in
opposite order. As in the cited proof all links are flat, giving a
whole-edge doubly periodic tiling.

Suppose instead the A join has a far half-fan. Its outside sides
B of Q and X of P are consecutive along a bank of a block H.
Require H ordinary and the stars at the other ends of these two
sides good. The bank changes on test 1, but B and X have the
same negative sign on test 3. If any positive test-3 label occurs
on this bank, both banks have internal changes on that test.
There can be at most one per bank. At the other ends of B and X
the respective corners Q3 and P3 both agree on test 3. Therefore
extending the two-side segment on either end requires a bank change
there on test 3. It remains to rule out even a one-sided extension.

On test 1 the two banks of H must each have just one change,
with no end changes. Thus their first labels have opposite signs
and their last labels have opposite signs. The same holds on test
2. Read along B then X. Any extensions to the B side have signs
(+,-) on those tests, hence are B again. Any extensions on the X
side have signs (-,+), hence are X again. Both choices keep test
3 negative and are impossible by the preceding good-star argument.
Thus the bank is exactly B,X. By permutation and absence of an
internal simultaneous breakpoint the opposite bank is X,B.
Its X side faces Q's B at the first end. It could have either P2
or P3 at that end. If P2, its other end is P3, impossible at the
interior T on a bank whose two labels agree on test 3, provided
that opposite T star is good. Require this also. Thus at the first
end P3 meets Q3, contradicting goodness since both agree on test 3.

## Count of failures of the requirements

Assume no periodic alternative from a full A join. With b,p,d,x as
in common flanks the sign count gives

    d + x + 2p ≤ 6b + O(R).

Cut oversized and exceptional banks into at most 2b+d+x+O(R) free
paths. On interior joins mark failures of the primary requirements
and, only after a matched A join with good far half-fan, the
additional H requirements. The opposite T is checked only after
proving that H is the two-by-two swap. Missing local walks cost
O(R), since the charged corners are within three side lengths.

A failed primary block costs one end, at most 2(b+p)+O(R) total.
A failed H block costs one test-1 bank change uniquely identifying
that half-fan and the original matched A side. There are at most
d + 6p + 6b + O(R) such changes since the total excess on small
nonordinary blocks is at most 6b+O(R). A failed star of k native
corners can receive at most 2k primary charges through its incident
side ends. It can receive at most 2k secondary charges through the
same ends leading to a far half-fan with unique transverse A.
Finally an opposite T of a two-by-two swap can identify only one
original half-fan. Since k is at most five times its positive walk
excess, these counts give for total marks m

    m ≤ 8b + 8p + d + 25x + O(R) ≤ 158b + O(R).

At most three unmarked interior joins occur consecutively. A path
with j marks thus has at most 6+4j sides, counting its two ends.
For total oversized and exceptional incidences n,

    2001b ≤ n ≤ 6(2b+d+x) + 4m + O(R) ≤ 680b + O(R).

The clean disk limit and periodic replication in the short sign
test finish the proof. Other length overlaps and extra relations
are outside this claim.
