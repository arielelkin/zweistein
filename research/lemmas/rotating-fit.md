# Fitting the 197 + 175 rotating dual

19 December 2026. **Finite obstruction.**
[Independent review](../reviews/rotating-fit.md) passed. No priority claim. See the [source
question](../literature/two-convex-primary-boundary-2026-10-19.md)
and [degree construction](rotating-dual.md).

## Result

Take exactly the straight, nonuniform depth-four triangulation on line
two of [the degree certificate](../certificates/rotating-dual.txt).
For each closed fan of triangles require a whole-edge dual tile with a
native corner for each incident triangle, in that cyclic order. Require
the indicated sides to match and three corners to meet at every triangle
of three closed fans. Let all degree-five tiles be congruent copies of a
genuine convex pentagon P and all degree-seven tiles copies of a genuine
convex heptagon H. Either hand may be used independently. There is no
constraint on the positions or directions inherited from the source.

**Any such realization needs at least four distinct interior angles in
total, with at least three on one shape.** No restriction on side lengths,
angle rationality or singleton tilability is needed. The obstruction uses
a formal fit in which all indicated angles and edge labels match but the
heptagon cannot close.

The [direct test](../searches/rotating-fit.py) reads the specified
triangulation using the fan and face ordering in the
[degree checker](../searches/rotating-dual-check.py). There are 197 P and
175 H positions. The 641 triangles with all three positions present have
10, 232, 348 and 51 instances with respectively 0, 1, 2 and 3 H positions.
There is a P all five of whose neighbors are H. Both species have positions
whose entire neighbor list consists of closed fans. Thus every angle and
side of either polygon occurs in the complete triangles.

## Reducing to three angle symbols

Subtract 120° from each interior angle. The resulting deviations total
−60° on P, +60° on H and zero at each complete triangle. Neither shape
can have only one angle, by the pure triangles and the unequal deviations
of the two polygons from zero total.

If both have two angles and their alphabets are disjoint, at least one
has no zero deviation. Its deviations must be x and −2x for some nonzero
x by its pure triangle. A triangle with two of that species requires
the other species to have deviation −2x, x or 4x. Only 4x is possible
by disjointness. Its pure triangle requires the remaining symbol to be
−2x or −8x, or zero if the pure triangle uses only zeros. Disjointness
excludes −2x. Neither {4x,−8x} nor {4x,0} contains a pair summing to
−x or 2x, contradicting the other mixed triangle. It therefore suffices
to exclude three or fewer angles in total.

For two deviations the only possible ratio is −2 to 1. For three,
represent each triangle by its vector of symbol counts. Any two distinct
rows of sum three are independent. If two occur, take the cross product
of their rows and divide by the gcd to recover the deviations up to
scale. Take both signs, sort, and discard repeated entries. Iterate all
pairs of the ten possible rows. This and the two-symbol case give the
integer alphabets

    (−2,1), (−1,2), (−4,−1,2), (−2,0,1), (−2,1,4), (−1,0,1), (−1,0,2).

For words a and b of lengths five and seven on a chosen alphabet, use
all letters between them, require k = −sum(a) = sum(b) positive,
and require −2k < x < k at each letter x. Indeed the angles are
120° + 60° x/k. Each species separately must allow a zero-sum triple
of letters with repetition. Take representatives up to rotation and
reversal independently on each word.

If all complete triangles have the same row, then with three symbols
each must occur once per triangle. All three symbols occur on each
shape. Each occurs at least four times on the combined pair of words,
since three slots could give at most 3 × 197 < 641 incidences. Thus
each occurs exactly four times. Multiplicities 2,2,1 on P would give
the singleton angle 180° by subtracting the pentagon sum from twice
the triangle sum. Multiplicities 3,1,1 force the repeated angle to
be 90°. Encode that angle by −1 and the other two by 0 and 1 in
either order. In this case only, require distinct symbols at each
triangle as well as a zero sum. The two other angles remain free.

## Matching angles and side labels

First run the following tests with a constant side label. Number corner
slots cyclically and let side i run from corner i−1 to corner i.

1. For each distinct cyclic list of neighbor species at a fully
   surrounded position, try all readings in both directions around
   its host word. For each host side choose a neighboring side of
   matching label, read in either direction. A state consists of the
   neighbor's first corner and the label of its incident side preceding
   the match. The choice gives a final corner v and a following side
   label z. At host corner y the next state must be (−y−v,z).
   In the distinct case exclude y = v. Require a closed path around
   the host for some reading of each list.
2. On every complete triangle in counterclockwise source order, list
   the triples of native corner indices and signs of traversal that
   match all three side labels and satisfy the corner rule. For one
   position, let i be the current slot and s = ±1 the increment as we
   go around its fan counterclockwise. The edge to the next position
   in triangle order has side index i for s = 1 or i+1 for s = −1,
   and the edge to the previous position has the other index. Across
   an edge from the first to the second position, the triangle on
   the other side uses the preceding slot i−s at the first and the
   succeeding slot at the second, retaining both signs. The checker
   packs a slot and sign as 2i + [s = 1] and a pair in base 16. Delete
   each triple lacking a supporting pair on an adjacent complete
   triangle, repeating to stability. An actual assignment survives
   every deletion.

Of 413 inputs, 162 pass the first test and 23 pass both. These are
necessary conditions only. See the [transcript](../certificates/rotating-fit.txt)
for the surviving words.

None of these pentagons can be equilateral, by the following direct
checks on the list.

* For alphabet (−4,−1,2) all listed P words have k = 5 and an adjacent
  pair −4,−1. The angles 72° and 108° force antipodal side directions
  across the pair. With equal lengths these sides cancel. The other
  three unit vectors would then have directions spaced by 120°, impossible
  since all turns are multiples of 36°.
* The four consecutive −2 entries of (−2,−2,−2,−2,1) give four turns
  of 540°/7. Five unit vectors in this progression cannot sum to zero,
  as the common rotation does not have fifth power one.
* Three consecutive right angles give two cancelling opposite pairs,
  leaving one nonzero vector. This covers the remaining P words except
  (−1,−1,0,0,0). For that word the side directions from the common side
  of the rights are 0°, 90°, 150°, 210°, 270°, giving horizontal sum
  1−√3 with unit lengths.

Assign binary labels as any function of numerical length nonconstant
on P. Such a function exists by nonequilaterality. Both labels occur
on H by the P with all H neighbors. Complement both words if necessary
to have at most two ones on P. For each of the 23 angle inputs repeat
both tests over every such binary word pair modulo the symmetries
preserving the angle words. A symmetry sending corner i to j+s i sends
side i to j+s i+[s = −1]. The 34,734 cases give 1,386 passes around
individual hosts and exactly one pass after triangle propagation.

This last case has P angles 90°,90°,120°,120°,120° and H angles
120°,120°,120°,120°,120°,150°,150°. A single side on each tile has
label one, between the two exceptional angles. These sides are
intrinsically distinguished, so there is no ambiguity from word
symmetries. The same result holds for **every** binary test on the
actual lengths nonconstant on P. For any length class occurring once or twice on P, give it label one
and all others zero. It must consist on P of just the distinguished
side. Three or more classes on P would require at least two such
classes, so P has exactly two lengths. H has no additional length, since its label
could then be toggled independently. Thus its six other sides all have
equal length. Taking its distinguished side in direction 0°, the six
others have directions 30°,90°,150°,210°,270°,330°. They cancel in
pairs, forcing the distinguished side to have length zero. This proves
the obstruction.

## Why the last label pair survives

The [matching certificate](../certificates/rotating-fit-matching.txt)
lists 159 disjoint P–H contacts by zero-based indices of closed fans
sorted lexicographically by source coordinates. Each of the remaining
54 positions has a neighbor outside the closed fans. Put the special
side on the matched contact or, for these remaining positions, on
such a boundary edge. Then every complete triangle has either no
special side and three 120° corners, or one special side giving
90°,150°,120°. This is a genuine solution of the formal tests. The
positive-length failure cannot be inferred merely from lack of a
combinatorial assignment.

## Replay and scope

With assertions enabled, Python 3.12.16 in the locked environment,
the first command checks the positive certificate and runs the full
finite exclusion without a solver. The second optionally regenerates
the matching by choosing a Boolean per unlike contact, requiring
exactly one at positions surrounded by closed fans and at most one
elsewhere. OR-Tools CP-SAT 9.15.6755, one worker, seed zero. Both
completed without time limits.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rotating-fit.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rotating-fit-matching.py

Earlier timed CP-SAT probes and preliminary mask and propagation
implementations are discarded reconnaissance, including a reflected
side indexing error fixed before the retained run. No proof depends
on those probes. No actual tiling is constructed. Four or more angles
with three or more on one shape remain open, as do different diagonal
choices. The matching interprets the surviving labels using local
P–H pairs but supplies neither an all-depth dissection rule nor
shape-only forcing.
