# Two tests and four levels of transverse rays

18 December 2026. Draft pending independent review. Uses Z3 and
the [short sign count](short-sign-cutoff.md). No new example or
priority claim.

Let two genuine convex pentagons have side length words

    P = C D A X B       Q = A X C D B,

equivalently AXBCD and XABDC. Assume the five labels denote distinct
lengths, no consecutive angles on either tile are supplementary,
and all length equalities through 100000 native sides combined
are permutations (repetitions allowed). Then for both plane tileability
and the existence of a periodic tiling, a positive answer admits a
witness with at most 100000 incidences combined per block, doubly
periodic in the second question. Use unrestricted hands, contacts and
omissions. Thus [finite angular transfer](finite-angular-signatures.md)
applies using this finite cutoff. No decision for that list is claimed.

Use angles in units of π and number corners 0 through 4 by the slot
just before them in each displayed cycle. Use test columns A,C positive
in both, X,D negative in both and B positive then negative. Both words
have sole agreeing corner 4 then 3. As in [common flanks](pentagon-common-flanks-cutoff.md),
use good physical stars of zero walk excess on both tests and ordinary
blocks (complete, within cutoff, two changes per test). A good star has
at most four native corners and at most one unchanged gap per test.
An unchanged gap forces a full triple or two-corner half-fan, with
exactly one unchanged gap on each test.

## Local requirement

A paired ray starts between neighboring native corners. A ray passes
depth zero automatically. At depth d>0 require an ordinary block starting
there, good physical stars at the far ends of both starting sides, and
depth d−1 for all paired rays at those far stars. Mark an interior
join of a free path when its transverse ray fails depth four. Here a
free join has a two-corner half-fan with agreement of bank signs and
changes at both corners on both tests. It is itself good since the
transverse labels then have the same signs.

A string of unmarked joins between interior states uses only D of P
and X of Q, or only A of P and C of Q, since only corners 0,1,2 always
change. The second case reduces to the first by reading both words
backwards starting at X and D respectively, interchanging C,X and
A,D. This interchanges tests up to global reversal and preserves
the local requirement.

For D and X call the flank immediately preceding the bank side in
the displayed word the left flank, independent of physical hand.
It is C for P and A for Q. Its opposite end has corner 4. At any
join using a left flank the transverse labels must match whole.
Indeed unequal starts of an ordinary permutation block each end at
an internal T. Since the starting signs agree, the bank interiors
can have no sign changes on either test. A change would occur on
both banks in addition to the starting change. This contradicts
goodness at the far T of the left flank where corner 4 agrees.
Nor can two left flanks join each other, since a whole match would
repeat corner 4 of one species. Thus each left flank joins a right
flank of the other species with matched labels.

In any four consecutive unmarked interior joins, the three middle
tiles each demand one left-flank join. Among these three joins some
two are consecutive, so one tile meets both matched flanks. Thus

    P0+Q1 = P1+Q0 = 1,

and the respective C and A transverse rays both pass depth four.
If P4+Q2+Q3=2, automatically Q4+P2+P3=2 by summing angles.
Then use the [flank swap annulus](pentagon-flank-swap.md) with
Y=X, keeping B as the repeated top length. The annulus top is
X,B,D,B and the same two-copy gluing gives a whole-edge doubly
periodic alternative.

## Exact four-level test

Assume instead P4+Q2+Q3 differs from 2. The
[replay](../searches/pentagon-flank-depth.py) rules out the two
required depth-four rays. It uses ten real angles strictly between
0 and 1, each pentagon sum 3, the ten consecutive nonsupplementary
conditions, both bottom equalities and this one disequality. It
does not impose polygon closure. Take twenty ports consisting of
a native corner occurrence and one of its two sides. There are
210 unordered port pairs with repetition per depth. A true Boolean
means a ray of that type is allowed. Only implications from a true
Boolean to the following necessary conditions are imposed, with all
types automatically allowed at depth zero.

* For equal starting labels the whole match places both far corners
  at the same star. If neither has a tile agreement, impose nothing.
  Otherwise require a half-fan using these corners or a full triple
  using any of twenty oriented third corners. Impose its angle sum,
  one unchanged gap per test and the two further triple rays at the
  previous depth.
* For unequal starts both sides end at internal T's by permutation.
  On any test where starting signs agree, no internal bank change
  can occur, as above. Thus a two-corner fan is forced there by a
  same-bank agreement, or independently by a tile agreement at the
  far corner. If neither applies, skip that endpoint. Otherwise
  enumerate all twenty oriented second corners, impose the fixed
  same-bank signs just derived, angle sum and one unchanged gap per
  test, and require the internal paired ray at the previous depth.

Specifically each tile gap or same-bank gap is unchanged for equal
signs and an opposite-bank gap for unequal signs. The bit masks in
the replay implement exactly these tests. Actual passing rays satisfy
the implications simultaneously by marking every realized type at
each depth, even with repeated types. Depth-four roots are P0,Q1
on C and P1,Q0 on A. The replay in the locked environment gives
sat, sat, sat, unsat for depths one through four, respectively, with
no time limit or seed. Only the unsat result is used. No existence
inference is made from the other outputs.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-flank-depth.py

## Charging depth failures

Assume no annulus alternative. In a square of side R write b,p for
counts of complete oversized blocks and small complete nonordinary
blocks, d for changes on oversized or exceptional blocks, x for
walk excess. The short sign count gives

    d + x + 2p ≤ 4b + O(R).

There are at most 2b+d+x+O(R) free paths along oversized and
exceptional banks by cutting at nonfree joins, each paid by a
change or its distinct walk excess outside a boundary collar.
To bound marks, follow a shortest failure path. There are at most
four steps to far stars along native sides. All previous stars are
good. A failed block starts at one of at most 2(b+p)+O(R) ends.
A bad star of k corners has at most 2k incident native side ends
and k ≤ 5 times its positive walk excess. A good star has at most
eight such ends. Count back from a failed block with 0 to 3 steps,
or from a bad star with one step using an incident side and 0 to
3 further steps. Each reached starting free join is identified
by its star, since that T has just one half-fan. Missing checks
are confined to a fixed boundary collar. Thus total marks m obey

    m ≤ (1+8+64+512)(2b+2p+10x)+O(R) ≤ 24570b+O(R).

At most three unmarked interior joins occur consecutively, giving
at most 6+4j sides in a free path with j marks. Total oversized and
exceptional incidences n satisfy

    100001b ≤ n ≤ 6(2b+d+x)+4m+O(R) ≤ 98316b+O(R).

Apply the clean disk limit and periodic replication of the
short sign count to finish. The remaining complement-cycle overlap
and additional short metric equations are outside this argument.
