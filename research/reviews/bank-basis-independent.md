# Independent audit of the endpoint and rank-four bank proofs

18 December 2026. **Verdict valid for both statements.** Reviewed
[basis endpoints](../lemmas/bank-basis-endpoints.md) and
[rank-four extension](../lemmas/bank-basis-rank-four.md). I found
no defect requiring repair. The conclusions assume a genuine convex
pentagon A and n-gon B with n ≥ 6, neither tileable alone, and rational
rank at least nine among the joint native lengths. Both hands, all
partial contacts, and arbitrary B angles and dependencies are included.

The first proof excludes any plane tiling if A has five independent
lengths or passes both stated tests on its own angles and lengths.
The second requires a rank-four A in any such tiling to have the
listed Cairo exception up to reindexing and reversal. This audit
does not review any separate treatment of that exception.

## Geometry, counts and limits

I tried allowing a T to spend on its own straight line and on several
spokes. Each side has exactly one bank block. At a T the straight
sector determines its interior block, and all comparisons between
the k native sectors give block endpoints on other rays. Only the
first block gets that T's unit increment. A mismatched block cannot
have an equal end, since the two equal first sides would constitute a
whole block. A side on such a block can have one or both endpoints
interior to the block. Neither endpoint can give a whole-side match
on that side. Thus the split between matched and mismatched credits
is exhaustive even if the same tile gives other credits on the other
rays of a T.

Cancellation leaves 3Σk−10F−5H, where F counts full stars and H
counts T's. A j-gon contributes 3j−5(j−2) = −2(j−5). The bounded
packing count in a fixed collar handles boundary errors even when
the block itself is very long, because the proofs debit local end
comparisons and spend only bounded-distance increments.

I checked the terminal dimension argument against the
[area proof](../lemmas/area-signature-obstruction.md). From a linear
bound on deep T counts one takes arbitrarily large translated disks
without deep T's. Since consecutive bank breakpoints have gaps at
most a tile diameter, any block with more than the stated bound near
the middle would have a deep T inside the disk. In the limit a point
inside two touching sides has a neighborhood filled by those tiles.
A gap in the approximating contacts there would allow a third tile
in a subsequential limit, impossible. The bounded lists therefore
persist at each contact, allowing additional simultaneous endpoints.
For each rational-linear assignment the two lists have equal assigned
sum and bounded partial sums. Coordinates can be reset independently
on every block for taking differences. The dimension test in §§2–4
requires just bounded differences with the prescribed native sums.
No cycle condition on arbitrary hypothetical bank paths is needed.
Relative density follows separately for each species from compactness
and the other species' singleton exclusion.

## Endpoint proof

A one-T equality using any B slot must use an unmarked one, since a
cancelled marked positive term could cancel only one equal negative
term and the remaining term has positive length. Its two endpoint
half-charges cannot meet a matched trivalent star. Pure A one-T
blocks use only their own middle T star if necessary. A zero-mismatch
trivalent walk avoiding all unmarked incidences is either entirely
in A or in the marked paths of B, since the label sets are disjoint.
The first test excludes the former. The marked paths have no odd
closed walk. At least one B slot differs from all marked labels by
[shared span](../lemmas/bank-length-deformation.md), which uses
neither block boundedness nor an area obstruction.

I checked the limiting b=4 case by cutting the B cycle at one
unmarked slot X. Eligibility there requires a two-step walk solely
in the marked subgraph, starting at an adjacent marked slot and
terminating at the marked copy X' of its label. An A step cannot be
inserted because the starting marked label and every marked successor
are foreign to A. If both endpoints qualify then their neighbors
must be connected by marked steps through X'. Hence the entire path
of length n−2 between those neighbors after deleting X is marked.
Backtracking from one neighbor would require distance two from the
other and simple paths from both require length four. In particular
for n ≥ 7 no such double use is possible. Together with one slot
differing from every marked label the saving is at least two.

For n=6 and a repeated marked label, a simple two-step return makes
the equal slots opposite. The three consecutive angles in the walk
give turn 180, so the two opposite edge vectors cancel. I checked the
reduction to the [two-face torus](../lemmas/branching-hexagon-new-chirality-collapse.md#direct-periodic-witness-from-equal-parallel-opposite-sides),
whose premise is just that equality of directed vectors up to sign.
If there is only backtracking, the duplicate is adjacent. Ignoring
its loop leaves two five-cycles sharing at most one label, even if
the other unmarked B side is shared. Thus one loop occurrence per
B bounds all these trivalent deficits. The other unmarked side alone
can pay the remaining one-T deficits because all remaining B labels
are independent modulo A. This counts at most two per B without any
assumption about how often either event occurs.

## Rank-four proof

Since b ≥ 5, adding two per unmarked side preserves a nonpositive
bulk coefficient. I tested trivalent mixed stars even with multiple
shared slots. At m=0 there are two A-to-B matches each providing one
unit, exceeding the requirement 1+2/3. At m=1 at least one of the
two unlike-species rays is still matched. The corresponding credit
suffices. A charged short-block endpoint in the five-distinct case
uses two A sectors, so at m=1 both other rays of a mixed star are
matched to B. At m ≥ 2 the third B sector and both charged A sectors
have weight at most zero. A two-corner T charged by a short block has
an unequal spoke on precisely that A pair. Larger T's cover all
outgoing charges from m and still leave at least two. These checks
separate the use of T costs from their straight-line increments.
With any unmarked side in a t=1 block, at least one end contains B,
so the block deficit plus the one possible pure A request fit its
two credits. For t=2,3 both end requests fit.

A nonadjacent repeat in A has a triangle on three consecutive
corners. Their complementary pair would be consecutive supplementary,
contrary to singleton exclusion. With an adjacent repeat the three
weight tests of the [pentagon budget](../lemmas/pentagon-fault-budget.md)
depend only on A. I replayed their independent exact integer audit.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/fault_bank_charge_exact.py

The replay gave 17 flat, 3 full and 231 swap tests, 42 visits and
63 discarded branches, and exactly the two readings of the Cairo
word. I checked that both senses of each corner and both possible
remote corners are included. For t ≤ 3 and no unmarked sides the
independent length classes permit only a two-against-two exchange.
A pure A request forces all four sides to be A. A two-corner equal
spoke in such a swap requires b,e, using labels y,z on the bank.
A three-step walk between y,z must pass through the loop with angles
b,a,e and cannot total 360. Otherwise both two-corner T spokes
differ and the swap test splits their remaining funds between the
ends. A T with at least three corners suffices by itself.

For five distinct lengths a failed second test forces two copies of
one right corner, since using opposite spoke endpoints gives excluded
adjacent supplementation. The sole A dependence is therefore X=2Y.
With marked B included, a four-term equality can have only zero net
multiplicity vector by parity and size. Five terms require precisely
one copy of the relation after cancelling one pair. This excludes
a pure A request outside X,Y from the t=3 case.

I tested the short-block charging choices with both possible middle
right corners. For nonadjacent X,Y no pure A single-mismatch
trivalent walk can join them. A non-backtracking three-step path
would use three consecutive corners. For adjacent X,Y a middle a
gives b,h at the charged end, excluding the common corner a needed
for a backtrack. A middle h gives b,a at one end and a,a at the
other, requiring respectively a+2b=360 and 3a=360 for a backtrack.
A unit charged at b cannot recur in a trivalent star, since each
charge needs a separate b and a separate Y sector. Two unit charges
at the a end would already require 3a=360.

When both equations hold the weights on a,b pay the two possible
backtracks. A p sector cannot touch a half-charged ray, so a
trivalent star with one p can have at most one such charge and
with two p's none. For the residual one-mismatch A walks containing
p, the backtrack uses either three equal corners or a repeated corner
and its neighbor. Substituting h=90, a=b=120, g+j=210 gives g=120
for ggg, or g=60,j=150 for gjj. The reverse 150,60 gives prohibited
j+b=180. At g=135 the chosen p=j=75 has no such walk. In both
remaining walks the mismatch is on sides h–g and g–j. For g=120
only right h,j can meet at a two-corner T, with unequal spokes
and no X,Y demand. For g=60 none of the endpoint pairs is
supplementary. This disposes of a possible collision between a
short-block charge on the spoke and a swap payment on the line.

No unresolved defect within either statement was found. The two
proofs do not classify the residual Cairo or lower-rank cases.
No novelty assessment or new plane tiling is part of this audit.
