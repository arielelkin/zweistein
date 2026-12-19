# Rational polyhedral torus codings admit periodic resections

18 December 2026. **Internal proof. Independent hostile review requested.**

Let the source be a coding of a Z²-action by translations on a torus
R^d/Z^d, with lifts u and v for the two generator increments. On the
open fundamental cube, a finite collection of rational affine
hyperplanes divides the cube into open chambers, each with a symbol.
The cube walls are included in the coding boundaries. Assume the
source orbit is dense and avoids the boundaries. The same symbol may
name more than one chamber. There is no assumption of independent
symbol sequences.

For every finite nonempty window W in Z², there is a doubly periodic
array all of whose W-patterns occur in the given source. In fact one
can obtain it using rational increments arbitrarily close to u and v,
with the same chamber coding.

To transfer this conclusion to polygon tilings, assume a resection
with the following properties. Its anchors and base cells partition
the plane in the sense that the base cells cover and have disjoint
interiors. A bounded index window at each cell determines its
geometry, the relative positions of all anchors capable of
contributing tiles there, and the finite patch table at those
anchors. These geometric data and the bound hold also at the
rational source approximants. Finally, periodicity of an approximant
gives independent geometric translations of anchors and cells.
For instance these conditions hold on a fixed affine grid with
a fixed finite-radius patch table. If the resection of the original
source tiles the plane using finitely many prototypes, those
prototypes have a doubly periodic tiling. The argument applies
with arbitrary convexity and reflections at the resection stage.

## Proof

Work in a bounded open box of candidate increments around (u,v). A
sampled chamber at index (i,j) in W is specified by the symbol's
chamber C and an integer lift m such that x+i u'+j v'−m lies in C.
The initial point x is in the open unit cube. The boundedness of W,
the box, and the cube implies that there are only finitely many
m per index. For a fixed lift and chamber choice at each index, the
existence of an x is feasibility of a finite system of rational
affine strict inequalities in x,u',v'. Its projection onto the
increments is defined by finitely many rational affine strict
inequalities. This follows by successively eliminating a variable
using every strict lower bound paired with every strict upper bound,
while keeping all inequalities not involving that variable.
A contradictory constant inequality makes that projection empty.

Collect the finite affine forms in these projected systems. Select
their sign pattern at the original (u,v), recording zero as well as
each strict sign. Its zero equalities define a nonempty rational
affine subspace. Gaussian elimination provides a rational point
and a rational basis for its directions. Rational points are dense
in the subspace. A point close enough to (u,v) in that subspace
preserves the strict signs and stays inside the box. Therefore it
gives precisely the same feasible chamber-and-lift assignments for W.
At the original increments, every feasible assignment corresponds to
a nonempty open subset of the torus. By density that subset contains an
original orbit point, so the resulting pattern occurs in the source.

At the rational increments the index action is finite. Select a
starting phase off the finitely many translates of coding boundaries
under this finite action. Every point in its orbit is coded. A common
denominator gives a positive period in each index direction. Every
W-pattern in this periodic array is feasible in the original coding
and hence occurs. Preserving signs including zero is necessary in
this proof because an arbitrary perturbation could open a formerly
infeasible chamber.

For a resection, take W large enough to determine the tiles meeting
one base cell in the stated local rules. Every such list in the
periodic realization has an original occurrence up to common
translation. Each cell is covered. An interior overlap would be open
and meet a cell interior, contrary to the original occurrence. Count
identical repeated tile placements only once if that was the original
convention. The geometric period assumption now gives independent
translations. See the [product-grid resection lemma](local-product-resection-periodic-escape.md)
for the corresponding independent-word argument.

## A coupled source and the flux gate

Set α=(√5−1)/2, x=frac(2/100+iα) and y=frac(1/100+jα).
Mark a=1 when x>1−α and b=1 when y>1−α, and carry c=−1
when x<y, c=0 otherwise. These are rational polyhedral torus
coding data if the fixed cuts at 1−α are treated as additional
real parameters in the proof. More precisely, those cuts are
1 minus the first coordinate of the first generator and 1 minus
the second coordinate of the second generator. All systems used
above are still rational affine in the increments. The two
irrational circle rotations give a dense action on the square.
The intercepts ensure no orbit point lies on any wall. For
example x=y would require (i−j)α+1/100 to be an integer,
and x=1−α would require (i+1)α+2/100 to be an integer.

The diagonal direction gives adjacent junction states and satisfies
c(i+1,j+1)−c(i,j)=b−a. In the exact source patch comprising the
diagonal edges out of (0,−1) and (0,0), the ordered stripe states
(a,b)→(a',b') are (0,1)→(1,0) and (0,0)→(1,1),
respectively. The corresponding carry states are −1→0 and 0→0.
These assertions follow directly from 61/100<α<62/100.
The joint adjacency graph is a proper subset of the product of
the projected graphs because (0,0)→(1,1) cannot accompany
−1→0. This source thus passes a joint-graph coupling check, yet
every finite-radius resection satisfying the geometric hypotheses
already has a periodic alternative. No choice of its two outlines
can change that conclusion. It also covers partition replacement by
any family of rational affine hyperplane inequalities in the phase
and increments, provided the original orbit remains dense and
misses the walls.

The additional bounded F,G flux in the
[golden stripe construction](../searches/golden-stripe-hexagons.md)
is outside this argument. Its full nearest-neighbor matching rules
carry a along columns and b along rows, match the F,G values at
their shared seams and c across diagonal edges, and impose the
divergence equation at each cell. The charge argument there gives
irrational a and b densities in every array satisfying those rules.
A finite W containing the center and its three forward neighbors
already checks all these equations. Thus a source with those full
flux symbols cannot be a regular dense rational-affine polyhedral
torus coding of the type above, as such a coding would give an
array with two periods satisfying the matching rules. Physical
realization by two outlines needs to retain more than the diagonal
carry. No new plane tiling is asserted here.
