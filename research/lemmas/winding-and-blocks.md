# Coherent hands and bounded blocks from two sign parameters

18 December 2026. **Draft for independent hostile review.** Analytic.
Use genuine convex A,B tiling together, neither alone, with unrestricted
contacts and hands. Suppose S is a plane of rational-linear assignments
on the joint length span, of restriction rank two on **each** species.
Suppose every nonzero assignment has at least four cyclic changes after
zeros are deleted on each species. No vector closure is required.

Then a plane tiling exists with the following simultaneous properties.

1. Each species uses just one hand, determined relative to the other by
   S up to global reversal.
2. All full vertices are triples and every T has two native corners.
   At each such star no indexed native corner occurs twice.
3. Every block has at most 2m native sides counting both banks together,
   where m is the number of distinct projective slot evaluations on S.
   In particular the elementary segment lengths belong to a finite set.

This applies, for example, if the unrestricted closing space W in the
[cyclic rank test](cyclic-moment-rank.md) has dimension four and the
restriction to each species has rank at least three. In fact one can
take S to be the joint kernel in W of the two support functionals there
for generic choices of supports. They are independent by that test.
For either species of rank three the one-dimensional kernel of restriction
in W is detected by the other species' generic support functional, since
positive-length supports range over an open set. For rank four there is
nothing to check. Chord separation gives the four changes. Likewise if
q = 8 and both rational species ranks are at least five, take the joint
moment kernel with generic positive weights. On the kernel of one species
restriction, of dimension k ≤ 3, choose k independent slots of the other
species. Giving those slots weight one and the rest sufficiently small
positive weights gives rank k on that kernel since any three distinct
circle points are affinely independent. The rank holds on a dense open
set by nonvanishing of a minor. The joint moment rank is six by the
cyclic rank test.

## Signs and arcs

Use [block variation](block-sign-variation.md) and
[reinsertion](zero-perimeter-perturbation.md). Every nonzero assignment
has exactly four changes on each species. Every slot evaluation is
nonzero and consecutive evaluations are never negative multiples.
Indeed a missing slot can be given either sign simultaneously with all
other missing slots by a small physical perturbation, forcing the two
visible neighbors to be negative multiples. Such a pair is forbidden
even after deleting missing slots, by perturbing a nonzero assignment
killing the pair in both senses.

Orient and metrize the evaluation plane S*. On either tile, traverse
its slot vectors in counterclockwise physical order, joining successive
rays by the shorter signed angular displacement α, in (−π,π). Ignoring
zero displacements, all turns have the same sign. Otherwise a run of
identical rays is entered and exited in opposite senses. A functional
killing that ray has both neighbors strictly of the same sign. A small
perturbation inserts opposite signs throughout the run, gaining two
changes without losing any elsewhere. Also the total absolute angular
displacement is 4π, by averaging the four changes over a uniform
functional direction, since each pair differs in sign with probability
|α|/π. Thus each tile winds twice with sign determined by its hand.

For a pair of successive vectors in any local sign comparison, work
on the projective circle of kernels of functionals on S*, circumference
π. When the vectors are independent, the agreement set away from
endpoints is the arc between their projective rays traversed **opposite**
to the shorter signed turn from the first vector to the second. Its
length is π−|α|. Indeed the complementary short-turn arc consists of
kernels separating the two vectors. For positive multiples agreement
is universal and for negative multiples impossible. Take one generic
test functional per complementary interval of the m projective rays.
They suffice for all comparisons, including after bank sign factors.

## Local consequences in a square

Use the full graph of [the revised sign lemma](zero-perimeter-perturbation.md)
in a square of side R. Retain walks of zero excess for all m tests.
Only O(R) incidences are on other walks. Moreover for any test the
sum of all block sign changes on incomplete or unbounded blocks and
of the change excess over two on complete finite blocks is O(R), by
the same counting identity. We call incomplete or unbounded blocks
exceptional here.

Interior stars away from the boundary by more than twice the maximum
diameter give walks. Indeed between two native corners one follows the
rotation around a block end to the opposite bank, since both first
sides are included. At a T the outside sides of the fan are consecutive
on the same bank and its rotation gap closes the walk. All native
corners of that star occur once, and the walk has no other tile gaps.
Use consistently the counterclockwise successor convention at both
blocks and tiles. At a full star with k corners the tile turn sum is
(k−2)π and at a T it is (k−1)π. It is at least π. Every tile gap can
agree on at least one test. Hence on a retained star the turn sum is
π and precisely one gap agrees per test. This gives the stated
valences and excludes repeated indexed corners. Each tile gap is
independent since there is another tile gap that can agree.

The nonempty agreement arcs around such a walk partition the projective
circle away from endpoints. They concatenate in walk order since
successive gaps share a projective endpoint even across a bank sign
factor, and empty arcs have coincident endpoints. Their directions
must agree since a reversal would give overlapping open intervals.
Thus all tile gaps have the same turn sense at this star, and all
participating native tiles have the same winding sign. Also at a T
the same-bank gap cannot agree universally. It accounts for at least
one block change among the m tests.

## Removing defects without assuming bounded runs

For any block count the same-bank adjacencies of consecutive included
sides meeting at interior T's as above. On every exceptional block
together these count O(R), by charging a change at retained T's and
one discarded incidence at every other such T. The same bound holds
in total over complete blocks with any positive change excess or
discarded interior T, since these blocks number O(R). On the remaining
complete blocks with all T's interior the bank lists have at most
2m−2 same-bank adjacencies if both end gaps change on every test,
but in general we only use the following cyclic bound. Collapse
each run of identical signed rays in the block rotation. Every
transition between the resulting rays costs a change on some test,
giving at most 2m transitions. No same-bank adjacency can collapse,
as just proved. An end gap can collapse only if the two native
evaluations across the banks are negative multiples. In that case
the bank-adjusted vectors agree universally, impossible at a retained
endpoint star with a tile gap. Thus the bound is 2m sides when all
endpoint stars are also interior and retained.

For precision, in the concentric half-square every exceptional block
touching it uses Ω(R) included same-bank adjacencies in the interior
collar before reaching the outer boundary, by the uniform upper
side length. In particular there are O(1) such blocks and their
native sides meeting the half-square number O(R) altogether.
The identical estimate applies to blocks touching the half-square
but leaving the interior region, since each then has Ω(R) interior
adjacencies while the budget per complete block is 2m plus its
total excess and discarded incidences. Complete blocks wholly inside
the interior region with a discarded endpoint star number O(R) and
have O(R) sides altogether by that same budget. We may therefore
mark all discarded interior stars and every side in the half-square
belonging to a block failing the complete bound or the retained-star
requirements, at cost O(R) marks.

Choose disks of radii tending to infinity in the half-square avoiding
all marks, by the area bound for a fixed-radius neighborhood of O(R)
marks as R tends to infinity. In the central portions of these disks
all tiles have the same winding sign. Indeed across any side contact
all tiles on each bank of its block are connected by T fans, and
the two banks meet at a full or T endpoint by their two native corners.
All those stars are retained. The bounded block diameter allows this
argument along paths crossing contacts between arbitrary tiles well
inside a disk. Pass to a subsequence of constant sign.

In the resulting windows, each elementary segment length is a positive
difference of two prefix sums of lists of at most 2m native lengths,
a finite set. Extraction by placement compactness thus preserves
the marked frames and local stars. More explicitly, on each fixed
disk only boundedly many tiles occur. Along paths crossing sides in
a slightly larger disk, a neighboring tile's relative frame and
translation have only finitely many choices by the indexed sides,
hands and finite offsets. Fix a central frame by isometries, take
stabilizing subsequences of these finite patches and exhaust the
plane. This avoids any new coincidences in the limit.

## Displacement consequence and scope

In this tiling one can use **all** rational-linear length assignments
in the real and complex area tests of
[bounded displacement](area-signature-obstruction.md) and
[odd area](odd-area-forms.md), with no cycle restriction. Anchor
coordinates at each block start. Their increments are bounded by
the block bound and agree at both ends by rational linearity.
Complete straight runs can still be arbitrarily long. For complex
assignments one can even choose the actual hand as the reference
for each species and impose only its single complex closure equation
per transformed direction system, since all placements are direct
in those references. Integration and the determinant argument are
unchanged. This is a necessary test, with no rationality or period
conclusion. It does not cover restriction rank one. No computation
or priority claim.
