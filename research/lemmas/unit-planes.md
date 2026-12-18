# Common side length with five independent angle values

18 December 2026. **Proof with finite computation. [Independent project review](../reviews/unit-planes-independent.md) passed.** No literature priority asserted.

## Statement

Let P be a convex pentagon and Q a convex heptagon, all twelve side
lengths equal, every angle strictly between 90° and 180°. Suppose some
tiling has a limiting positive star inventory of rank at most seven.
Then P and Q admit a translation lattice tiling with 4, 6 or 8 face
orbits. In particular this conclusion holds whenever they tile and the
twelve angles in degrees span a space of dimension at least five over
the rationals. Reflections, unrestricted contacts and omissions of a
species are permitted. The conclusion concerns the existence of an
alternative tiling.

The rank-at-most-six argument is [here](unit-star-rank.md) with
[review](../reviews/unit-star-rank-fresh-2026-12-18.md). Rank seven
with a seven-row extreme support is [here](unit-seven.md) with
[review](../reviews/unit-seven-independent.md). This proof handles all
remaining rank-seven inventories.

## Frequencies and support

Label P corners 0 through 4 and Q corners 5 through b in hexadecimal.
Assign a native numbering to each copy, even if symmetric. The strict
angle inequalities exclude corners in the interior of a side, since
no nonempty sum of corner angles is 180°. Exactly three corners meet
at each vertex. Write a star as a nondecreasing triple of native labels,
or equivalently the vector of their twelve multiplicities. There are
364 such triples.

Anchor tiles in squares of side R. The numbers m,n of P,Q copies and
the number V of vertices satisfy

    5m + 7n = 3V + O(R)
    540m + 900n = 360V + O(R).

The boundary strip of bounded width meets O(R) tiles by the diameter
and area bounds. Thus m−n is O(R), and both counts have order R².
Take simultaneous subsequential limits of all star counts divided by
m. Those stars s with strictly positive limits x_s form the inventory
S. Counting each native label once per tile gives

    Σ x_s s = (1,...,1).

Every star annihilates the column of angle deviations from 120°. The
deviations have the same rational dimension d as the angles, since
the five P angles sum to 540° and their deviations sum to −60°.
The space of rational rows annihilating the deviations has dimension
12−d. Hence d≥5 implies rank(S)≤7.

Consider all nonnegative frequency vectors on S satisfying the same
displayed equation. This polytope is bounded since the coordinates
sum to four. Extreme supports are independent row sets, since a
dependence would permit perturbation in both directions. Conversely
independent supports give extreme points by uniqueness. The extreme
supports cover S, since the original positive solution is a convex
combination of vertices. Their largest size is at least four, since
all twelve labels occur. We are left with rank(S)=7 and largest size
M equal to four, five or six.

## Projection

Take required rows R from the inventory, including an extreme support.
Compute the rational linear projection

    π(t) = t K

where the columns of K are a basis of the right kernel of R. Its
kernel on rows is exactly span(R). Since the all-ones vector belongs
to that span, the projected stars in S have a positive weighted sum
zero and span a space of dimension 7−rank(R). A nonzero projected
vector is replaced by the primitive integer vector on the same ray
after clearing denominators. Only positive rescaling is used, so its
sign is preserved. The zero rays represent the triples in span(R).

For each candidate projected subspace retain **all** triples projecting
into it. These are called allowed. On the branch representing S they
are exactly the triples in span(S), so every one has the correct angle
sum even if absent from the tiling. Required rows are a subset that
must actually occur with positive frequency in this branch.

* At rank six, group the nonzero projections on lines, requiring both
  signs. Both are necessary by the positive dependence. One candidate
  consists of the zero rays and every triple on one such line.
* At rank five, group independent pairs of rays a,b by the nonzero
  exterior product a∧b reduced to primitive integer coefficients, now
  up to sign. This determines their plane because it is exactly the
  set of v with v∧a∧b=0. Every other ray in that plane occurs in an
  independent pair with one of a,b. Thus taking the union of the rays
  in each group and adding the zero rays gives exactly the desired
  triples. There must be two coordinates for which the corresponding
  two-by-two minor of a,b is nonzero. Use these coordinates as an
  injective planar projection. For each nonzero direction v in this
  group require determinants det(v,w) of **both** signs as w varies
  over the group. Indeed the projected S spans the plane, so at least
  one of those determinants with w in S is nonzero. Their weighted
  sum over S is zero. This argument also applies if v is absent from
  S. The test only needs necessity.

## Enumeration

A label occurring once in an extreme support forces its row's weight
to one. That row must contain three distinct labels absent everywhere
else. Remove all such isolated triples. The r remaining rows use
k=12−3(M−r) labels with 2k≤3r. The following cases cover every S.

1. For M=6 the possible (r,k) are (3,3),(4,6). Take these six rows as
   R. The [transposed incidence generator](../searches/unit_seven.py)
   of the seven-row argument also works with these smaller residual
   blocks. It assigns each residual label a column of at least two row
   indices with multiplicity, exhausting capacity three at every row.
   Sorted columns always start with the least index with unfilled
   capacity. Permute all rows to identify equivalent column lists.
   Retain independent rows with strictly positive exact balance.
   There are five forms for each block size. Apply the line test.
2. For M=5 there are three isolated triples and two rows on three
   twice-used labels. Apart from duplicate rows, the two rows must be
   aab,bcc, up to renaming. These five rows form R. The 18,453 distinct
   candidate planes yield 1,218 after the determinant test.
3. For M=4 all extreme supports partition the twelve labels into four
   triples. Fix the root partition 012 345 678 9ab. There are 15,400
   possibilities for a second partition. The two partitions together
   have rank four, five, six or seven in respectively 1, 54, 1,251 and
   14,094 cases by direct elimination. For rank seven take their union
   as R and all triples in its span. For rank six use the line test
   with the union as R, yielding 52,731 lines across these partitions.
   Finally, if every second partition in the actual inventory adds
   at most one dimension, then three of those adding one must jointly
   increase rank by three. This follows by the union of extreme supports
   and basis selection in the quotient by the root. Try all triples
   of the 54 possibilities and keep each union of rank seven, giving
   24,660 more systems with their triples in the span. These cases may
   overlap.

Place residual labels and isolated triples using the [placement
enumeration](../searches/unit_star_rank.py) audited
[here](../reviews/rank-regular-independent.md). Choose the set of k
residual slots and a partition of the remaining slots into isolated
triples up to the two dihedral actions. This gives 158, 588, 130 choices
for k=0,3,6. Assign residual slots up to automorphisms preserving the
residual rows as a set. Such a permutation acts on the full subsequent
list of projected spaces, since the test ranges over all 364 triples.
Likewise reordering isolated triples or their internal labels merely
permutes the list of projected spaces or of second partitions. The two
dihedral actions preserve cyclic adjacency up to reversing traversal,
which is allowed independently on both species.

The [enumerator](../searches/unit_planes.py) first tests unsigned
endpoint availability. For each allowed star enumerate the eight
independent choices of which native neighbor points along the ray
toward the next sector in the sorted cyclic order. Reversing the
whole configuration represents the other cyclic order. On each ray
the two incident labels advance to their respective chosen neighbors
at the remote endpoint. Each required star must admit some arrangement
with all three resulting pairs present in allowed stars. Exclude an
allowed triple of three distinct P corners, since their normalized
excesses (angle−90°)/90° would sum to one, already the sum of all
five positive P excesses. The signed test now records the two native
steps as well as the two labels, reversing the steps at the remote
endpoint. Delete arrangements with any missing remote ray until stable,
still requiring every row in R to survive. On projected lines require
both signs among survivors, and on projected planes repeat the
determinant test on the surviving directions.

These deletions preserve every positive star. Refine counts by signed
arrangements and pass to a further subsequence. Some realization of
each positive star has positive frequency. Each remote endpoint must
have some positive supporting realization, since one endpoint serves
boundedly many requests. The same holds for any fixed neighborhood
depth, including the subsequent crown test. Projection tests still apply
since all of S must survive.

| M | Systems | Placed | Unsigned | P test | Signed | Projected | Distinct allowed sets up to dihedral actions |
|---|---:|---:|---:|---:|---:|---:|---:|
| [4](../certificates/unit-planes-4.json) | 91,485 | 14,454,630 | 82,998 | 52,609 | 14,593 | 7,789 | 815 |
| [5](../certificates/unit-planes-5.json) | 1,218 | 2,148,552 | 4,755 | 2,919 | 599 | 151 | 63 |
| [6](../certificates/unit-planes-6.json) | 448 | 4,033,080 | 4,237 | 1,444 | 384 | 235 | 56 |

Search counts include duplicates. Across the three files the union
has 828 distinct allowed sets up to the two dihedral actions. Required
systems are retained under the same reindexing.

## Terminal verification

The [verifier](../searches/unit_planes_verify.py) starts from those
828 sets. It checks rank seven and closure under all triples in the
span. All decisions use exact arithmetic.

* In 66 cases the polytope of nonnegative normalized excesses with
  every allowed triple summing to one and the P sum one is empty or
  some coordinate vanishes at every vertex. Each label occurs, giving
  boundedness. Strictly positive solutions are impossible.
* In 91 more cases the available stars after reciprocal crown pruning
  have rank below seven. Use the [oriented corner checker](../reviews/obtuse_four_oriented.py)
  as in [unit-seven](unit-seven.md). Each oriented tile receives
  cyclic side mates. At each corner these determine an allowed star
  using the host, preceding mate and successor of the current mate.
  For a side p with consecutive mates j,k,l the facing crown must have
  side k with consecutive mates next(l),p,prev(j). The order reverses
  across the common edge, and each flanking tile presents its other
  incident side. Delete unsupported crowns to stability. Each positive
  star supplies a positive host crown in the original tiling after
  refinement, so the resulting star rank must be at least seven.
* The remaining 671 cases all have [formal quotient records](../certificates/unit-planes-records.json)
  using only allowed stars. The original 143 records comprise 77 with
  four faces, 2 with six, 52 with eight and 12 with sixteen. Checking
  containment in this order covers respectively 424, 4, 231 and 12
  systems. These counts do not claim minima for any metric.

The oriented checker verifies the signs of the faces, equal counts
of the two species, a connected face graph, side involution with no
fixed points and triangular vertex links. The sign string lists
pentagons first, then heptagons. A minus sign reverses the order
starting at the same first corner. The base64 suffix gives side mates
in the concatenated oriented face words. Gluing with reversed boundary
traversal yields a compact connected oriented flat surface since the
sides all match and each vertex has total angle 360°. Its complete
simply connected flat cover develops isometrically onto the plane.
Deck transformations are free orientation-preserving plane isometries,
hence translations, forming a lattice by compactness.

## Eliminating the sixteen-face requirement

Eleven of the last twelve systems fail joint unit-side polygon closure.
The verifier applies the [rational shape exclusion](unit-seven.md#rational-rejection-of-shape-closure)
to each. It covers the closed polytope of normalized exterior turns
by midpoint cuts and bounds the complex sums of unit edge directions
by affine Taylor approximations with convex rational error bounds.
The eleven searches use 2,615 nodes and 1,313 excluded leaves. No
depth limit is reached.

The remaining system is

    015 037 0ab 156 247 28b 367 389 49a 6ab.

Write t for exterior turns in radians. Each triple sums to π.
Subtracting the equations for 0ab and 28b, and those for 389 and
49a, gives

    d = t₀ − t₂ = t₈ − tₐ = t₄ − t₃.

Here is the relevant special case of the [equilateral pentagon
order argument](obtuse-three-completion.md#ordering-an-equilateral-pentagon).
Rotate the five unit sides so sides 0 and 1 point at angles −t₁/2
and t₁/2. Sides 2 and 4 point at t₁/2+t₂ and −t₁/2−t₀, and side
3 points at t₁/2+t₂+t₃=π−d by the turn sum. Closure in the transverse
direction gives

    0 = −2 cos((t₀+t₁+t₂)/2) sin(d/2) + sin d.

Since t₃+t₄<π, the cosine is negative. Since |d|<π/2, both terms
have the same strict sign if d is nonzero. Therefore d=0. In particular
28b implies 08b. The verifier checks a further four-face code, stored
under `extra`, by augmenting the system with 08b and comparing row
ranks after the gluing stars are added.

## Replay and limits

Run the following deterministic commands with assertions enabled in
the locked Linux x86-64 Python and Sage environment. Each command is
single-process with no seed or wall-time limit. There is no solver
failure inference. The shape check fails its assertion on any unresolved
leaf at depth 60. The retained records use the existing bounded
side-pairing search only for positive witnesses.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 4
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 5
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 6
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes_verify.py --regenerate

All four replays completed and matched the retained evidence.
Generation used `--write` on each script. Omitting `--regenerate` from
the final command checks the positive records directly. The original
attempt at excluding all twelve systems geometrically failed at depth
60 on the displayed exceptional system. No exclusion uses that attempt.
The four-face code replaces it.

There is no verified new plane metric here. The proof applies to every
actual realization covered by the hypotheses. An aperiodic pair in this
family must have angle dimension at most four and every limiting positive
inventory must have rank at least eight. For rank eight the projection
by a size-seven extreme support again needs a line with both signs,
and a size-six support needs a plane. These shortcuts alone do not
handle size-eight supports. The [raw counts](../searches/unit_star_cost.py)
for the latter exceed 23 billion placements, motivating earlier
angle-order or endpoint constraints before placement.
