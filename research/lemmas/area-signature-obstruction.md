# An area obstruction from bounded changes of side lengths

18 December 2026. **[Independently reviewed](../reviews/area-signature-independent.md).** This is a necessary
condition for tiling the plane with unrestricted contacts, including
reflections. It does not decide the general convex-pair problem.

## The test

Let F consist of two convex polygons with positive area and genuine sides.
Suppose neither can tile alone. Let q be the dimension over the rationals
of the span V of their native side lengths. Make a finite directed graph.

* A vertex is an indexed native side with a chosen direction of traversal.
  Include both directions for every side. Its weight is its length.
* Put an arc from e to f when the final corner angle of e and the initial
  corner angle of f, together with any number of additional native angles
  with repetitions allowed, sum to π. Count the two indicated angles
  with multiplicity. There are finitely many possibilities since all
  angles are positive.

Let a be the rational rank of sums of weights around directed cycles.
Simple cycles including loops suffice. Take all rational-linear maps
λ from V to the reals for which some real number k satisfies

    λ(c) = k c   for every cycle weight c.

These form a **real** vector space of dimension q if a=0, and q−a+1
otherwise. One can choose values freely on a rational basis of the cycle
span extended to a basis of V, subject to the proportionality condition
on the cycle span. Impose two more real scalar equations per shape,
using its unit direction vectors in counterclockwise order.

    Σ_i λ(length_i) direction_i = 0.

Write W for the resulting vector space, d for its dimension.

**Theorem.** If the two shapes tile the plane, d ≤ 4. In particular
q ≤ 8 when there is no cycle, and q−a ≤ 7 otherwise.
If no sum of native angles equals π, use freely assigned real values
on distinct numerical lengths instead of rational-linear λ. In that case
there are at most eight distinct numerical side lengths in a tileable
pair with neither shape tileable alone.

The last version also applies whenever an edge-to-edge tiling using both
types with each species meeting every disk of some fixed radius is known. In an edge-to-edge
tiling one may even assign equal values only to slots actually paired,
if native isometries have been fixed per occurrence. Each shape then
still has the same indexed list of assigned values everywhere.
This version bounds the number of equivalence classes of actual side
pairings by eight, regardless of accidental numerical length equalities.

The full argument bounds the negative index of a quadratic form
by two. A sharper test can use that index directly.

## 1. Uniform control of increments across partial sides

Assume a plane tiling exists. Use maximal straight runs of the union of
tile boundaries as defined in the [strip lemma](unrestricted-one-to-two-periods.md).
Each run is partitioned on either side by whole native sides.
On unbounded runs this follows on compact subintervals by local
finiteness, with the extremal native sides continuing as far as needed.
At an internal breakpoint of one bank, the two incident native side
angles plus any intervening corners on that bank sum to π.
Thus walking a bank in a fixed direction gives a directed path in
the graph. This holds even at simultaneous breakpoints of both banks.

Fix a deformation λ in W. Choose k as above, or zero when there
are no cycles. Subtract k times the original lengths from the new
weights. The residual sum on any finite bank interval composed of
whole sides is bounded by a constant C independent of the run and
interval. Delete cycles between repeated vertices of the finite walk.
Their residual sums vanish, leaving at most as many terms as vertices.

On each run choose an increasing physical coordinate t. On each bank
assign new scalar coordinates to the native endpoints with increments
λ(length) on successive sides. If the two banks have any common endpoint,
anchor both coordinates there at kt. At any other common endpoint the
two values agree, since their length sums agree and λ is additive.
If there is no common endpoint, freely anchor one endpoint of each bank
at its own kt. In every case the difference from kt at every assigned
point is bounded by C. Every native vertex on the run is an endpoint
on at least one bank, since a point internal to a side on each bank
has no remaining angular space.

Planarize the tiling by subdividing sides at all native vertices on them.
On each directed subsegment assign the coordinate difference times
the positive unit vector along the run, negating on reversal.
This is a well-defined vector increment. A subsegment of physical
length at most the maximum diameter D has increment norm at most
|k|D+2C. Arbitrarily small intervals cause no difficulty. New increments
need not preserve order or be nonzero. On each entire side they sum
to its assigned scalar length times its directed unit vector.

If no half-turn sum exists, a corner cannot be interior to another
side, so every side contact is whole. For this case assign each side
its vector increment directly with the specified equality constraints
and skip all bank and cycle conditions.

## 2. Integrating the increments

The vector sum around each tile is zero by closure, including on
reflected copies. Every finite closed edge walk has zero sum. In fact
one can split it into simple circuits and cancel interior sides of the
finitely many tiles enclosed by each. The edge graph is connected by
local finiteness and whole-plane coverage. Hence the increments give
a potential on vertices, unique up to translation.

Extend this potential to a continuous map f of the plane to the plane.
At each tile centroid assign the average of its native vertex values,
and interpolate affinely on the triangles joining the centroid to
the successive subdivided boundary edges. For a basis of W make the
choices once, then extend by linearity in the parameter λ. Subtract
the value at the origin. This construction is purely for integrating
a vector field. It makes no claim that the new polygons tile.

There are uniform bounds, depending on the deformation, on the oscillation
of f in any one tile and the integral over it of the absolute gradient
norm. Indeed the number of vertices on the tile is bounded by packing,
as a ball of radius 2D meets only boundedly many tiles. All assigned
edge increments are bounded. For an affine function on a triangle,
the area times its gradient norm is bounded by a constant times the
diameter times its oscillation. This follows by the formula for
barycentric gradients, whose norms are inverse altitudes. The estimate
does not divide by a minimum contact length. Likewise the integral
of the absolute Jacobian determinant is bounded by the sum of the
areas of the image triangles, hence uniformly bounded on a tile.

Let Q_P be the signed area of the closed edge list
λ(length_i) direction_i for shape P, with the reference edges taken
counterclockwise. This is a homogeneous quadratic form by the
shoelace formula. Summing signed image triangle areas shows exactly

    ∫_tile det Df = Q_P(λ).

Intermediate vertices merely subdivide a line, possibly with retracing.
A reflected tile reverses the order of its reference vertices when
traversed counterclockwise, and reflection also reverses the image
area. The signs cancel.

## 3. Large-scale area as a two-by-two determinant

Let positive integers R tend to infinity and set f_R(x)=f(Rx)/R.
There is a constant K such that on the whole plane

    |f_R(x)−f_R(y)| ≤ K (|x−y| + 1/R).

Indeed the tiles meeting the unscaled segment can be counted by
packing in its D-neighborhood, with a bound linear in its length
plus a constant. Sum the oscillation bound along the segment.
After subsequence extraction the maps converge locally uniformly to
a Lipschitz map g. One can extract first on a countable dense set
and then use the displayed inequality. Use the same subsequence
for a basis of W. Write g_λ for the linear combination of these limits.

For each shape P take the indicator of its tile interiors at Rx
divided by the original area of P. On bounded regions these uniformly
bounded functions have, after a further common subsequence, weak-star
limits ρ_P in L-infinity. Equivalently one can extract on a countable
dense family of L¹ test functions and use duality. Both limits are
strictly positive almost everywhere. To see the required uniform lower
bound, if arbitrarily large disks missed P tiles, compactness of
translated tilings would give a plane tiling by the other shape alone.
Thus every disk of some radius meets P, and a disk enlarged by D
contains such a tile. Pack disjoint copies of these enlarged disks in
any large square. This gives a common positive lower bound on limiting
averages in every fixed square after scaling, and therefore on ρ_P almost
everywhere by differentiation of integrals.

For each λ the Jacobian determinants of f_R converge as distributions
to both sides of

    det Dg_λ(x) = Σ_P ρ_P(x) Q_P(λ).                  (1)

Here are details of the two limits.

* For a smooth compactly supported test function, replace its value
  on each scaled tile by its value at one point of that tile.
  The error is O(1/R) by the uniform absolute Jacobian integral
  bound on each unscaled tile, the factor R^−2 for rescaled area,
  and O(R²) tiles near the support. The exact tile integral in §2
  and the same replacement for the indicators give the right side.
* Write f_R=(u_R,v_R). On compact sets the scaled first derivatives
  have uniformly bounded L¹ norms by the gradient estimate in §2.
  They converge distributionally to the derivatives of the limit,
  hence also against continuous compactly supported tests by uniform
  approximation. Use the distributional identity

      det Df_R = ∂₁(u_R ∂₂v_R) − ∂₂(u_R ∂₁v_R).

  Each map is locally Lipschitz for fixed R by local finiteness, and
  the limit is Lipschitz. The identity follows by smoothing locally,
  with convergence of first derivatives in local L². Local uniform
  convergence of u_R and the L¹ bound allow passage to the limit in
  the products against derivatives of the test function. This gives
  the left side.

It suffices to do this for a basis and each sum of two different basis
vectors. Choose a point where both densities are positive and these
finitely many identities hold for the weak gradients. Polarization gives
(1) for every λ at that point. The left side is a pullback of the
determinant on real two-by-two matrices by a linear map. It has at
most two negative directions since the determinant is a sum of two
products of independent coordinates, with signature (2,2).

## 4. Negative directions from the polygons

On the entire real space of side values satisfying closure for one
convex n-gon in fixed directions, signed area has signature (1,n−3).
For completeness, write the successive outward unit normals as N_i
and successive turns as δ_i in (0,π), with sum 2π. In support
coordinates h, the signed length of side i in the formal polygon
cut out by the consecutive lines N_i·x=h_i is

    l_i = (h_(i−1)−h_i cos δ_(i−1))/sin δ_(i−1)
        + (h_(i+1)−h_i cos δ_i)/sin δ_i .

This follows by intersecting the two neighboring lines with line i.
The map l=Hh is symmetric, and the area is h·Hh/2 by summing
signed areas with apex at the origin. The kernel consists exactly
of the two translation directions. If every signed length vanishes,
all successive intersections coincide. Thus the image has dimension
n−2 and is all the space of closed signed length lists. Vary the turns
continuously to equal turns within the indicated open intervals at
fixed sum. The nullity stays two. At equal turn δ=2π/n the cyclic
matrix has eigenvalues 2(cos(2πj/n)−cos δ)/sin δ, one positive,
two zero and n−3 negative. This proves the signature after passing
to length lists.

The two positive weighted area forms on the right of (1) therefore
have a direct sum with a negative-definite subspace of codimension
two. The map from W to the two length lists is injective since the
native lengths span V. The same holds for free assigned length classes.
Its image intersects that negative subspace in dimension at least
d−2. Equation (1) forces d−2 ≤ 2. Removing the at most four scalar
closure equations gives the claimed bounds.

## Limits and literature

The assumption excluding singleton plane tilings ensures both densities
stay positive. It can be replaced by the existence of a tiling with
each species meeting every disk of a fixed radius. A rational basis for
the native lengths and all cycle weight relations suffices for exact
screening when the lengths are algebraic. Passing the test supplies
neither existence nor a periodic alternative.

On 18 December 2026 web and arXiv queries included “polygon tilings area
deformation signature Minkowski mixed area tilings ergodic cohomology”,
“tiling convex polygons metric deformation fixed angles tiling plane
mixed area positive negative index area signature” and “plane tilings
polygonal tiles Dehn invariant Jessen torus area tensor shape period”.
Kenyon, [Families of convex tilings](https://arxiv.org/pdf/2106.03655),
§4.1, gives the fixed-direction area signature, attributed to Thurston,
and treats deformation of finite tilings of convex regions. The proof
above includes the signature argument and uses the determinant
identity on blow-downs of arbitrary plane tilings. No claim of priority
is made.

## Exact example and implementation

A small [worked example](../searches/area_signature_example.py) shows
what the bound adds to corner counts and cyclic endpoint compatibility.
Take two angle words in degrees

    P = (105,105,105,105,120),       slots (0,1,2,3,4)
    Q = (150,150,120,120,120,120,120), slots (1,3,5,6,7,8,4).

Side i joins corners i and i+1, numbered from zero. Give the first
side direction (1,0) in each case and turn counterclockwise by the
supplement of the next angle. Assign lengths 1, 11/10, 12/10, 13/10,
14/10 to slots 2,4,5,7,8 respectively. Solve the four closure equations
for slots 0,1,3,6. The script works in the standard embedding of
the 24th cyclotomic field, checks nonsingularity, distinct positive
lengths, strict convexity and exact closure.

No half-turn sum exists. The only possible stars are (105,105,150)
and (120,120,120), so each species requires the other. The corner
counts balance on one P and one Q with two of each star. The earlier
[cyclic side test](../searches/cyclic-side-cover-2026-12-01.py)
returns one closing endpoint pair on each shape. Nevertheless d=9−4=5
in the whole-side version, so this pair cannot tile. This comparison
covers those two tests only. More detailed local checks could also fail.

The [integer-coordinate implementation](../discovery/area_signature.py)
uses variables multiplying the actual side lengths. Without a half-turn
it groups equal lengths. Otherwise it groups lengths by squarefree
radical, tying all groups on any directed cycle to a common multiplier.
Different squarefree radicals are rationally independent, so this is
a subspace of the admitted additive maps. Multiplying the *original
edge vectors* by the unknowns gives rational closure equations. Counting
dimension this way can miss obstructions, and a rejection requires prior
exclusion of both singleton tilings.

Replay these checks from the repository root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/area_signature_example.py
    mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery/test_area_signature.py
