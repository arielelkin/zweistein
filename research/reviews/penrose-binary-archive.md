# Hostile review of the exhaustive binary archive

18 December 2026. **Pass for the stated finite angular and metric
exclusion, conditional on the length incidence exclusions.** The
input is the 430-face Penrose vertex expansion with one gain per
face, whole-side contacts, two distinct side lengths and two genuine
convex pentagon shapes. The reductions assume no periodic singleton.
The general two-unmarked-convex-tile question remains open.

## Domain and symmetry

The independent checker constructs the split equations by picking
two thick sides with a common length, orienting their endpoints
independently, and linking the nonshared edge labels with a walk of
one thick corner at one endpoint and two at the other. The thick
angle sum is the third row alongside the sums of the resulting
three- and four-corner regions. A separate finite construction takes
each oriented thick side along each thin side. At each juncture of
thin sides it closes the thick walk either immediately or with a
third thick corner. It keeps at most two nonadjacent such junctures.
These unquotiented sets agree with production.

Each word-preserving dihedral action permutes native labels and
preserves the incidence choices as well as equality of side lengths.
Thick orbit keys were constructed by minimizing rational reduced row
forms over all label-preserving orders, rather than inheriting the
production order. The thin action permutes the five ordered corona
rows and preserves the set before quotienting. The two quotients
are independent in coverage: a thick relabeling may change both
kernel and corona, but the moved corona belongs to the full retained
corona set for that word pair before thin minimization. A thin
relabeling fixes the thick kernel. The independent set of orbit keys
and orbit representatives matches production for every pair.

The checker also derives small-region species patterns by
inspecting every complete source link of size ≤5 and cutting
it by every possible diagonal. Endpoint-disjoint chords allow
at most a single cut at these sizes. This independently yields
nine types up to reversal and rotation. Recursing on directed
length-compatible native corners gives precisely the production
signature sets for every pair.

## Coverage by equalities and exact rejection

A positive straight coordinate H can appear only in the last
basis vector of a usable thick kernel, by free-column order.
The corona extension retains that coordinate and each thick
coordinate. Pivoting on an earlier nonzero coefficient fixes
that coefficient from the others, preserving independence
and the straight-coordinate convention. If only the last
coefficient is nonzero, no solution has H>0. Identity prunes
are necessary because all angles are strict and the excluded
supplements give singleton tilings under the hypotheses of
the earlier rank review. A rational affine line has an exact
open feasibility interval. Mixed triple requirements on it
are each either unrestricted or a set of exactly rational
parameters; requiring both takes their intersection.

On every retained subspace, a nonidentity angle equation has a
proper kernel. For the generic projection each region equation
has radix digits of absolute magnitude at most 7M. The bottom
digit of a vanishing sum must be zero modulo 7M+1, hence zero
as an integer. Repeating establishes the identity property.
A failed compulsory ring leaves no possible realization using
only identities for its seven equations. Every actual ring
then uses some nonidentity of its three types, all included in
branching. When the ring passes, either all actual small-link
region equations are identities and thus supported by the
generic projection, or some proper restriction is in the
complete signature inventory. The recursion decreases dimension.
A vector representing an exact point and a generic subspace
simultaneously retains generic status within each shard.

The packed guard width exceeds 14M and so exceeds the maximal
absolute single-lane difference, accounting for up to five
angle terms and the twice-straight term. In both guarded sums
each lane is nonnegative and below twice the guard, so neither
carry nor borrow can change another lane. The two guard bits
are both set precisely at equality. Region propagation starts
with every placement and removes only those with no support
at the checked link. A realization therefore survives all
updates. Passing the local tests is still only a necessary
condition.

The inline metric rejection applies to singleton points.
After propagation, the distinct representatives use a
signature kernel defined by both sums and all satisfied
signatures. Any space represented generically lies in that
kernel. At homogeneous dimension one, arithmetic in the
canonical cyclotomic embedding tests the common real positive
unequal-to-one ratio. The endpoint congruence gate for the
two 00001 words selects one intersection of the unit circles:
strict convexity puts the intervening vertex on the other
side of their centre chord from the aligned exceptional side.
The endpoint test applies to the whole kernel. For affine
lines, the three Laurent polynomials are necessary conditions
even for zero coefficients, and removing monomials cannot
remove unit roots. Exact algebraic arc membership, angle
supplement checks and evaluation of the original closures
give valid rejections. An identically zero system conservatively
leaves the line open. The dedicated earlier arithmetic review
also checks the ring predicate and Laurent solver.

## Evidence and computational provenance

The independent checker verified the exact manifest SHA-256
values, every log header and complete trailer, every declared
half-open interval, exact ZIP membership and the count of
explicit survivor rows against completion counters. It derives
all totals from reconstructed orbit products. The archive
includes 8,225,430 roots. The original metric command reproduced
the retained report byte for byte and affirmed all twelve
exclusions. The inline tally is 69,850 nonreal ratios, 1,002
congruent species, four nonpositive ratios and two unequal
ratios. These are counts across shards with repetitions. The
70 unique downstream representatives yield 43 congruence
rejections, 24 exhaustive line-root rejections and three
constant closure gcds. All 70 concern 00001/00001. The independent
checker also recomputes these outcomes from its own region-signature
inventory. It normalizes H directly by a linear solve, aligns the
exceptional side in both shapes, and solves the equality and reality
of the sums of the four unit directions. Arc membership uses the
exact cosine of the half-width against the dot product with the
midpoint of the arc, an independent equivalent test of angle bounds.
The resulting three exact outcome counts agree with the retained
report.

Conda lock verification passed. The full exact replay omits
the NumPy reconnaissance flag and takes the Python arbitrary
integer and Fraction path, with SymPy rational linear algebra
and Sage cyclotomic and algebraic arithmetic. NumPy and CP-SAT
are imported transitively but are not called for angular or
metric proof decisions. Shared source-board provenance runs
through penrose_vertex_angles.py, penrose_vertex_expand.py and
penrose_spoke_geometry.py, which executes the retained source
prefixes of penrose-branch-edge-fusion-2026-11-21.py and
penrose-center-voronoi-quadrilateral-2026-10-19.py. These are
exact cyclotomic source constructions. The geometry producing
the board, structural isolation and compulsory-ring argument,
and periodic singleton implications remain shared dependencies.
The separate 24-case length incidence input retains the
dependency on CP-SAT returning INFEASIBLE for the twelve
omitted cases. The archive replay never tests those solver
answers or claims an independently certified UNSAT proof.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python scripts/verify_environment.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose-binary-archive.py research/certificates/penrose-vertex-binary-low-rank-exact.zip
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_metrics.py research/certificates/penrose-vertex-binary-low-rank-exact.zip --assert-excluded
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_archives.py replay research/certificates/penrose-vertex-binary-low-rank-exact.zip /tmp/zweistein-binary-exact-replay-sol --workers 4
~~~

Full four-worker regeneration into the fresh directory above exited
successfully. All 1,009 regenerated shard logs matched the retained
archive byte for byte, and the final pass reconstructed all twelve
interval totals.
