# Eight is an upper bound on the joint length rank of a necessary pair

18 December 2026. **[Reviewed by an independent project agent](../reviews/block-sign-and-eight-independent.md).**

## Theorem

Let A,B be two convex polygons, neither of which admits a plane tiling
alone. If together they tile the plane, the dimension over the rationals
of the span V of all their native lengths satisfies

    q = dim_Q V ≤ 8.

Sides are genuine, all isometries of both hands are allowed and contacts
are arbitrary. There is no bound on side counts or vertex degrees in the
hypotheses. The statement concerns rational rank, so nine distinct lengths
with dependencies need not violate it.

## Proof and dependencies

Suppose such a tiling exists with q ≥ 9. Both types have positive lower
quadratic count in squares, uniformly in the square, by [compactness and
the disk count](block-sign-variation.md#removing-the-length-span-of-one-species).
Neither type can disappear in a limit tiling. Triangles and quadrilaterals
tile alone by the [elementary half-turn constructions](side-count-and-monohedral-obstructions.md).

If both shapes have at least six sides, the [global side count](side-count-and-monohedral-obstructions.md)
with the positive lower counts forces both to have six. Indeed the sum
of (side count minus six) over tiles of a square is at most O(R) for side
length R. By the [defect-free hexagon limit](hexagon-limit-and-periodicity.md#defect-free-limit-for-two-hexagons)
there is then an edge-to-edge tiling by the shapes. In this limit the
[area obstruction](area-signature-obstruction.md) applies with freely
assigned values on each distinct numerical length. It gives at most
eight such lengths, hence q ≤ 8, a contradiction. This step uses no
monohedral hexagon classification.

The other possibility has a pentagon A and a partner B of n ≥ 5 sides.
Write U for the rational span of A lengths and a for its dimension.

* If a ≤ 3, then dim_Q(V/U) = q−a ≥ 6, contrary to the new
  [sign variation bound](block-sign-variation.md#removing-the-length-span-of-one-species).
  This is the case that previously lacked a uniform exclusion.
* If a = 4, the same bound gives q = 9 and dim_Q(V/U) = 5.
  The [joint sign restriction](block-sign-variation.md#an-additional-joint-restriction)
  gives B rank exactly five. Consequently the two spans have zero
  intersection, contradicting the [shared-span corollary](bank-length-deformation.md#a-necessary-shared-length-relation).
  This argument does not require the separate rank-four or Cairo
  endpoint case analyses.
* If a = 5 and n ≥ 6, apply the [basis endpoint theorem](bank-basis-endpoints.md).
  Its first alternative assumes precisely five independent A lengths,
  q ≥ 9 and no singleton tiling, and excludes this case. It uses
  the shared-span corollary, a local count of mismatched rays and block
  endpoints, then the bounded-block compactness argument and the area
  obstruction.
* If a = 5 and n = 5, use the [two-pentagon budget](pentagon-fault-budget.md).
  Only its case without an internal repeat is needed. Indeed the other
  pentagon has rank at most five, and the shared-span corollary forces
  9 ≤ q ≤ 5 + rank(B) − 1. Thus rank(B) = 5 as well. Neither pentagon
  has a repeated side, so the adjacent-repeat computation of that
  theorem is unnecessary here.

This exhausts the side counts and ranks and proves the assertion. An
alternative for a = 4 is to use the previous
[rank-four](bank-basis-rank-four.md) and [exceptional Cairo](bank-basis-cairo.md)
theorems for n ≥ 6 and the two-pentagon budget for n = 5.

## Implications and open cases

The [periodic determinant test](periodic-area-pencil.md) ruled out a
translational period at q ≥ 9 when neither member tiles alone. The result
here rules out existence itself in that domain. No hypothesis that nine
independent lengths occur in a fixed contact palette is needed.

This does not treat the singleton question for general pentagons. If a
shape can tile alone, its unused partner can have arbitrarily large length
rank. Nor does the theorem settle any universal periodicity implication at
q ≤ 8. In particular it leaves the dimension test d ≥ 5 from the periodic
determinant argument open when fewer than four scalar closure equations
are independent. It gives no upper bound on the number of polygon sides
for the remaining cases. No new plane example, computation or priority
claim is made.
