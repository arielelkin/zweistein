# Length palettes and projections for arbitrary gained sides

18 December 2026. **Bounded computational result**, independent review pending.
Assume the [isolation setting](penrose-vertex-isolation.md), in particular the
430 rhombi, whole sides, one gain at each face and one congruence class per
species. All six isolation replay dependencies remain as there. Neither
of the following necessary tests imposes a grid on the original polygons.

## At most three lengths

In a realization the two pentagons together use at most three distinct
lengths. If three, the thick pentagon uses them in multiplicities 3,1,1.

By isolation every thin length occurs on the thick pentagon. If the
thick pentagon has five distinct lengths, map those lengths arbitrarily
onto the cyclic word AABCB. For four distinct lengths rotate and reverse
until the repeated pair occupies the two A slots if adjacent and the two
B slots otherwise, then map the other three singleton lengths accordingly.
For three lengths with multiplicities 2,2,1 the word up to relabeling,
rotation and reversal must be AABCB, ABABC or AABBC, according to
whether one, neither or both pairs are adjacent.

[The palette test](penrose_vertex_palette.py) rejects all three words
by CP-SAT. Only forward preservation of equality is used. Each old seam
has one common integer variable and each tile has one extra variable for
the color of its gained side. At complete stars the same noncrossing
matchings as in isolation list gains and force equal extra variables
across a chord. Boundary gains may be placed freely where not tested.
For gain at corner j the cyclic list of sides starts with the new side,
then outgoing old side j through outgoing old side j−1. For a thick tile,
rotate either sense of its word, taking the first entry as the gain and
rotating the other four right by j into the original slots. Thin tiles
share a single unknown word with slot zero minimal and slot one at most
slot four by reversal. Given gain color from slot k enforce the old side
at j+t to be slot k±(t+1) with one common sign per tile.

With A,B,C numbered from 0 the remaining AAABC and AABAC yield respectively
thin ABAAC (i.e. 01002) and AAACB (00021) in the unrestricted runs.
These solutions have only discrete length matching. No angles or actual
closure are inferred.

## Two-valued projection

Suppose a rational-linear functional on the joint angle span sends π
to 6 and the thick angles to three 4s and two 3s. The isolated face must
have a valence four corner, since at most ten thick angles could sum to
at most 40, whereas the required sum is 42. A thick-only unsplit star is
impossible since five projected angles are at least 15. Use the same
thin normalization as in rank four, now allowing both cyclic placements
of the 3s. [The binary test](penrose_vertex_binary.py) uses the rank
script's constraints without even imposing the split on all-thick stars.
Both return INFEASIBLE. Thus no such functional exists, in any rank.
For example, in rank three if the split triple and quadruple together
with the thick sum give independent equations, their sets of native
slots cannot be disjoint with the quadruple using at most two slots.
Otherwise put 3 on these quadruple slots and enough unused slots to
reach two, and 4 elsewhere. These assignments respect all three relations
and therefore descend to the thick span, which is the joint span.

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_palette.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary.py
~~~

One worker per case, default seed, deterministic limits 120 and 40.
The three negative palette runs took approximately 2.21, 17.76 and
80.21 deterministic units, the binary runs 1.54 and 1.35. Earlier
30-unit attempts for AABBC and AABAC were inconclusive. The redundant
four-color case and local star reconnaissance were discarded.
No independent UNSAT certificate, plane realization or complete elimination
of lower ranks follows.

## Exactly three lengths forces opposite arrangements

For each of AAABC and AABAC the script now also runs two restrictions.
Mode 1 permits every thin word *except* permutations of AAABC. The test
returns INFEASIBLE at 65.26 and 94.93 deterministic units respectively.
Mode 2 fixes the thin word equal to the thick one. Both listed words
satisfy the thin normalization. It returns INFEASIBLE at 8.58 and 1.64.
Consequently if three distinct lengths occur, each tile uses the same
multiset of lengths and exactly one species has the two exceptional
lengths adjacent. Indeed up to rotation and reversal a permutation is
determined by whether B and C are adjacent. In particular these gates
constrain the genuine lengths themselves when all three colors occur.

## Finite exact angle normalization without a grid hypothesis

For any fixed placements, keeping just the angle equations, genuine corner
inequalities and avoidance of adjacent supplementary angles, a real solution
can be replaced with an integer one with straight angle at most
10·25·7⁸. This replacement need not preserve vector closure. Normalize
the straight angle to one. Choose the satisfied sign for every strict
comparison, including the side of one on which each adjacent sum lies.
Relax strict inequalities to weak ones to obtain a rational polytope
in the ten native angle variables, bounded by the unit cube. Its dimension
is at most eight because of the two independent pentagon sums. At a
vertex choose ten independent tight rows, including those two sums.
Each of the other eight rows has Euclidean norm at most seven because
a resulting link contains at most seven corners and the inequalities
use at most two. The sum rows have norms bounded by five each.
The determinant bound and Cramer's rule give a denominator at most
25·7⁸ per vertex. Select an affine basis of at most nine vertices.
For each strict inequality at least one of these vertices is strict,
since otherwise the original point in the affine hull could not satisfy
it. Add these vertices weighted by their respective positive denominators,
then divide by the total weight. This gives simultaneous strictness with
a common denominator within the claimed bound.

[The joint experiment](penrose_vertex_joint.py) uses these integer
variables on the level-five patch with both opposite word arrangements.
A placement starts with gained edge k in the native side word, and
continues with step s=±1. Its corner offsets are k+us for forward
traversal, k+us+1 for reversed traversal, u=0,…,4, because a reversed
side starts at its native end. The first two occupy the gained slot.
It enforces whole-side matching and exact sums separately in each
resulting region. This is a feasibility test, omitting vector closure.

[The larger incidence experiment](penrose_vertex_ternary.py) asks whether
the two arrangements admit length matching without angles on the
1140-face level-six patch. It repeats the same source recurrence and
orients paired rhombi positively. Its scope is this second board only.
Both orders (thin then thick, AAABC first and AABAC first) returned
OPTIMAL in the larger incidence test at 16.16 and 37.40 deterministic
units. The conclusion is only existence of the two incidence assignments.
This supplies no extension between levels. Both experiments use the
default seed, one worker per call and a 90 deterministic unit limit.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_joint.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_ternary.py
~~~

The joint experiment returned UNKNOWN at 90.06 deterministic units
for thin AAABC. The concurrent reverse order was interrupted (shell
status 143) before a recorded result. Neither order gives a conclusion
on realizability. A possible next test would precompute compatible
trivalent corner triples for the two length words and learn forbidden
sets of triples directly by rational linear contradictions.
