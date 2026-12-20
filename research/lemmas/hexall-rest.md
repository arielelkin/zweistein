# Three lengths with one hexagon using fewer

20 December 2026. [Independent review](../reviews/hexall-rest.md) passed.
No realization or priority claim.

**Theorem.** Two genuine convex hexagons using three distinct side
lengths in total, one using at most two, admit a doubly periodic
tiling if they admit any tiling. Together with the [other three-length
case](hexall-three.md) and [four or more lengths](hexall.md) this
covers all pairs with at least three lengths. Reflections, original
partial contacts, arbitrary real angles and omission of a species
are allowed.

Use the [honeycomb reduction, frequencies and flat gluings](hexall.md).
Retain its notation for corners and sides. In the signed frequency tests
one may take the deviations aᵢ with either sign. Throughout the new
tests take aᵢ to be the **exterior** turn βᵢ minus π/3, at the start
of side i. A legal triple still has sum zero. As before, if opposite
sides i and i+3 have equal lengths, a zero sum on corners i+1 through
i+3 gives a periodic tiling. We exclude these zeros in a putative
counterexample.

## An inequality for three equal pairs

Consider a cyclic shift with side lengths X,Y,Y,X,Z,Z, allowing
coincidences among X,Y,Z. Put

    d = β₀ − β₄,    f = d + β₁ − β₃,    g = β₁ + β₂ + β₃ − π.

Then g ≠ 0 by the opposite-side test. We have |d| < π, |f| < 2π
and |g| < π. Closure gives

    Y cos(β₂/2) exp(if/2) = X sin(g/2) exp(id/2) + Z cos(β₅/2).

Indeed, use increasing direction arguments θᵢ, and divide the sum of
the side vectors by 2 exp(iμ), where μ = (θ₄+θ₅)/2. The mean directions
of the first and fourth, and the second and third vectors differ from
μ by −π+d/2 and −π+f/2 respectively. The cosine of half the first
pair's separation is −sin(g/2).

* If d = 0 then f = 0 by the imaginary parts.
* If d ≠ 0 and g > 0 then f lies strictly between 0 and d by the
  direction of a positive combination.
* If d ≠ 0 and g < 0 then f and d have opposite signs by the imaginary
  parts. Thus |f| < π since |f−d| < π. If also X = Y then |f| < |d|.
  Indeed −g < π−β₂, so sin(|g|/2) < cos(β₂/2). Compare absolute
  imaginary parts and use strict monotonicity on [0,π/2].

All these conclusions are linear conditions with disjunctions.

## Ray presence and failed disks

The full signed frequency test works well for 238 word pairs.
For the remaining 60 use nonnegative real weights on unsigned triples
of native indices. Require all corner totals with multiplicities and
positive mixed weight as in the signed test. A positive weight implies
zero angular sum and that some signing and ordering of this triple has
all three rays present. Presence is a Boolean shared by a ray and its
far ray. Each present ray at each end must belong to some signed link
having zero angular sum and the other two rays present. Use the same
initial pruning as in the signed test. These are necessary conditions
by adding the signed counts and taking presence from actual occurrences.

A failed disk now gives an angular implication. For a set M of unsigned
triples, allow all surviving signed links except those over M. If no
disk with the specified species at its center can occur, at least
one triple in M has zero angular sum. Indeed a whole-plane field
avoiding those triples restricts to such a disk. We may fix the center
at slot zero with positive sign by a lattice symmetry.

Each label of a cell gives its native corner at slot zero and its sign.
In addition to requiring allowed links at every internal triangle, the
test requires adjacent pairs to extend to the triangle on the tested
side, even outside the disk. A whole-plane field meets this condition.
During exhaustive search two labels are interchangeable if for each
of the six directions the ordered pairs of neighbor labels completing
a triangle with them are identical. Replacing a label by its chosen
representative preserves every incident triangle in the field. Thus
it is enough to test one representative away from the fixed center.

## Verification

The [verifier](../searches/hexall_rest.py) forms all six-letter words
on three fixed names up to dihedral symmetry. It tests pairs using all
three names with the second word using at most two, prunes links and
compares the set of surviving joint orbits to the [certificate](../certificates/hexall-rest.json).
There are 298 orbits, with 4,697 conditional gluings and 6,835 disk
exclusions in total. The gluing format is unchanged.

| Mode | Orbits | Checks |
|---|---:|---|
| F | 238 | Full signed test including its own signed disk format |
| px, pb | 9 | Ray presence |
| pg | 11 | Ray presence and the three-pair inequalities |
| pe | 39 | As pg, with equilateral normalization where applicable |
| ps | 1 | As pg, with the additional checks below |

For each ray presence mode a disk record gives the native center
0 or 6, radius 1 through 4, and hexadecimal mask for M. Bit zero
corresponds to the lexicographically first sorted triple of indices
among initially pruned links, with duplicate triples removed. The
mask indices precede any equilateral restrictions.

In pe, when the second word is constant, apply the
[equilateral order lemma and monohedral alternatives](hexall-equilateral.md)
to this species. Its even deviations E and odd deviations O in opposite
pairs satisfy the order and spread bounds there, including simultaneous
ties. Require T = Σ Eᵢ / 2 positive and T < Eᵢ−Oᵢ < 2T. Exclude all
zero sums on three distinct corners of this species, and delete their
links.

In ps, the word is 000001/000002. Reverse each face independently
by the corner map i ↦ 5−i within its block, preserving its exceptional
side, to make a₀ ≥ a₅ and a₆ ≥ a₁₁. Exchange the faces and rename
the exceptional lengths if needed to ensure a₀−a₅ ≥ a₆−a₁₁.
For any cyclic shift such that sides 1 and 3 agree and sides 2
and 5 agree, exclude the zero sum on corners 0,1,3. The four-face
involution in the [equilateral proof](hexall-equilateral.md#consequences-for-two-equilateral-species)
only pairs equal indices and those two side pairs, so applies here.

Replay in Python 3.12.16 with Z3 4.16.0, trusted on exact linear real
arithmetic. The verifier has no search or time limits. With no
arguments it checks coverage and all systems. One or more twelve-digit
keys select individual systems for diagnostics.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_rest.py

The exploratory search used signed frequency models as in the
[four-length producer](../searches/hexall_produce.py), switching to
ray presence for difficult cases. On each model it looked for
a compatible torus on up to 16 honeycomb cells, or a small direct
gluing, a failed disk of radius at most four, then larger quotients
up to 36 cells. For px the disk mask excludes all triples failing the
model's angle equation. Later modes can keep only a subset encountered
during backtracking. The exploratory solver used varying refinement
and time budgets, up to 5,000 refinements with 60 seconds per query
in the last mode. Timeouts and failure to find gluings contributed
no exclusions. Replay checks every positive gluing and every claimed
disk obstruction directly.

This result leaves the two-length case open.
