# A small integer projection and four equilateral tilings

18 December 2026. **Proof with finite computation. [Independent project review](../reviews/unit-projection-independent.md) passed.** No literature priority asserted.

## Results and scope

Take a strictly obtuse equilateral pentagon P and a strictly obtuse
equilateral heptagon Q, with a common side length normalized to one.
All angles are strictly below 180°. Reflections, partial contacts and
omission of either species are allowed. Write the twelve native
deviations as δ = (angle − 120°)/60°. A star is a multiset of three
native labels, giving a row of twelve multiplicities.

Call a collection S of stars balanced if every star annihilates δ and
there are strictly positive weights giving the all-ones vector as their
weighted row sum. Its rank is its rational row rank. Actual limiting
positive inventories are balanced by the [boundary argument](unit-planes.md).
The strict inequalities force trivalent whole-edge contacts. Both
species have asymptotically equal counts. A balanced collection is an
algebraic hypothesis and need not be the inventory of the given tiling.

1. For a balanced S of rank r = 8, 9 or 10, there is a nonzero primitive
   integer column t annihilated by S with at least 11−r zero entries,
   at most r−2 different nonzero absolute values, and every entry of
   absolute value at most 16, 24 or 40 respectively.
2. Suppose P is nonregular, the pair tiles, and there is a balanced
   S of rank ten. The deviations then span a rational vector space V
   of dimension two. Choose a nonzero a in V as follows. It may be
   any nonzero deviation. If at least two native angles are 120°, it
   may also be the difference of two distinct deviations. Suppose that
   for some such choice the projection to V / ℚa has at most eight
   distinct nonzero absolute values in any rational coordinate. Suppose
   further that the number of **distinct signed** projected values,
   counting zero, is at least the number of distinct original values
   minus one. Then the pair, up to scale and congruence, is one of
   exactly four examples below. All four satisfy the hypotheses and
   admit lattice tilings with four, six or eight faces per cell.
3. If in part 2 the balanced rank-ten set must be a limiting positive
   inventory of an actual tiling, exactly the α pair remains. This
   statement uses the convention of freely assigning native numberings
   to symmetric copies.

The first projection condition in part 2 is automatic for at least one
a by the proof below. The second permits one pair of distinct deviations
to have the same image, including a possible coincidence at zero.
The classification leaves open configurations
where every such projection merges more distinct values. It also
leaves lower ranks outside part 2. A regular P is independently covered
by the [regular-pentagon theorem](regular-multiple.md).

## The α pair and a common Laurent factor

In degree units let α be the unique root in (20°,30°) of

    1 + 2 cos(3α) + 2 cos(4α+60°) = 0.

The function decreases strictly on (18.75°,30°), is positive at 20°
and equals −1 at 30°. Starting at zero with first edge heading east,
take unit steps with the following exterior turns at the vertices.
Turn i is taken before side i, so turn zero occurs at closure.

    P   60+α, 3α, 3α, 60+α, 240−8α
    Q   120−4α, 3α, 180−6α, 5α−60, 5α−60, 180−6α, 3α

The turns lie in (0°,90°) and each list sums to 360°. Orient P with
side 1 east and Q with side 3 east. Each other heading occurs together
with its negative. For P the two positive headings are 3α and 4α+60°.
For Q the three are 5α−60°, 120°−α and 120°+2α. With w = exp(iπ/3)
and z = exp(iπα/180), multiply the direction sums by z⁴ and z⁵
respectively. This gives

    p = w z⁸ + z⁷ + z⁴ + z + 1/w
    q = z¹⁰/w + w² z⁷ + z⁶/w² + z⁵ + w² z⁴ + z³/w² + w
    w² q = p (z−1)(z+w)
    p = w (z−w)(z+1) (z⁶ + w z⁴ − z³ + z²/w + 1).

Thus both close exactly. The last sextic and the stated angle interval
specify z algebraically. Strict convexity follows since relative to the
line of each directed side the transverse positions first increase and
then decrease to zero, with strict increase on the first following
edge and strict decrease on the last. The [motif verifier](../searches/unit_projection_motif.py)
checks the factorization, exact direction sums, edge identifications and
lattice offsets in the sextic quotient over ℚ(w). Conjugation on this
embedding sends w and z to their respective reciprocals.

Use two positive P faces followed by two positive Q faces. Number all
sides consecutively in that order, each face starting at its own side
zero. Pair sides by reversed traversal, with the mate of side i read
from byte i of the base64 data after the dot.

    ++++.BgsVDhEMABcQExYBBRIDFAgEDQkPAgoH

The verifier checks a fixed-point-free involution, degree-three links
using successor of mate, and a total exterior turn 180° at every link.
The cell is connected, as checked by developing all faces from the
first. Hence the paired polygons form a compact oriented flat surface.
Its complete simply connected flat cover is isometric to the plane.
Every deck transformation acts freely and preserves orientation, so the
deck group is a translation lattice by compactness. The verifier also
finds two seam offsets whose oriented determinant is the total area and
checks that all seam offsets are integral combinations of them.
The [drawing](../certificates/unit-projection-motif.json) has permanent
ID `unit-projection-four`. A decimal editorial comparison found no
matching pentagon distance signature among the 675 other display records
examined during generation. It has no role in the proof.

## Three β pairs with a common pentagon

Let 15° < β < 20° be the angle with sin β = 1/(2√3). The lower
bound follows by squaring the exact sine of 15°. For the upper bound,
3 sin(20°) > sin(60°) by the triple-angle identity. The unit complex
number z = exp(iπβ/180) equals (√33 + i√3)/6. With w as above its
quadratic equation is z² − (2w−1)z/3 − 1 = 0. Take the following
turns in the same convention.

    P    120−2β, 60, 60+β, 60+β, 60
    Q₄    60+β, 60−2β, 60, 3β, 60, 60−β, 60−β
    Q₆    60+β, β, 60, 60, 60, 60−2β, 60
    Q₈   120−2β, 60, β, 60, 60+β, 60−β, β

All turns are strictly between 0° and 90° and each list totals 360°.
With side 2 east on P, the other headings are ±(60°+β) and ±(120°+β).
Their sum together with the east side is 1−2√3 sin β. The motif
verifier checks all four closures by multiplying the powers of w and z
for the successive turns and summing the resulting headings modulo
the quadratic. Strict convexity follows as before.

The subscripts are the cell sizes exhibited. The gluing strings use
the same convention, with a minus sign denoting a reflected face.
Such a face starts at native vertex zero, then takes the remaining
vertices in reverse native order. There are equally many P and Q,
all P listed first.

    +++-.EgcKFg0UCwERDwIGEwQVCRcIAAwFDgMQ
    ++++++.CwUPGh4BChYhEAYAHRMXAgkgGA0jGwcOEh8DFSIMBBkRCBwU
    ++--++--.JBAqKBYmFCANGC0bGQgfKwEjLx0GJQQnCQwhCywTLg4HGikRABUFFwMiAg8cCh4S

The same exact gluing and lattice tests apply. The
[three drawings](../certificates/unit-projection-beta.json) have IDs
`unit-projection-beta-4`, `unit-projection-beta-6` and
`unit-projection-beta-8`. Their pentagon had no matching distance
signature in the same initial comparison. The Q turn multisets
distinguish the three partners. No minimal cell claim is made.

### Checking the hypotheses on the four examples

Write a deviation as a pair of integer coefficients in the basis
(1,α/60°) or (1,β/60°). These are rationally independent, since otherwise
the tilings would have rational angles, excluded by the
[rational-angle theorem](rational-equilateral-heptagons.md).
List the distinct coefficient pairs lexicographically with labels
starting at zero. The following triples all sum to zero. The fourth
column gives a projection by its two coefficients, so e.g. (1,1)
maps (x,y) to x+y.

| Example | Deviation vectors | Triples with weights | Projection |
|---|---|---|---|
| α | (−3,8) (−2,6) (−1,4) (0,−1) (1,−3) (2,−5) | 045 135 144 234 each once | (1,0) |
| β₄ | (−1,2) (0,−1) (0,0) (0,1) (0,2) (1,−3) | 035 114 123 222 each once | (1,1) |
| β₆ | (−1,2) (0,−1) (0,0) (0,2) (1,−1) | 014 113 once, 222 twice | (2,1) |
| β₈ | (−1,2) (0,−1) (0,0) (0,1) (1,−1) | 014 twice, 123 222 once | (0,1) |

The listed rows are independent by direct elimination. Their weighted
counts give exactly the native multiplicities. Split the weight of
each triple uniformly over all choices of native slots of its labels,
including repetitions. This balances every slot individually.
For any two slots of the same label, subtract two lifted rows differing
only at one occurrence to get the difference of the corresponding unit
vectors. These differences span the kernel of merging equal labels,
so the lifted rank is twelve minus two. The first and third projections
kill a nonzero deviation. The second merges labels 0 and 3. The last
merges labels 1 and 4. In all four cases the stated projection condition
holds. This verifies the balanced-star hypothesis independently of the
actual inventory of the displayed lattice.

## Why eight magnitudes suffice

Let K be the right kernel of S over ℚ. Impose 10−r independent
coordinate zeros on K, possible by elementary linear algebra. The
resulting space L has dimension two. Express its twelve coordinate
functionals as vectors vᵢ in ℚ² using any basis. There are k ≤ r+2
distinct nonzero vectors. Each star gives a triple of vectors summing
to zero. Merge equal vectors and discard the zero vector coordinates.
The resulting equations on the k labels have nullity exactly two.
Indeed any scalar solution lifts by repeating equal labels and restoring
zeros, giving a member of K satisfying the imposed zeros. Conversely
every member of L gives such a solution.

Partition the k nonzero vectors into J classes by proportionality.
A triple either lies on a line through zero or has three distinct
nonzero vectors on different lines. There are at least J−2 different
triples of the latter kind. The equations from lines alone admit at
least J free scalars by independently scaling each line, and each
further row removes at most one dimension.

Project along a class C of size h by applying a rational linear
functional with kernel that line. Let m be the number of distinct
nonzero absolute values of its outputs. If k ≤ 6 any class gives
m ≤ 5. For k ≥ 7 we claim that some class gives m ≤ k−4. Otherwise
each h ≤ 3. Make a graph on the k−h other vectors, joining the two
outside labels of each noncollinear triple meeting C. It is simple
because the two vectors determine the third. The projection is nonzero
on each outside label, and the endpoints of every edge give opposite
values. Hence the graph is bipartite. If it has at least 4−h edges,
choose that many. At most three edges of a simple bipartite graph
form a forest. They impose at least 4−h identifications of absolute
values, giving m ≤ k−4. Thus the number of edges for each C is at
most 3−h. Each noncollinear triple is counted three times, so

    3(J−2) ≤ 3J−k,

contradicting k ≥ 7. This proves m ≤ r−2 in every case.

Clear denominators and divide by the positive gcd, obtaining t. The
chosen class kills a further independent coordinate, so this column
spans the one-dimensional space left in K after all chosen zeros.
The all-ones vector belongs to the row span, so Σ tᵢ = 0. Write the
positive magnitudes in increasing order u₁,…,uₘ. Replace each coordinate
by its signed magnitude variable or zero. Every star is now either
identically zero or a relation uᵢ + uⱼ = uₖ, with repetitions allowed
and i ≤ j < k. These relations have rank m−1, since any scalar solution
lifts to the same one-dimensional space.

## Exact enumeration of projected values

The [projection code](../searches/unit_projection.py) lists the possible
positive magnitudes for m from one through eight. Use positive gaps
gᵢ = uᵢ−uᵢ₋₁ with u₀ = 0. Each candidate relation has ones on the
first i gaps and minus ones on gaps j+1 through k. Select m−1
independent relations in increasing row order by exact elimination.
Any resulting nonzero row of only one sign excludes positive gaps.
At rank m−1 back-substitute, normalize the positive integers by gcd
and deduplicate. The empty system for m=1 gives (1).

Assign each magnitude its positive sign, negative sign or both. Fix
the first one-sided magnitude positive by global negation. Include
zero. The bit sets in the code represent these sign assignments. For
each relation, the two smaller magnitudes need a common available
sign and the third needs the opposite sign. Updating the count
thresholds in descending order counts each relation at most once.
Require at least m−1 relations and test their actual rank. Add a
multiset of the available signed values to reach twelve slots, requiring
sum zero. A preliminary rejection uses the largest possible absolute
sum of the missing terms.

Write s for the number of distinct signed values including zero and n
for the vector of their multiplicities. On these s labels take all
zero-sum triples. If zero occurs just once, omit the all-zero triple.
Indeed the sole zero belongs to the chosen class and its coordinate
on L is nonzero. Collapsing equal signed coordinates of the original
star rows yields a subsystem with positive weights giving n. Its
rank is at least s−2 in every case. Indeed any column annihilated
by the collapsed original stars and zero on this label lifts to K
satisfying all imposed zeros and the additional projected anchor zero.
The latter space has dimension one. Dropping that single zero-label
condition leaves dimension at most two.

Reduce the equations for nonnegative star weights by integer row
operations. Reject inconsistency or an equation whose right side has
the wrong strict sign. If all coefficients are weakly of one sign and
the right side vanishes, remove each variable with nonzero coefficient.
Iterate, rechecking rank. These are necessary tests only. Star rows
of the original positive system survive. For ranks eight and nine
the verifier also requires at least three and two zero slots respectively.

| m | Magnitude sets | Signed multisets summing to zero | Rank s−2 kept | Rank s−1 kept | Largest rank-ten magnitude |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 5 | 1 | 3 | 1 |
| 2 | 1 | 41 | 12 | 24 | 2 |
| 3 | 2 | 260 | 64 | 60 | 4 |
| 4 | 7 | 1,605 | 262 | 165 | 8 |
| 5 | 37 | 8,914 | 630 | 338 | 16 |
| 6 | 274 | 39,610 | 1,570 | 570 | 32 |
| 7 | 2,738 | 131,368 | 2,634 | 759 | 24 |
| 8 | 35,355 | 298,457 | 3,158 | 661 | 40 |

With at least three zeros and m ≤ 6 the maximum is 16. With at least
two zeros and m ≤ 7 it is 24. This proves part 1.

## Recovering the rank-ten systems

For any tiling in part 2 the deviations have rational dimension at most
two since S annihilates them. Their sum on P is −1. Dimension one
would force all angles rational in degrees, which the
[rational-angle theorem](rational-equilateral-heptagons.md) excludes.
Hence the two components of the deviations in any rational basis of
V form a basis of K. Choose the first component to be the indicated
projection scaled to primitive integers. When the kernel line kills
a nonzero deviation, all the preceding enumeration applies verbatim.
When the line is specified by a difference and kills no nonzero
deviation, the same method applies with two details. The first
component takes the same value at two distinct deviations. Equating
these coordinates cuts K to a line. Thus the magnitude relations
still have rank m−1, since replacing each signed coordinate by its
magnitude variable also enforces this equality. The at least two
zero slots ensure that the all-zero triple is allowed. The rank
of the collapsed star subsystem is at least s−2 by lifting its
annihilating columns directly into K.

The [lift code](../searches/unit_projection_lift.py) reconstructs the
second rational component y of each deviation. It uses two cases.

* **No split.** Equal signed coordinates give equal original deviations.
  The collapsed true subsystem therefore has rank exactly s−2.
  The deviation on the zero label is nonzero, since the chosen line
  kills some nonzero deviation in this case. Scale y to one on the
  zero label and subtract a multiple of the first component to set y
  to zero on a label of maximal absolute first component. The
  multiplicity row n is in the true span. Starting with n, adjoin
  rows of the surviving triples until there are s−2 independent
  equations on the s−2 free variables. Such a choice exists because
  the two normalizations fix the true kernel coordinates uniquely.
  If the surviving rank is s−2, its entire span is already forced and
  it suffices to take the first available independent rows. Otherwise
  try all independent choices in increasing order.
* **One split.** A single signed label i represents two distinct
  deviations of multiplicities nᵢ−t and t, with 1 ≤ t ≤ nᵢ/2 after
  reordering. On these two deviations normalize the second coordinates
  to yᵢ and yᵢ+1 by scaling. Again subtract a multiple of the first
  coordinate to vanish at the chosen maximal label, using its first
  part if split. Any rational solution of the collapsed true equations
  lifts to K with equal components on the two different values, hence
  is proportional to the first component. Thus the collapsed rank is
  s−1 and only surviving systems of that rank are needed. For each
  collapsed triple try every possible number of occurrences in the
  second part, adding that number to the left side of the equation
  in y. For the multiplicity equation add t. There are s−1 free
  variables. Again adjoin independent rows to the multiplicity equation
  until full rank, since any homogeneous difference vanishes at the
  maximal label. Repeated copies of a collapsed row cannot increase
  rank and need not be selected.

In both cases solve by integer back substitution up to common scaling.
Keep all triples of the retained system, expanded where needed, that
sum to zero on both components. Repeat the balance tests on these
labels. No true system is lost. For identifying rational changes of
basis, use each ordered pair with maximal absolute determinant as a
basis. Coordinates by the adjugate, with sign chosen to make the
common denominator positive, differ from the actual coordinates by
a common positive scale. Divide by the overall gcd and take the
lexicographically least sorted list including multiplicities. This
gives 4,744 systems.

## The one-dimensional shape calculation

For each system the [metric test](../searches/unit_projection_metric.py)
assigns every submultiset of five entries to P. Write its vector sum
as (T,H). Let (X,Y) be the real parameters assigning δ = aX+bY to
a pair (a,b). Require TX+HY = −1, discarding T = H = 0. Solve for
X if T is nonzero and for Y otherwise. The remaining parameter t
gives each deviation as (u+vt)/D, with common positive denominator
D. Intersect the strict intervals −1/2 < δ < 1 over both polygons.
If all P coefficients v vanish then P has rational angles, hence is
regular by the [five-direction argument](rational-equilateral-heptagons.md),
contrary to hypothesis.

The [equilateral pentagon order lemma](obtuse-three-completion.md#ordering-an-equilateral-pentagon)
gives the following constraints in increasing angle order a ≤ b ≤ c
≤ d ≤ e. Nonregular P has three or five distinct labels, each occurring
at most twice. Up to reversal and rotation the order is a,d,c,b,e.
The gaps b−a and d−c vanish together and otherwise d−c > b−a.
Likewise c−b and e−d vanish together and otherwise c−b > e−d.
Cut the interval at all pairwise crossings of P labels, then impose
these gap tests. Crossings of distinct labels have rational parameter
and hence cannot be actual values. We retain 333,604 initial assignments
after the angle and multiplicity checks, with 232,541 and 8,334
ordered subintervals for five and three values respectively.

Take side zero east. Its successors have headings hⱼ obtained by
summing 1−δᵢ from i=1 to j in units of 60°. The sum of the exponentials
exp(iπhⱼ/3), including side zero, must vanish. On an interval of
parameter values approximate each real coordinate of this sum by
linear interpolation of its endpoint values. The absolute error for
that coordinate is bounded by

    (π²/72) Σ (Δhⱼ)² < (1/7) Σ (Δhⱼ)²

when the sum of squares is positive, by the second derivative bound
for linear interpolation. For a constant the interpolation error
is zero. Round the right-hand bound upwards in units of 1/S for
S = 10¹⁴. Halving the interval quarters the bound, again rounded up.
If both endpoint estimates for a coordinate have the same strict
sign with absolute value exceeding the bound plus 1,000/S, reject.
Otherwise bisect through depth 28 on P, retaining every unresolved
interval. For each survivor try every permutation of the seven Q
labels modulo independent cyclic rotation and reversal. Apply the
same endpoint test on Q once on this retained interval.

### Integer error accounting

All computations use integers or rational numbers. The [terminal
verifier](../searches/unit_projection_verify.py) checks by the alternating
Machin bounds of [unit-seven](unit-seven.md#rational-rejection-of-shape-closure)
that 314159265358979 < Sπ < 314159265358980. Each heading in 60° units
is rounded down to a multiple of 1/S. This changes its exponential by
less than 2/S. Subtract the nearest integer multiple of 90° from
the rounded heading, recording the quadrant. The reduced angle has
absolute value at most π/4. Multiplying the reduced 60° measure by
the lower approximation of π/3 changes the result by less than 1/S.
Rounding down in radian units adds less than 1/S. Thus the accumulated
angular error is below 4/S.

For this final argument x, with |x| < 0.8, round x² down in the same
units. The code uses eight term updates in each Taylor series starting
at 1 and x. Compare the recurrence with exact Taylor terms at x.
Each step multiplies by minus the rounded square and divides by
j(j−1) for the corresponding degree j ≥ 2. The preceding error is
multiplied by at most 1/2. Using the rounded square adds at most
1/(2S) since all exact terms have absolute value at most one, and
rounding the new term down adds less than 1/S. By induction the error
of each term is at most 3/S. Through degree 16 for cosine and 17
for sine the Taylor remainders are below 1/S. Quadrant restoration
only changes signs and interchanges coordinates. Even seven headings
therefore contribute less than 1,000/S per coordinate. No floating
estimate determines any branch.

## Terminal cases and scope

The P test leaves 1,084 intervals for five P values and 7,308 for
three. There are 1,894,352 Q tests and 15 retained cases. For each,
the terminal verifier derives all 364 possible star equations from
the affine angle coefficients. Only identically vanishing sums of
deviations are possible since the parameter is irrational. It tests
signed ray support by the [endpoint routine](../searches/unit_star_crosscheck.py).
Each corner independently chooses which of its two neighboring native
indices points along the ray to the next sector. Reversing all sectors
accounts for the other cyclic order. At the opposite endpoint both
indices advance along their selected sides and both steps reverse.
Delete unsupported choices to stability. Every actual star placement
must survive, by induction on the deletion steps.

Seven cases have no supported placements. In the other eight the
turns agree as affine forms with the four examples above, twice each,
up to the dihedral choices on Q. The verifier obtains α or β from
the first P turn. For α the strict turn bounds imply 18.75° < α < 30°.
The P closure therefore forces its stated unique root. For β the
strict turns give 15° < β < 30°. The P closure gives the stated sine
and fixes β uniquely on this interval. No unresolved interval has
been used as a witness. Independent of these reductions the gluing
and metric checks prove actual plane tilings.

## Actual positive inventories

For part 3 the terminal verifier uses the [oriented crown test](unit-planes.md#terminal-verification)
on each of the eight cases left by endpoint pruning. For each oriented
face try all cyclic sequences of oriented side mates. At each corner
the host, the previous mate and the successor of the current mate must
form an allowed star. For a side p with consecutive mates j,k,l the
opposite face must have side k flanked by next(l) and prev(j) with
mate p in between. This follows by crossing the middle side with
reversed boundary traversal and reading the other incident sides of
the flanking tiles. Repeatedly delete unsupported crowns. Every actual
face survives by induction. The ranks of the rows appearing in the
remaining crowns are 10, 8, 9 and 6 for α, β₄, β₆ and β₈ respectively
in both representations. Thus none of the β pairs can have an actual
rank-ten positive inventory.

The α pentagon admits the index reflection i ↦ 3−i modulo five, and
its heptagon admits j ↦ −j modulo seven. Equal sides and the turn
words give these exact symmetries. Take the stars of the displayed
α lattice and allow the three corner labels of each to be mirrored
independently. The resulting 34 rows have rank ten by exact elimination.
For each such row choose a translated occurrence of the original
vertex with its three incident tiles disjoint from all earlier choices
of incident tiles. Arbitrarily distant translates exist. Assign the
required native numberings there, since the incident tiles at a vertex
are distinct in the plane. Repeat the finitely many choices by a
sufficiently large integer multiple of the translation lattice so that
no two requests concern the same tile. Number the remaining copies
periodically. All 34 rows now have positive limiting frequencies, and
the dimension-two bound prevents any larger rank. This argument changes
only the choice of labels used to count stars.

## Reproduction and restart

The [search certificate](../certificates/unit-projection.json) gives
the counts by m, a digest of the ordered lift systems, and the fifteen
terminal records. For each record the fields are the normalized vectors
with multiplicities, the coefficient pairs (u,v), D, the P labels, the
two rational interval endpoints and the surviving Q words. Indices
start at zero. Run with assertions enabled in the locked Linux x86-64
Python and Sage environment. The main script uses three worker
processes. There is no solver cutoff, seed or wall-time limit.
The depth bound on P retains every undecided leaf.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_run.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_verify.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_motif.py --catalog

All three final replays completed. The generation run used `--write` on the producer and motif script. During development a weaker
rank cutoff for lower ranks allowed extra projections. The common
zero-label argument above justifies the final s−2 test. An initial
single-motif terminal check failed on the additional split cases.
The three β motifs supply exact replacements. No development
failure is used as an exclusion. The terminal checks do not
independently enumerate the projection and lift spaces.

To extend the computation, a signed label could split into three
values or two labels could each split into two. After fixing one
nonzero difference to one, an additional rational parameter for the
other difference remains. Multiple copies of a projected triple can
then give independent affine equations. The present argument for
selecting at most one equation per projected triple does not cover
that case. No general exclusion of rank ten, lower ranks or arbitrary
convex pairs follows.
