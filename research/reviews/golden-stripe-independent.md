# Independent audit of the golden stripe construction

**18 December 2026. Verdict valid under the stated assumptions.**
I reviewed the analytic claims in
[Two crossing golden stripes on a grid of convex hexagons](../searches/golden-stripe-hexagons.md).
The specified integral flows exist, their hexagons tile the plane without
translation symmetry in the constructed arrangement, and the whole class
of permitted flows and dimensions requires at least three hexagon shapes.
No claim of aperiodicity of the resulting protoset is established.

## Arithmetic and periods

I checked the telescoping arguments on squares based at arbitrary indices,
including negative ones. The diagonal endpoints differ in carry by at most
one. The difference of flux sums on opposite vertical sides is at most 2n,
and the corresponding horizontal bound is n. The irrational limit is uniform
because the nonnegative root is isolated on [0,1] and the error bound does
not depend on the square origin. For the proposed exact solution,
−α i y_j differs from α i (j+p_j) by the integer −ij. Taking forward
differences of the fractional part gives exactly the alternative floor
formulas, even on an index where it vanishes. The strict bounds on the
fractional parts put the integer F strictly between −1 and 3 and G strictly
between −1 and 2. The mixed differences cancel in the displayed order.

I tested whether a skew translation could avoid the binary signals. A
translation maps bottom sides to bottom sides and left sides to left
sides, since all other sides are slanted or have the opposite outward
normal. Whole-edge contact across each such side propagates one constant
index shift throughout the connected grid. The product a_i b_j can be
read from the total span. Since both mark sequences attain one, its
projections recover their supports. Periodicity of either sequence would
force rational density. A translation inducing zero index shift would
fix a bounded face and must be zero.

## Geometry

The four leg bounds are strict against the corresponding box widths and
heights. In normalized box coordinates the southwest cutting triangle
lies below x+y=1 and the northeast one above it, including their outer
vertices. I traced the endpoints of both cuts through the stated adjacent
indices. On the southwest cut, for instance, the endpoints are
(X(i,j−1),Y(i,j)) and (X(i,j),Y(i−1,j)), the northwest and southeast
uncut corners of the two respective side neighbors. The diagonal neighbor
uses the same endpoints as its northeast cut. At each endpoint the two
cut faces occupy opposite sides of this segment, leaving exactly one
right sector for the third face. This rules out local folding of the
abstract honeycomb. The matrix controlling displacement has determinant
(A−α)B−CD>0 for all the allowed parameters. Uniform bounded shape size
and the sublinear error in P_i give properness, ruling out hidden sheets
in the plane development. For fixed dimensions, the bounded integral
data also give finitely many distinct local vertex lists up to translation.

## Attempted two-class exceptions

The two right angles identify the box axes intrinsically, up to swapping
and signs. This still holds for a square box. Both possible total spans
occur, so two congruence classes would leave one shape for each product.
Different z values within one class would have to swap the spans.
A row with b=0 has mean z approaching α−1. A column with a=0 has
mean z approaching zero. This excludes a singleton set of z values and
forces product zero to contain −1.

For the other value zero, the product-zero column with a_i=0, a_(i+1)=1
has a tail with constant G. The opposite cut legs in the vertical
direction are then on fixed sides of D. Congruence fixes their unordered
pair because the spans are unequal on this tail. This forces the
neighboring G tail constant too. Product one then attains z=0 with equal
spans, incompatible with the strictly positive limiting row average
when b=1.

For the other value one, G alternates and each rise has horizontal flow
values 2 and 0 in adjacent columns. On a falling step their common value
is d_j. I obtain the same two horizontal leg sums, 2C+2 at falls and
2C−2+d_(j−1)−d_(j+1) at rises. Differences of consecutive d values
in this parity class are constant and therefore zero by boundedness.
The interchange of the two unequal spans then forces the corresponding
vertical leg sums to be 2C+2 at rises and 2C−2 at falls. They lie in
[2D−2,2D+2], forcing C=D and saturation at both endpoints. In particular
the next G column alternates. The strict density above one-half puts
b=1 on both parities, forcing both extreme z values in product one,
where their sum would instead have to be one. No step requires the
unrestricted placement of arbitrary other copies to preserve the flows.

I found no mathematical defect requiring repair. This review concerns
the analytic argument only. A drawing or its generator is unnecessary
for that argument and has not been used as evidence.
