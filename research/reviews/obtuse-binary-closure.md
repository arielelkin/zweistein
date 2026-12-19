# Hostile review of the two binary-length closures

18 December 2026. **Verdict — valid** for the [two specified metrics](../lemmas/obtuse-binary-closure.md).
Each has a rank-two periodic plane tiling using eight pentagons and eight
heptagons per displayed cell. This defeats aperiodicity of each pair. The
review below treats rigidity and primitive size only for row 45. It leaves open other metrics
on either length word and makes no claim of completeness for the earlier search.

## Independent calculation

The [independent verifier](obtuse_binary_closure.py) uses the [retained
records](../certificates/obtuse-binary-axis.jsonl) directly. Run in the
locked arisearch environment with assertions enabled. Both completed,
without randomness, solver, time limit or interrupted branches.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/obtuse_binary_closure.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/obtuse_binary_closure.py

I tested prefix collisions, swapped hands and off-by-one errors in
reflected corners. There is one record each at 7 and 45, with respective
words 00101/0010111 and 00001/0001011 and exactly one matching quotient
each for LTIpNwc5 and LDM4BkM9. These two witnesses exhaust the verification
domain. An orientation reversal keeping corner zero fixed reverses the word
and replaces corner j by −j modulo the face size. All 96 directed sides
pair without fixed points at equal labels. Walking from a corner through
its predecessor edge to that edge's mate traverses links in the inverse
order to the search script. All 32 links are triples. All 16 faces are
connected through edges.

To attack a possible error in eliminating dependent angles I kept all
twelve excesses and the length share as coordinates. For each quotient,
the polygon sums, 32 link sums and (only on row 45) fixed x₈ have
coefficient and augmented rank nine. The first nine angle columns are
independent. Select nine original equations spanning the augmented rows.
Append the two vector closures. For a side with vector (u,v), its derivative
with respect to each noninitial corner excess up to and including the
departing corner is π(v,−u)/2. Summing suffixes gives these derivatives
without differentiating the reduced expressions.

At the rational centre extended by solving the linear system, the inverse
A of the rational midpoint Jacobian exists. Sage's 160-bit Arb balls give
‖AF(c)‖∞ < 10⁻¹³ and ‖I−ADF‖∞ < 10⁻³ on the full 13-dimensional box of
radius 10⁻⁸, where F here denotes the augmented system. The first bound
is at the centre only. Thus the Newton map with A fixed contracts that
box into the concentric box of radius 10⁻¹³ + 10⁻¹¹. Its unique fixed
point projects inside the claimed radius 10⁻¹⁰. Every solution of the
reduced problem in the claimed box lifts into the full box since the
dependent-coordinate linear map has maximum absolute row sum at most
100. This proves both existence and uniqueness independently. All excesses
lie in (0,1) and the share in (1/2,1) on the full box.

I checked the [original calculation](../searches/obtuse_binary_closure.py)
for floating-point decisions. Rational centres and endpoints enter outward
intervals. The choice of preconditioner can be approximate because the
resulting rational matrix is inverted exactly and the interval Jacobian
product encloses its action. Absolute endpoint maxima converted to exact
rationals bound row sums and displacements. The printed approximations do
not determine success. The lemma's rounded-up bounds hold in both runs.

## Geometry and extension

The angles themselves need no algebraicity claim. The prescribed arcs
for the three free circle variables lie in the first quadrant. For each,
unit norm, nonnegative real part and imaginary part between the sines of
the rational multiples of π at its endpoints specify the arc exactly.
These bounds and the constant rotations are algebraic, including the
large denominator on row 45. Negative Laurent powers become conjugate
powers. Closure and the rational share interval therefore define a
semialgebraic singleton, sufficient defining data for the algebraic
vertices by real closed field elimination.

I checked winding, possible vertex branching, nontranslation holonomy and
overlap of developed lifts. Each polygon's total exterior turn is 2π by
its excess sum. Relative to a directed side the other edges have positive
then negative normal components with at most one intervening zero. The
first and last components are strict, so closure puts all nonincident
vertices strictly on the interior side. Each paired edge has opposite
boundary traversals. Each circular link has total angle 2π. Thus this
finite oriented gluing is a compact smooth flat surface. Its lifted
metric is complete, so development is a covering of the plane by the
complete local isometry theorem and hence an isometry on the universal
cover. Lifted face interiors stay disjoint and cover together with the
lifted seams. The free orientation-preserving deck action has no rotations,
and its discrete cocompact translation subgroup has rank two. This yields
an admissible unrestricted witness even if other tilings have partial
contacts or omit one shape.

Tree development selects one lift of each face. Any mate of a selected
lift differs from the selected lift of the neighboring face by a deck
translation. This justifies using seam offsets even across cycles. The
oriented sum of face areas equals the quotient covolume, so the positive
determinant ratio isolated in (1/2,3/2) is the integer one. I reproduced
the [drawing data](../certificates/obtuse-binary-closure-drawings.json).
Their decimal coordinates are illustrative. No defect required repair.

## Separate verdict on the row 45 rigidity addition

**Valid.** I tried to produce alternative tilings by partial contacts,
opposite hands and different neighboring crowns. Local finiteness follows
by positive minimum area and bounded diameter. At any tile corner one
straight sector would leave π to fill, impossible with strictly obtuse
corners. Thus contacts at sides cannot terminate in their interiors,
and exactly three corners fill each vertex. This includes tilings in
which a species is absent.

The independent checker enumerates both hands explicitly, traversing each
boundary counterclockwise. For each of four signed species and every side
it allows all matching directed sides among the 24 possibilities. At
corner j, the neighbors across j−1 and j use respectively the start and
end corners of their facing sides. The remaining lengths must agree.
The interval sum of the three excesses must contain one. False positives
here are harmless. I then required a crown for the neighbor across j
agreeing on its facing side and both adjacent sides. Its preceding side
must meet the successor side of the neighbor across j+1, and its following
side must meet the predecessor side of the neighbor across j−1. This
explains the index shifts even under reflection. Repeated deletion of
unsupported crowns preserves every actual tiling by induction.

Eight signed crowns survive. Each side fixes one reciprocal crown. Each
signed crown occurs twice among the sixteen quotient faces, so aligning
any actual tile with its matching witness forces placement and crown
successively across every edge. Adjacency is connected by paths avoiding
vertices. Distinct native angles within each species preclude changing
the hand or native frame under translation. The original rational
heading calculation compares rotations relative to signed raw polygons,
with reflection and reversal changing an edge angle θ to π−θ. Reduction
of the constant term modulo four quarter turns preserves orientation.
The computed half-turn differences also pass an independent weaker test.
The checker develops the directions of signed side zero directly from
the full angle balls along a tree and obtains strictly negative cosine
of the difference for each matching pair. Thus no translation interchanges
them. A period must take a face to a lift of that same quotient face,
and the corresponding deck translation agrees on that bounded tile,
so is the period itself. The sixteen-face cell is primitive. No defect
or repair remains for this addition.
