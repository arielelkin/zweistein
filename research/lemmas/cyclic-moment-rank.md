# A cyclic rank test for arbitrary length relations and varying supports

18 December 2026. **Draft for independent hostile review.** Analytic.
Use genuine convex polygons A,B tiling together, neither alone, with
reflections and arbitrary contacts. Let V be the joint rational span
of native lengths and X the real space of rational-linear assignments
on V. Its dimension q is the joint rational length rank. Use cyclic
prototype slot order. All vector spaces below except V are real.

## Codimension test

If S ⊆ X is a linear subspace on which every nonzero restriction to
either species has at least four cyclic changes after deleting zeros,
then dim S ≤ 2. In particular any family of linear constraints
producing this property on X must have rank at least q−2.

Indeed, [block sign variation](block-sign-variation.md) gives exactly
four changes on each nonzero restriction. The inequality applies to
each assignment separately and all active species have uniform positive
lower quadratic counts by singleton exclusion. On either species delete
the identically zero evaluations. If its restriction rank is at least
three, two consecutive remaining evaluations must be independent,
since otherwise all are on one line. Kill both by an assignment still
nonzero on this species, possible by the rank. The surviving sign list
has four changes. In the gap containing the pair, if endpoints agree
reinsert both with opposite sign to the endpoints. If endpoints differ
reinsert the pair with endpoint signs in reverse order. Both choices
are possible by independence and sufficiently small perturbation within
S, retaining all survivor signs. Other reinserted entries cannot reduce
the number of changes on any old gap below its endpoint difference.
The indicated gap gains at least two, impossible. This proves rank at
most two on each restriction without using closure or any moments.
If both restrictions are nonzero use the [revised sign lemma](zero-perimeter-perturbation.md).
Otherwise use joint injectivity of the restrictions.

## The q = 8 test

On each species choose arbitrary distinct angles t_i in cyclic order
around the circle and arbitrary weights a_i > 0. Take the three linear
constraints on x ∈ X given by

    Σ_i x(length_i) a_i (1, cos t_i, sin t_i) = 0.

The joint rank of the two systems is at least q−2 for **every** such
choice. Indeed a nonzero restriction with no changes contradicts the
first component. With two changes, a chord through the open transition
arcs separates the two signs strictly on nonzero slots. Its affine
equation, oriented to match the signs and multiplied slotwise by the
weights, contradicts the three constraints. Apply the codimension test.

Consequently at q = 8 no nontrivial relation

    Σ_i c_i A_i + Σ_j e_j B_j = 0

among the native lengths can have the following property on both
coefficient lists. Here coefficients may be rational, or real if the
equality holds formally in V tensored over the rationals with the reals
(equivalently tested against every member of X).

* The list is identically zero, or after **every** replacement of zero
  entries by signs the cyclic list has at most two changes.

In fact every such nonzero list is a linear combination of the three
moment rows for some choice. With no zeros take a constant sign or use
a chord as above and rescale each slot by a positive weight to give the
desired magnitude. With one zero and both signs present, the zero must
be at one of the two transitions, so put a chord endpoint there and the
other in the other transition arc. With one zero and a single nonzero
sign use a tangent at the zero. With two zeros the two complementary
open arcs must each have constant sign when nonempty and opposite
signs when both nonempty. Otherwise choose a pair of nonzeros of
opposite signs on the same arc, or a pair of like signs on distinct
arcs, and fill the zeros to alternate on these four positions. Use
the chord through the two zeros. Three or more zeros and any nonzero
would also permit four alternating signs. This proves the assertion,
since a relation represented this way makes the joint rank at most
five. Sparse equalities with many zeros are not excluded by this test.

## Varying supports in dimension four

Let W ⊆ X require the two vector closures in the physical unit
directions. Write H_P for the symmetric support-to-length map on
P = A,B in [the area lemma, §4](area-signature-obstruction.md).
If dim W = 4 there is a nonzero v ∈ W with restrictions

    v_A = H_A x,     v_B = −H_B y,     x ≥ 0, y ≥ 0

entrywise for some support offsets x,y. In particular every directed
width of the formal closed polygon v_A, measured as the difference
of projections of the original maximizing and minimizing vertices,
is nonnegative, and every such width of v_B is nonpositive.

To prove this choose arbitrary h_P with H_P h_P strictly positive.
Its consecutive supporting lines with the physical outward normals
bound a strictly convex polygon with these side lengths. Indeed their
successive intersections trace the closed list with the prescribed
positive lengths and increasing directions making one turn, as in
[positive deformation](bank-length-deformation.md). Translate so the
origin lies inside, leaving h_P paired with any closed list unchanged.
The points N_i/h_i for the outward normals N_i are the strictly convex
cyclic vertex list of the polar polygon. Explicitly they are ordered by
ray angle and each is exposed by an interior point of its corresponding
original side. Thus the chord separation proof still applies to rows
(h_i,N_i), by taking weights h_i on these polar vertices. A chord
cutting the interiors of two selected transition edges strictly
separates the desired signs. The two normal rows vanish on W by
closure. Hence the two scalar functionals h_A·v_A and h_B·v_B on W
must be independent by the codimension test.

In particular no two such strictly positive length choices induce
equal functionals. Consider the linear subspace L of pairs
(H_A h_A,H_B h_B) for which the induced functionals agree on W.
It misses the open positive orthant. Separation gives a nonzero
nonnegative pair (x,y) perpendicular to L. The functional

    h_A·H_A x + h_B·H_B y

therefore vanishes on the kernel of the map sending (h_A,h_B) to the
difference of induced functionals in W*. It factors through that map
and so is evaluation at some v ∈ W. Comparing coefficients proves
the identities, and v cannot vanish since pairing with any strictly
positive length choices gives positive total. To see the width claim,
each maximizing vertex for a given direction lies on two successive
support lines whose normals span that direction by nonnegative
combinations. Its projection in the formal polygon with offsets x is
therefore nonnegative, and the same applies in the reverse direction.
Ties give equal projections even on the formal polygon. Reverse the
sign for y.

These are necessary tests. They do not prove existence of a pair at
equality, a periodic alternative, or an unconditional improvement of
q ≤ 8 or dim W ≤ 4. No computation or priority claim.
