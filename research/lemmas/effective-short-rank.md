# Effective short length equations and mixed native contacts

18 December 2026. Internal argument awaiting independent review. No computation or novelty claim.

Fix two indexed side counts and write p for their sum, L for their maximum.
There is an **effectively computable** integer N depending only on the counts
with the following property, importing the monohedral classification in
the form that every convex polygon tiling alone admits a periodic tiling.
Let two convex polygons tile together but neither alone, with all contacts
and both hands allowed. Let K_N be the rational span of all true equalities
between two lists of at most N indexed lengths each (repetitions allowed),
represented by differences of count vectors. In its real annihilator
impose the two scalar closing equations per shape using the physical unit
directions, giving W_N. Impose also zero total per species, giving U_N.
Then

    dim U_N ≤ 2,    dim W_N ≤ 4,    p − dim K_N ≤ 8.

In fact the equalities used can be restricted to actual finite blocks of
**any** angularly purified tiling with at most N native sides in total on
both banks. Consequently the theorem excludes even length lists of small
rational rank whose short equations have insufficient rank. It does not
give the whole rational kernel or establish periodicity. The bound is
computable in principle only. The classification is used solely for
termination of the singleton step.

## Effective mixing

Use the joint cutoff M from [angular purification](finite-angular-signatures.md).
There is a computable H ≥ 1 such that every nontileable singleton of either
size fails the rooted graph tests of [finite failure](impossibility-semidecision.md)
by depth H, with M and L used as upper bounds for both. Indeed run the
semidecision tree there separately for each singleton size, using its own
angular signature at cutoff M (increase M first to include both singleton
cutoffs). At a sample there is either a periodic certificate or a finite
failure, by the classification and the graph reconstruction. A period
closes the whole chart. At failure branch as there, increasing kernel
dimension. Take H at least every failed depth on both finite trees.
A nontileable singleton descends through failed nodes and must ultimately
have a failed ball test at one of their depths. Otherwise a passing ball
at each visited failed depth requires a new equality outside the sample
kernel there and permits another descent. One can use the general
real-quantifier periodic search. This step requires no implementation of
the classification.

In any purified pair tiling let T count tiles by centroid in a square of
side R. Call a tile mixed if some paired port leads to the other species,
using the graph of the finite failure argument. Put

    C = (2L+1)^(H+1).

There are at least T/(2C) − O(R) mixed tiles. In fact apply the root
estimate there to all d ≤ H, with the same constants and square. At most
T/2 + O(R) roots are spoiled by the mismatch tests (the sum of
2L(2L+1)^(d+1)/[2^(d+4)L(2L+1)^(d+1)] is less than 1/2).
Every other root has a mixed tile at graph distance at most H. Otherwise
its ball of radius H, with external pairs recorded only as outward ports,
would pass the singleton tests. Every inspected finite list equality is
an actual one among that species, and all inspected corner rules and
mismatch tests hold. Each mixed tile accounts for at most C roots, and
a bounded enlargement of the square costs O(R) by packing. In particular
each species has at least T/[2C(2L+1)] − O(R) tiles by counting neighbors
of mixed tiles (even allowing all 2L ports). Here and below constants in
O(R) may depend on the fixed pair. The displayed leading coefficients do
not. This argument also gives a uniform positive lower fraction of mixed
native vertices, since each mixed tile supplies one such vertex and each
vertex has at most M native corners.

## Sign variation with long blocks discarded

Take

    N = 16 · 2^p · M · L² · C.

Use W and U defined as above but imposing just the actual block
equalities stated in the theorem. For any assignment balancing these
blocks use the plane graph and counting of
[block sign variation](block-sign-variation.md). Treat as exceptional also
all complete finite blocks with more than N sides total. There are at most
LT/N such blocks if completeness requires **all** incidences to be in the
square. A block meeting selected incidences but missing even one incidence
from outside the square costs only O(R) in aggregate, by the same boundary
strip argument there even if that incidence has value zero. Thus with E
exceptional blocks,

    Σ_active (c − 4) T_species ≤ 2E ≤ 2LT/N + O(R).

By [zero perimeter](zero-perimeter.md), every active species for any
assignment from U has at least four cyclic changes from annihilation of
1, cos and sin. Six on either species contradicts the preceding two bounds
as T grows quadratically. Thus there are exactly four, and each species
restriction has rank at most two by the same trigonometric separation
argument there (annihilate the two second harmonics as well).

Suppose dim U ≥ 3. Both restrictions are then nonzero and one has rank
two. The reinsertion proof of [zero-perimeter perturbation](zero-perimeter-perturbation.md)
applies. Indeed for any generic assignment in U, adding either sign of a
small multiple of physical lengths still balances all required short
blocks, and cannot increase the number of changes on either species by the
same inequality. Thus the rank-two species has no invisible slots, and
consecutive visible evaluations there cannot be negative multiples.
As there, replace invisible evaluations by a common new independent
symbol z for sign purposes only. All generic augmented patterns occur as
these perturbations, at most 2^p patterns in all.

On the full graph with all slots, each such pattern gives four changes
per tile. The same Euler identity as in zero perimeter bounds the sum
of walk excesses by 2E for each pattern, since every nonexceptional
block gives at least two changes. Thus at most 2^p · 2LT/N + O(R)
walks have positive excess for any pattern.

Every mixed native vertex well inside the square gives a distinct mixed
walk. For a full star follow its tile gaps in cyclic succession, crossing
a block gap at each ray. At that end the first sides on the two banks
are consecutive around the contracted block. For a T use the same
successors along the native fan, closing by the consecutive same-bank
sides at its breakpoint. These orders follow directly by contracting
the interval joining the chosen incidence points along each block.
Tile gaps of different native vertices are disjoint. A fixed boundary
collar suffices to retain these incidences. Hence there are at least
T/(2CM) − O(R) such walks, more than the discarded number for large R.

This contradicts the mixed retained walk argument in zero-perimeter
perturbation. Explicitly, on a retained walk at most one gap agrees for
each generic pattern, so its augmented evaluations span at most a plane
(three independent positions could force agreement on each of two
successive arcs). An always agreeing gap makes the entire walk collinear,
since all remaining gaps must always change. The rank-two species' gap
either spans its plane or always agrees by reinsertion. Either way all
walk evaluations lie in that species plane, ruling out z. The second
species therefore intersects that plane nontrivially. Its rank is two
and the intersection a line since their joint rank is at least three.
Its gap is then collinear and always agrees by reinsertion, forcing
collinearity also at the first species' gap and thus a second agreement.
This is impossible. The other dimension inequalities follow by counting
the two perimeter and four scalar closure equations.

## What remains

At fixed angles a short-equation space W_N of dimension one already
determines the length list up to scale. More generally the finite tree of
[finite tileability relations](finite-tileability-relations.md) can start
by prescribing the exact length signature at N and rejecting every
branch violating the displayed dimensions. At most seven further
independent rational equations can then enter along a surviving branch
(the positive length vector precludes rank zero of the quotient).
For fixed angles, after restricting to W_N, at most three further real
linear cuts can reduce the dimension. Neither assertion bounds their
coefficients. In particular the ability to discard long blocks for sign
counting does not justify discarding their equalities in a reconstruction.
