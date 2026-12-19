# The linear factor also lies in the angle field

18 December 2026. Draft awaiting independent hostile review.
This concerns construction by exact substitution only.

## Statement

Under the hypotheses and notation of the
[area multiplier lemma](substitution-angle-field.md), if at least
one polygon is not a parallelogram, the linear inflation λ belongs
to the joint field K of within-species determinant ratios.

In fact the step from μ = λ² in K to λ in K works for any finite
number of species with primitive count matrix and at least one
non-parallelogram. For this extension assume μ in K explicitly.

## Proof

Use the area multiplier lemma for two species. Suppose λ lies outside
K while λ² is in K. Choose an embedding σ as there, fixing K and
sending λ to −λ. It may send other data to nonreal numbers. Take X
to be the **real part** of the embedded lengths, simultaneously on
all species. Rescale lengths globally *before* applying σ so that one
native side has length 1, guaranteeing X is nonzero. Rescale X alone
afterwards by a positive constant so that

    max over all native slots i of |X_i| / L_i = 1.

Each X list closes in its native directions. For any subdivision
of a parent side i into whole child sides j, we have

    λ L_i = ∑ L_j,        −λ X_i = ∑ X_j.

Indeed a convex child touching a parent side in a nontrivial interval
has its entire corresponding native side on that interval. Both
equalities follow from length addition, including the negative sign
under σ. The same assignments on elementary segments as in the area
multiplier lemma, taking real parts and the same normalization on
embedded lengths, give by shoelace and polarization

    C B(L,X) = −μ B(L,X),       C Q(X) = μ Q(X).

The first vector B(L,X) vanishes by primitivity. The second Q(X)
is a real scalar multiple of the positive area vector Q(L), since μ
is the simple Perron eigenvalue. Consequently

    Q(L+X) = Q(L−X) = c Q(L)

for a common real constant c.

A closed cyclic list with nonnegative lengths in the original strictly
turning directions either has positive signed area or traces a segment
or point. Indeed if the positive directions span the plane then closure
puts them in no closed semicircle. The consecutive gaps are less than π,
and for each oriented side the signed heights of successive vertices
above its line first increase and then decrease to zero by the cyclic
ordering of directions. This gives a convex polygon with positive area.
In the remaining case only two opposite directions or none are used.
Hence c is nonnegative. If c = 0 each original polygon is supported
on at most two pairs of opposite directions, by adding its two lists.
The nonempty interior forces a parallelogram in every species, contrary
to hypothesis. Thus c > 0.

Call a side saturated when |X_i| = L_i. Each saturated side is
absent from one of the positive-area lists L±X. Its two neighboring
exterior turns in the original polygon must therefore sum to less
than π, since after deleting that side even the enlarged direction gap
is strictly less than π. Equivalently, the **sum of its two native
interior endpoint angles is strictly greater than π**.

At least one saturated side exists by normalization. Every child side
subdividing such a parent side is saturated by equality in

    λ |X_i| = |∑ X_j| ≤ ∑ |X_j| ≤ ∑ L_j = λ L_i.

Iterate the given substitutions, transforming the dissection with
each occurrence, including reflected ones. Along the resulting parent
side of length λ^k L_i every exposed side is saturated. Their number m
grows without bound as k grows because native lengths are bounded.
At each of the m−1 junctions, the two consecutive endpoint angles
sum to at most π by disjoint interiors, allowing other incident tiles.
The two outer endpoint angles together contribute less than 2π.
Thus all endpoint angles sum to less than (m+1)π. But each of m
saturated sides contributes at least π+ε for a fixed ε > 0 by
finiteness. This is impossible for large m.

## Consequences for two sizes

Take a convex polygon P other than a parallelogram, and seek a
dissection of μ P into b copies of P and d copies of λ P where
b,d are positive integers, λ > 1 and λ² = μ. Together with the
one-child image λ P of P this is primitive, so λ lies in K for P.
If μ is irrational, μ² = b+dμ gives a negative conjugate of μ.
Accordingly λ has a nonreal conjugate, obtained by extending that
embedding through λ² = μ. This is impossible if K is contained in
a totally real number field. In particular it is impossible if all
native angles are rational multiples of π. In that case directions
relative to the first are roots of unity, and their determinant
ratios belong to a real cyclotomic subfield, totally real since each
embedding acts by raising roots of unity to a common coprime power
and commutes with complex conjugation.

This excludes all 67 positive-d irrational cases of the
[small-inflation two-size pentagon census](two-size-pentagon-small-inflation-and-boundary-module.md)
under the rational-angle hypothesis. The census uses 1 ≤ d ≤ 5,
max(1,6−d) ≤ b ≤ 35−6d, d²+4b nonsquare, with no side-length
restriction. The proof itself has no upper bound on the multiplier.
Likewise an arbitrary primitive two-polygon substitution of rational
angles and irrational area multiplier cannot have negative determinant
of the count matrix unless both shapes are parallelograms.

The proof leaves other constructions, including rational-angle pairs
with integral area multiplier, subject only to the stated field test.
It does not force any substitution rule in an unrestricted tiling.
