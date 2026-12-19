# A singleton discrepancy for AXBCD and XCABD

18 December 2026. Internal proof awaiting independent review. Exact finite
Z3 calculation. No priority claim or particular plane tiling.

Take two genuine convex pentagons with five distinct common lengths
in orders P=AXBCD, Q=XCABD. Exclude consecutive supplementary angles,
which already give a periodic singleton. Assume every equality between
two nonempty lists of lengths with at most **1300000 combined slots** is
a permutation, allowing repetitions. Assume the discrepancy space G of
[corner parity](pentagon-corner-parity.md) contains a singleton. Then
tileability and existence of a tiling with a nonzero translation are
determined by the finite angular signature together with these length
identities. This allows unrestricted contacts, hands and omissions.
It leaves the finite list undecided and gives no bound on physical block
sizes. Together with the weight-two result it leaves only zero discrepancy
in the flexible permutation setting of the [overlap table](pentagon-five-distinct-overlaps.md).

## One transported test

Rotate the P cycle and relabel to put the singleton at X. This preserves
the complement cycle up to reversal and rotation. Take a corner bit vector
realizing it and integrate separately on the two words to potentials r,s
with r+s supported exactly on X. Add a common label bit mask u so that
the two effective sign patterns r+u,s+u in the displayed word orders are

    P   01011
    Q   01001.

Indeed the P pattern read in Q order is 11001. Thus each tile has four
changes and its sole agreement is CD on P or AB on Q. Comparisons in
each block before bank multiplication are comparisons of u alone, by
the transported test. Normalize u(X)=0 by complementing all bits if
needed, which does not affect agreements. The label cycle (A C B D)
interchanges species up to reversal and sends CD to AB and conversely.
Thus up to this symmetry the four bits on ABCD have six possibilities
listed below. The computation can forget any further restrictions on u.

Use the one-test square count of [cycle cancellation](pentagon-complement-cycle.md).
Good stars have zero walk excess. For full triples and two-corner half-fans
this means exactly one unchanged gap, for full quadruples and three-corner
half-fans none. Larger stars cannot be good. Count a tile agreement at
CD of P or AB of Q, a same-bank agreement for equal bits, and a paired
ray agreement for **unequal** bits, owing to bank multiplication.
An ordinary block is a complete permutation with two changes, of any
size. A paired ray passes depth zero automatically. At each higher depth
require an ordinary block and good far stars at both starting sides with
all paired rays there passing the previous depth.

A free join is a two-corner half-fan changing at both tile corners with
agreeing bank bits. Its transverse sides have equal bits, since the
actual signs both flip there. If unequal labels start an ordinary block
with equal bits, both banks have constant bits throughout. Otherwise
each bank has both bits by permutation, costing at least two interior
changes and one more at the start. Both starting sides end at internal
T's by permutation. Thus neither far corner can agree when the far
stars are good, since each already has a bank agreement.

## The finite test

The [replay](../searches/pentagon-singleton-rays.py) uses genuine angles
in units of π, each polygon sum 3 and each adjacent pair sum different
from 1. No closure or global compatibility of different ray completions
is imposed. Number corners by preceding slot starting at zero, increasing
Q indices by five. A port consists of a corner and choice 0 or 1 of
preceding or following side. The operation other switches at that corner,
far switches ends of the same side. For the 210 unordered port pairs
including repetition at each of four levels require the following
necessary conditions whenever their ray Boolean is true.

* Equal labels give a whole match. At the two far corners try all four
  kinds of good stars, imposing the angle sum and unchanged-gap count.
  Extra corners run between the two remaining sides for a full star.
  A third corner in a half-fan can attach at either end, accounted for
  by taking the disjunction of both orders of the given pair. Require
  the preceding level at each new paired ray. The return ray already
  has equal label bits and can be omitted from lower-level requirements.
* Unequal labels give two separate far T tests. Try a two- or three-corner
  half-fan with the given corner first, requiring the angle sum, gap count
  and previous-level tests on the paired rays. If starting bits agree
  require the same bit on the other extreme bank side. These cases are
  exhaustive since a three-corner half-fan needs every gap changing.

All true physical requirements can be imposed simultaneously by taking
unions of realized types because the lower-level tests are positive.
Use twelve directed interior states, the oriented bank slots with both
corners changing. Encode each by the transverse port at departure. The
opposite state is other(far(other(port))). To join two states use the
departure port and the next state's opposite port. Require equal bank
bits, equal transverse bits, angle sum one and depth four on the transverse
pair. Reject unequal transverse labels with either far corner agreeing
as above. A loop is excluded by consecutive nonsupplementarity. Filter
each ordered transition individually for feasibility, enumerate simple
directed cycles on these arrows starting at their least state, identify
reversal with all states reversed, then impose all transitions of each
cycle simultaneously. Reversal gives exactly the same unordered ray
conditions. Results in the locked environment are

    ABCD    arrows   cycles tried    feasible
    0000      56         579           0
    0001      36          75           1
    0011      12           5           0
    0101      20           9           0
    0111      12           2           0
    1111      24          13           0

The sole surviving cycle has departure ports (0,0),(5,0), hence bank
labels X,C. Adding 4(Q2+Q3)<5 is unsatisfiable, with Q indices local
to that word. This gives an explicit length comparison. In Q the
directions of A,B,D fit inside an arc of size at most 3π/4 by summing
the two exterior turns. Project closure on its bisector. Since
cos(3π/8)>1/3, the lengths satisfy A+B+D < 3(X+C). Every label is
therefore bounded by three times the length of w=X+C whenever needed.

Replay each command in turn with assertions enabled. These are exact
linear real arithmetic and Boolean tests in the pinned environment,
without timeouts, tolerances or random seeds.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 0000
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 0001
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 0011
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 0101
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 0111
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-singleton-rays.py 1111

## Transfer

With b complete nonpermutation blocks, p nonordinary complete permutation
blocks, d changes on the b blocks and exceptional blocks, x total walk
excess, the one-test count gives d+x+2p ≤ 2b+O(R). On the two banks of
the b blocks cut at nonfree joins, numbering at most d+x+O(R). Cut also
at free joins failing the transverse depth-four test. Exactly as in the
cited cycle cancellation proof, each failed end or far star has at most
1+8+64+512 possible predecessors through good stars. A failed star of
k corners costs at least k/5 excess and has at most 2k incident native
side ends. Hence the additional cuts number at most
585(2b+2p+10x)+O(R) ≤ 12870b+O(R). Missing walks or exceptional block
ends cost O(R) by the boundary collar. There are at most 12874b+O(R)
paths. Remove at most two end slots per path, then erase simple cycles
in its interior state walk, leaving at most twelve slots. Residual slots
therefore total at most 180236b+O(R).

Within a block having h residual slots the bank difference in counts
is the residual difference plus jw for an integer j, omitting the term
when there are no cycles. Equality of physical totals gives |j|≤3h
by the length comparison. Placing these copies on the appropriate
bank produces a nonpermutation equality with at most 7h combined slots.
Neither list can be empty by positivity and nonzero count difference.
Hence 7h>1300000, forcing b=O(R).

The rooted transfer of the cited proof now applies at every fixed depth.
Only bounded-size failed blocks there spoil roots, and permutation blocks
need only label equalities. In a doubly periodic source every fixed failed
finite block replicates quadratically independently of the signs, so none
occurs. Use [strip transfer](bank-strip-transfer.md) for line blocks.
These arguments use the purified witnesses of [angular transfer](finite-angular-signatures.md)
and do not require periodic sign choices.
