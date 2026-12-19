# A finite transfer test allowing recurrent bank paths

18 December 2026. [Review](../reviews/bank-cycle-drift.md) passed subject to the cited dependencies. No novelty or
computation claim. Dependencies are [the sign count](short-sign-cutoff.md),
[angular purification](finite-angular-signatures.md), and
[the rooted graph theorem](impossibility-semidecision.md).

## Criterion

Use fixed indexed side counts and exact purified angular signature at
cutoff M. Fix a rational space K of count differences known to annihilate
the length vector l, and write [v] for projection to Q^p/K. Optionally
choose t sign tests as in item 1 of the sign count, and require each
test to be the strict signs of some slot vector orthogonal to K.
Allow t=0. No condition on agreements at corners is imposed.

Make a directed graph on s=2p oriented native sides. Draw a free arrow
for every possible transition along one bank through a two-corner
half-fan when the bank slots agree on every test and each native corner
changes on every test. In the case t=0 use **all** transitions through
any half-fan at the cutoff, of any number of corners. Including extra
arrows is harmless. A transition may use either hand and the two
angles adjacent to the join must be the terminal and initial angles
of the respective oriented sides. An arrow does not require the two
transverse lengths at that fan to coincide.

Take the count vector of each directed simple cycle, counting departures,
including loops. Require their projections to lie in one rational line
or vanish collectively. If any cycle exists its projection cannot vanish
by positivity. In this case choose w in Q^p so all cycle projections are
positive **integer** multiples of [w], by clearing rational denominators
and dividing the reference vector accordingly. Assume

    max l_i ≤ H (w·l)

for a prescribed positive integer H. This is just an inequality on the
given metrics. It need not follow from K. If there are no cycles let
w=0 and H=0. Put F=(2t+2)s.

For each pair r,r' of nonnegative integer vectors of combined coordinate
sum at most F, and each integer j with |j| ≤ FH, require

    (r−r'+jw)·l = 0  implies  [r−r'+jw]=0.                    (*)

**Claim.** If the hypotheses hold for a source metric, tileability
and the existence of a periodic tiling each transfer from it to every
target with at least the same angular relations and satisfying K.
All contacts, hands and species omissions are allowed. There is no
requirement that the target satisfy (*) or the size comparison.

Thus for fixed H and finite choices of K and sign lists the class has
a computable finite reduction for both existence questions. Use one
algebraic sample per realizable passing set of hypotheses including
exact angular signature, by the semialgebraic tests in angular
purification. These choices may for instance use all spans of equations
up to a specified coefficient bound. Failure of (*) forces one of
finitely many explicitly listed strict rank increases. The criterion
allows arbitrarily long blocks. In the t=0 case it generalizes the
single recurrent direction cancellation of
[double-acute banks](double-acute-bank-cancellation.md).

## Why only a bounded number of interruptions matter

For a complete finite block count the same-bank adjacencies that are
not free arrows, on both banks together, and call this count h.
Cutting there leaves at most h+2 nonempty paths in the graph. Deleting
simple cycles from each path leaves at most s side states per path,
with length differences accounted for by the cycles' departure counts.
When h ≤ 2t the equality of its two banks projects to [r−r'+jw]
as in (*), except possibly the bound on j. But the leftover sides
have total length at most F max l_i. The physical equality therefore
implies |j| ≤ FH if cycles exist, and otherwise j=0 suffices. Hence
every such block balances K, meaning that its bank difference belongs
to K. In particular with t=0 this holds for every finite block.

For t>0 use the square sign count D+X ≤ 2tb in the cited proof. Each
complete block with h ≤ 2t pays 2t from D by the strict sign realizations
and its K balance. Every other complete block pays at least h, up to
O(R) total error. Indeed each nonfree adjacency changes on a test or
it has an unchanged same-bank gap on every test. In this latter case
the half-fan has at least three corners, or some native corner agrees
on some test. The star excess on one test then pays at least one.
Each such half-fan is used at only one same-bank adjacency. The only
lost incidences are in the boundary collar as in the sign count.
Incomplete and unbounded blocks number O(R) and may be ignored.
Consequently

    sum over complete blocks with h > 2t of (h−2t) ≤ O(R).

The number of these bad blocks is O(R). Their **total number of
sides need not be**. In a doubly periodic tiling even one bad finite
block would have quadratically many complete translates, so all
finite blocks balance K.

## Transfer without bounding the number of bad incidences

For general tileability use the rooted graph theorem with allowed
kernel K and source angular tests. At each fixed depth d its mismatch
tests spoil less than half the roots asymptotically. A length test
can see only a finite block with both banks of at most d sides. Of
these only O(R) blocks can fail K, counting all those near the square
by a fixed enlargement depending on d and the source. Indeed all
their incidences fit in this enlargement, so the complete-block
estimate applies. Each such block spoils only boundedly many roots
at depth d by bounded port degree. Thus a passing root exists at every
depth. The compatible graph and its reconstruction in the target
metric give a plane tiling. This step avoids assuming that newly
coincident endpoints in a geometric limit preserve K.

For periodic transfer take a purified doubly periodic source. On
every entire line with no simultaneous breaks, the two periodic banks
have no nonfree adjacency. In fact D+X spent on the exceptional
blocks is O(R) after accounting for the complete blocks, with the
same payment for nonfree adjacencies using interior star walks.
A single such adjacency on a line would replicate quadratically by
the lattice. For t=0 every adjacency is free by definition.
Each bank lap on the line is now a closed walk of free arrows,
whose count is a sum of cycle counts. Equal lap lengths force equal
integer multiples of [w] by positivity. Thus the lap equalities also
belong to K, and periodic transfer follows from
[bank deformation](bank-length-deformation.md).

## Limits

This test does not control several independent cycle projections,
or lengths arbitrarily large relative to the common projected unit.
The finite rooted graph argument removes sparse defects only after
the sign budget is established. Treating every sufficiently long
block as an unpaid defect would lose that budget. No actual periodic
assembly or exclusion for signatures failing these hypotheses is
asserted.
