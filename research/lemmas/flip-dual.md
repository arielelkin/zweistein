# Dualizing a partially triangulated Penrose patch

19 December 2026. [Independent review](../reviews/flip-dual.md) passed.
No novelty claim. The [literature record](../literature/two-convex-primary-boundary-2026-10-19.md)
distinguishes this construction from placing one output tile at each rhombus.

## Construction and result

Start with the exact [five-step sun](../searches/penrose_spoke_geometry.py)
of 430 complete rhombi. Choose either diagonal or neither in each rhombus,
independently. Keep all original edges and vertices. In the abstract dual,
a source vertex gives a tile with one side per incident edge after insertion.
A triangular region gives a three-tile meeting and an unsplit rhombus gives
a four-tile meeting. Only the incidence orders are retained. The dual may
move arbitrarily, with no center, length, direction or orthogonality condition.

Require the dual of every complete source vertex to have five or n sides
for a fixed n > 5. There are exactly two possible values of n for this
finite degree test, 7 and 8. **Neither permits a diagonal in every rhombus.**

For the geometric conclusion, require a whole-edge realization of these
incidences by copies of one genuine convex pentagon P and one genuine convex
n-gon Q, allowing both hands. The realization must include all the indicated
meetings at the corners of complete dual tiles. Then the following hold.

* Each shape occurs with different numbers of four-tile corners.
  Thus each has some native corner used both in a triple and in a quadruple
  under any consistent indexing of copies.
* With n = 8, an aperiodic pair must have some angle strictly below 90°.
* For either n, **an aperiodic pair requires at least one of the polygons
  to have three or more distinct interior angles**. The two sets of angles
  need not coincide for this conclusion.

These claims apply also to any larger construction containing this patch.
No recurrence theorem is used. Even the partial diagonals retain a whole-edge
dual. Neither changing the source incidence graph further nor arbitrary
pairs outside this construction are excluded.

## Degree and meeting certificates

A complete source vertex has a closed cyclic fan of incident rhombi.
The [fan enumeration](../searches/penrose_vertex_expand.py) follows each
outgoing side to the next within the fan and checks closure. The numbers
of complete vertices of degrees 3, 4, 5, 6, 7 are 215, 35, 101, 10, 25.
A degree-seven vertex excludes n = 6. A degree-six vertex excludes n > 12
since its new degree is at most twelve.

Let x_i be 0 or 1 for the chosen parity of the two opposite corner indices
in the counterclockwise list of rhombus i, or 2 for no diagonal. For a fan
S consisting of pairs (i,j) of rhombus and corner, its dual tile has

    sides = |S| + count of (i,j) in S with x_i = j mod 2
    four-tile corners = count of (i,j) in S with x_i = 2.

These formulas use only the incidences. In particular a diagonal incident
at the vertex replaces one dual corner by two triple meetings.

The [direct checker](../searches/flip-dual.py) gives contradictions for
n = 9 through 12 even allowing omissions. For n = 7 and 8 it gives the
following necessities. The meeting code (v,c) means a meeting of v tiles
including c copies of Q, with no prescribed cyclic order. For this test use
only rhombi whose four source vertices are complete.

| n | Some P has at least this many four-tile corners | All of these meetings occur |
|---|---:|---|
| 7 | 2 | (3,0), (3,1), (3,2), (3,3), (4,1), (4,2) |
| 8 | 3 | (3,0), (3,1), (3,2), (4,0), (4,1) |

Every original degree-three vertex becomes a P needing two incident diagonals,
so has at most one four-tile corner. This proves variation on P and rules out
full triangulation. For Q the checker separately excludes each fixed count
from zero through 12 − n, exhaustive because a degree-six source vertex must
be Q and requires n − 6 incident diagonals. If a native corner never changed
valence then it would contribute the same indicator on each copy. Variation of
the total therefore forces a change for at least one corner of each species.
For n = 8, if all angles are at least 90°, each four-tile corner has angle 90°.
Three such corners on P include consecutive ones, giving the
[periodic singleton construction](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape).

The [two finite assignments](../certificates/flip-dual.txt) attain exactly
the tabulated sets of meetings on those fully tested rhombi. In source order
each digit is x_i. They have 75 and 139 unsplit rhombi, respectively, and
274 P with 112 Q or 349 P with 37 Q on complete fans. They certify neither
geometry nor plane extension. Neither omission count is asserted minimal.

## Angle argument

Use units of π. Suppose each shape has at most two distinct angles.
In either case PPP is required. In the heptagon case QQQ is required too.
For a d-gon with d = 5 or 7, a homogeneous triple rules out a constant
angle since 3(d − 2)/d differs from 2. Denote the two values by u and v.
For some count k between 1 and d − 1 and some a in {0,1} we have

    k u + (d − k) v = d − 2
    a u + (3 − a) v = 2.

Name the less frequent value *in that triple* u, including the case of zero
appearances. The determinant 3k − ad is nonzero. Keep only values strictly
between zero and one. For P discard multisets for which every cyclic order
has adjacent supplementary angles, since then P alone gives a periodic tiling.
The remaining multisets, with exponents denoting multiplicities, are

    (1/2)^2 (2/3)^3       (5/9)^3 (2/3)^2
    (7/12)^4 (2/3)        (4/7)^4 (5/7).

For n = 7 test each against every Q multiset from the two equations.
For n = 8 name the Q value used at PPQ by u, so u = 2 − x − y for two
independently chosen P angles x and y. For each k from 1 through 7 take
v = (6 − ku)/(8 − k). This includes u = v. For every required meeting
(v₀,c), test whether any v₀ − c values of P and c values of Q sum to 2,
allowing unrestricted repetition. The checker performs these small loops
with exact rational arithmetic.

No heptagon choice survives. For the octagon only P with two right angles
and three angles of 2/3 and Q with two right angles and six angles of 5/6
survive the sums. These supply only two right angles on P where three are
required. This proves the claimed obstruction without presuming that a
particular edge pairing or angle assignment is forced.

## Replay and verification

Run from the root with assertions enabled in the locked arisearch environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/flip-dual.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/flip-dual-find.py

The second command is the optional witness generator, OR-Tools CP-SAT with
one worker, seed zero, no time limit. Its printed digits can be compared
with the retained file. The first command verifies the digits directly,
without invoking a solver, and verifies all negative results as follows.

* One variable per rhombus takes values 0,1,2. A second variable per complete
  fan records P or Q. Enumerate the at most 3^7 local assignments per fan
  by the displayed formulas. In separate checks restrict a shape's allowed
  four-tile counts or forbid one meeting in all fully tested rhombi.
* To forbid a meeting, enumerate each rhombus state and all sixteen ways
  of assigning P or Q to its four corners. Remove assignments containing
  the forbidden meeting in either triangle or in the unsplit rhombus.
* Each table stores bit sets of rows by column and allowed domain. Intersect
  these sets to obtain the rows still possible, then delete a value only
  if no such row supports it. An empty table is a contradiction. Probe single
  values and discard them on the same contradiction test. For the octagon
  (3,2) exclusion, recurse if needed on all remaining values of one variable,
  choosing by the number of domains narrowed in the probes. The result is a
  refutation only if every branch contradicts a table. All checks terminate.
  No symmetry reduction, numerical comparison, seed or time limit is used.

Early CP-SAT optimizations, larger suns and exploratory Z3 core searches
are discarded reconnaissance. No extension claim relies on them. A remaining
construction problem is to fit angle words with at least three distinct
values on one tile while allowing both valences at selected corners, then
to obtain exact lengths, plane extension and shape-only forcing. The finite
tests confer none of these properties.
