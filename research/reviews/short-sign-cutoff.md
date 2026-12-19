# Hostile review of the two short length arguments

18 December 2026. Independent analytic review. I use the previously
reviewed plane graph, angular purification, finite failure, sign
reinsertion, winding and coherent pentagon results with their stated
hypotheses. I checked the dependencies that change when the length
space is replaced. No new calculation by machine, priority claim or
periodic example is involved.

## [Effective short rank](../lemmas/effective-short-rank.md)

**Valid**, including the corrected lower bound with denominator
2C(2L+1), the three dimension bounds and restriction to actual short
blocks in any purified witness. This imports singleton classification
for effectiveness. No further repair.

I tested truncation at a paired port and at a native fan whose last
tile lies outside the ball. The tests inspect only rules fitting inside
the ball, recording outward ports separately. Earlier balls are their
own truncations. The same enlarged M and L work in the two finite
singleton trees. Passing at a failed depth really does add a relation,
since a specialization contains the chart kernel and the sole tests
of lengths use membership. Periodic charts need no further check.
The mismatch loss is bounded by the sum of 2^(-d-3) over d ≥ 1,
strictly below half. A radius-H ball has at most C tiles. The mixed
count may include tiles of the desired species themselves, hence the
extra 1 in 2L+1. Counting mixed native vertices divides by at most M,
since a paired port witnesses two native sectors.

A long block made invisible on one bank cannot defeat the error bound.
Charge every wholly included oversized block to more than N incidences,
including zero incidences, and every clipped block to the boundary
strip. Since N > 2CL(2L+1), one species with six changes already
violates the inequality on U. For generic signs on both species a
physical perturbation preserves every previously visible change in
the sense of a lower bound, so the same estimate forbids a gain.
The degree-two trigonometric argument and reinsertion therefore apply.
At a mixed star the native ray gaps and possible same-bank gap are
still consecutive after clipping a distant piece of a block. Distinct
stars have disjoint tile gaps. Discarding walks across all tests loses
at most 2^p 2LT/N plus boundary order, strictly less than T/(2CM).
Three independent occurrences on a retained walk would force two
agreements by setting their signs to violate all-change propagation
on two disjoint successive arcs. A universally agreeing gap forces
all other gaps universally opposite, hence collinearity. This includes
the artificial common symbol, which cannot belong to the rank-two
species plane. The intersection contradiction then uses two distinct
tile gaps. The bounds leave the remaining coefficients uncontrolled.

## [Short sign cutoff](../lemmas/short-sign-cutoff.md)

**Valid** for the three tests, the directed acyclic weakening and
finite transfer of each existence predicate. No repair.

The Euler identity pays for summed block changes plus walk excesses
even with repeated edges and disconnected components. At a full
triple or a two-native T the subtraction is exactly one, so one
agreeing tile gap suffices even with several universally unchanged
block gaps. At higher valence there is no positive subtraction.
The walk of a deep star closes using consecutive first incidences on
opposite banks and consecutive native sides on one bank at a flat
sector. Thus even a block containing quadratically many incidences
would have to pay for all but boundary order. The proof never charges
an entire clipped block to just one incidence. In the weakening,
n−2 same-bank steps in two strings allow at most a unpaid steps per
run. The bound (n−2−2a)/(a+1) follows even if an endpoint step is
unpaid. Exceptional blocks with repeated exits have only boundary
order many strings by counting broken adjacencies. Directed states
must include both traversals, as required in the statement.

I tried a limiting contact with collapsing elementary segments.
On clean disks every positive segment is a positive difference of
bounded prefix sums, so its possible lengths are finite. A rooted
patch can instead be stabilized exactly along paths through contacts.
Thus no new unbounded list is created. A periodic witness has periodic
labels and any offending incidence replicates quadratically. Transfer
needs no equality of line laps because the blocks are bounded.
Deleting duplicate or globally reversed tests only weakens the
short length hypothesis at the new smaller cutoff.

## Formal rank and pentagon extension in the same file

**Valid**, separately, for q ≥ 8 and both species dimensions ≥ 5
at combined cutoff 2p. This gives the cutoff in general, and q = 8,
six or seven partner sides and a periodic alternative in the
tileable pentagon case excluding singleton tilings. No repair.

Modulo an independent pair the residual dimensions are at least
3,3 and 6 jointly. If the projection of the first modulo the second
has rank r < 3, completing r projected generators to three uses only
3−r dimensions of the second, leaving at least three. This verifies
the simultaneous minors argument even at equality. A dependent pair
cannot give opposite signs because physical lengths evaluate positively.
Hence every corner can agree and every short block balances on the
chosen plane. The codimension argument on the full formal dual now
uses balance only on actual bounded blocks. Quadratic mixed-block
count follows by paths between species in fixed disks and enlargement
by the block diameter. Purification and subsequent stabilization
preserve the formal block identities.

I checked for uses of independence on *other* physical sums in the
coherent cases. A one-T sum has three terms. A two-T swap test uses
four. Both hold formally when true, even with repeated slots.
Selecting three independent partner symbols modulo the pentagon
and counting exceptional slots therefore works unchanged. With
eight distinct labels the signs are freely assigned on a basis and
balance the actual blocks. With nine and a one-T relation, the
formal relation space on distinct labels is a line. Whole matches
use two-term equalities. The torus constructions use only actual
star angles and actual lengths. No implication about longer unused
relations or true rational rank was needed. Lower formal ranks are
outside this verdict.
