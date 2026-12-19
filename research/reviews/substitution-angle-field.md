# Independent audit of the substitution field restrictions

18 December 2026. **Verdict valid** for both
[the area claim](../lemmas/substitution-angle-field.md) and
[the linear claim](../lemmas/substitution-linear-angle-field.md).
No defects requiring repair. This is a proof audit with elementary counts.

For two genuine convex polygons and finite dissections of both enlarged
parents with a common factor λ > 1 and primitive row count matrix C, I
checked μ = λ² in the field K of within-shape determinant ratios, and λ
in K if any shape is not a parallelogram. For more species I checked only
the latter implication conditional on μ in K.

## Challenges to the area proof

* Relative rotations could introduce coefficients outside K. They never
  enter the closure system. In the native basis of the first two consecutive
  directions each direction has coordinates det(u_i,u_2)/det(u_1,u_2)
  and det(u_1,u_i)/det(u_1,u_2). The denominator is nonzero for genuine
  corners. After closure one applies each actual orthogonal transformation
  unchanged. Neither it nor the coefficients of the shoelace polynomial
  need to be fixed by the embedding. The embedding preserves lengths as
  formal field elements, without a positivity requirement.
* A T junction could destroy cancellation if side subdivisions were
  transformed independently. Embedding the common finite set of elementary
  lengths simultaneously preserves every additive subdivision identity.
  Even a shared point contact causes no extra cycle obstruction. The
  subdivided disk has each bounded face a child interior and the facial
  cycles generate all edge cycles. For a linear combination of assignments
  the increments on each straight chain remain scalar multiples of one
  real vector. Intermediate shoelace terms telescope. Reflection negates
  determinants and also reverses boundary orientation. A one-child disk
  obeys the same argument. This verifies both mixed identities without
  assuming a geometric realization after embedding.
* If μ is irrational outside K, the rational quadratic cannot acquire a
  root in K because the two roots add to the trace. Extension through a
  transcendence basis and into the algebraically closed complex numbers
  permits nonreal images. The conjugate ν is nonzero. Even for negative ν,
  the modulus of λs lies strictly between |ν| and μ. No eigenvalue is
  available for the mixed vector. In the cited signature proof the kernel
  of the support-to-length map is precisely translations since all
  consecutive intersections coincide for zero lengths. Constant nullity
  along the deformation to equal turns justifies the index count even
  with parallel nonconsecutive edges. Thus orthogonality to each positive
  area list forces strict negativity on each nonzero real or imaginary
  part. In dimension one (a triangle) orthogonality already forces zero,
  contradicting injectivity of the embedding. Otherwise the negative
  vector gives a positive eigenvector after negation, impossible at |ν|.

## Challenges to the linear proof

If λ² is in K but λ is outside, the other root is −λ. Normalize the
original metric first to include a unit length. Taking real parts then
retains a nonzero entry and commutes with the parent multiplier −λ.
For the quadratic identity one applies shoelace anew to the real-part
increments. Taking real parts of an already squared assignment would
not suffice. Primitivity removes −μ and makes the μ eigenspace simple,
so the common normalized area of both sign choices is justified.

The vanishing-area case could permit saturated sides with small endpoint
angles. Each nonnegative closed list then uses at most one antipodal
pair by the cyclic order and supporting-line argument. Their union has
at most four directions, and a positive original polygon must use both
pairs in full, forcing a parallelogram. The exception is essential even
for a single species. A rectangle of dimensions 1 by √2 inflated by √2
splits into two rotated copies and has rational K.

For positive normalized area the deleted slot lies strictly inside a gap
between surviving directions of width less than π. This works even if
neighboring slots vanish too. Boundary contacts cannot truncate a child
side because the supporting line of the convex parent meets it precisely
in the parent side. Two children cannot overlap in positive boundary
length along that line by interior disjointness. The subdivision is thus
a chain of whole sides, each from a distinct child. Equality in the
absolute-value estimate propagates saturation through every iteration,
independent of hand and of the choice of indexing of a symmetric copy.
At each junction the two child sectors occupy disjoint parts of the
inward half-plane, even with extra contacts. Hence mε < π, contradicting
m ≥ λ^k L_i / max L. This argument uses no internal edge matching rule.

## Arithmetic and limits

For rows (0,1),(b,d), positive b,d make the square strictly positive.
For irrational μ the conjugate is negative, so extending that embedding
produces a nonreal image of λ. Rational angle differences give determinant
ratios of differences of roots of unity divided by other such differences
(the factors 2i cancel). They are real, and the cyclotomic automorphisms
commute with conjugation. This proves the totally real obstruction. The
same sign argument works when the two-species determinant is negative
and μ irrational. It does not apply just from determinant sign for
integral μ. When d = 0 the matrix is imprimitive.

I reconstructed the small count by writing a square discriminant as
(d+2k)², hence b = k(k+d), k a positive integer. The inclusive b ranges
for d from 1 through 5 are 5–29, 4–23, 3–17, 2–11, 1–5. The excluded
values respectively are (6,12,20), (8,15), (4,10), (5), and none.
The remaining counts 22+18+13+9+5 give 67.

No uncertainty remains about the implications under the stated hypotheses.
They leave general plane tilings and substitutions outside these hypotheses
open, and do not establish sufficiency or recognizability.
