# Independent review of the joint area criterion

18 December 2026. **Verdict valid.** The [claim reviewed](../lemmas/odd-area-forms.md)
is the simultaneous necessary condition for arbitrary and periodic tilings,
its whole-side and mirror specializations, and the exclusion of the stated
seven-length example. No plane construction is inferred.

## Possible failures checked

* **Directions outside the field.** Across a positive contact, the next unit
  frame is a product of the preceding frame and a quotient of two native
  units, conjugating as necessary and allowing a minus sign. Paths avoiding
  vertices connect the interiors. Thus the transformed frames are also
  products of transformed native units. The smaller field K' suffices even
  if the odd-power map loses information. Embedding the *coordinates*
  preserves the circle and the product law. No extension sending i to a
  different square root is needed.
* **A reflection combined with an imaginary length change.** The reflected
  polygon's positive list reverses order and negates conjugated *units*,
  leaving complex parameters untouched. The different-side term from
  positions j before l in the original order is half the imaginary part
  of conjugate(d_j)d_l. Writing the two complex factors as unit and length
  shows that the sine contribution is fixed under reflection, the cosine
  contribution negated. This gives exactly the factors of 1/4 and the sign
  of iC. Both real closure equations must hold even for complex parameters.
  Equality of lengths on a mirror pair of slots then makes the two placed
  edge fields identical on the same polygon, so the restricted C vanishes.
* **Disjoint endpoint sets and very short partial contacts.** Run coordinates
  from the [bounded case](area-signature-independent.md) and
  [lattice case](periodic-area-pencil-independent.md) work on all of E before
  restriction to a particular closure kernel. On a lattice line even disjoint
  banks drift by the same sum of whole sides per primitive lap. The extra
  area along a subdivided side cannot be dropped. Its actual ordered pairs
  of elementary lengths give exactly iD since the common unit has modulus
  one. This calculation works on either orientation of the run. The same
  rows and actual orders work for each transformation. No numerical field
  claim on the physical slide is needed.
* **Densities or signs chosen separately for each test.** A finite list of
  finite bases and polarization samples has one common subsequence. Packing
  gives bounded unscaled absolute integrals of the gradient and Jacobian
  even on thin centroid triangles. Under rescaling the derivative contributes
  no extra factor and tile areas divide by R². Distributional convergence
  of first derivatives with local L¹ bounds permits continuous tests, enough
  for the divergence formula because the potentials converge uniformly on
  compact sets. The limits of the indicators divided by native areas and
  of the skew corrections can be taken simultaneously. Singleton exclusion
  supplies lower density bounds via translated limits. Differentiating all
  identities at the same point gives one tuple of real parameters. No
  existence of a single global asymptotic frequency, or of positive density
  for both hands separately, is assumed.
* **Period and field tests.** The [strip reduction](unrestricted-one-to-two-periods-review.md)
  supplies a possibly different lattice tiling. The orbit-normalized area
  is Im(conjugate(Ux)Vx)/m, so division of just the first row by m is
  correct. A primitive line translation can occur as the first vector of
  a positive lattice basis. Its period row at a bank endpoint is a unit
  times a real row, so factorization of the real restriction follows.
  A nonsingular binary restriction has negative determinant with absolute
  value the norm of det(P)/2. Conversely a diagonal binary form (p,q) with
  −pq a norm is isotropic since −q/p is a norm. Splitting the hyperbolic
  plane and adjoining the radical gives the stated abstract representation.
  The rank-one column has value p. None of these converses establishes a
  lattice tiling.
* **Degenerate or relabeled ternary restrictions.** In dimension three the
  determinant expansion has no odd powers of the skew entries, and the
  quadratic term is minus vᵀHv, including off-diagonal terms. Four rows
  have column degrees bounded by 1,1,1,3. Zero columns or identically zero
  determinants need separate handling as stated in the lemma. The rank
  and inertia conclusions for two mirrors use the negative subspace of
  codimension two and the positive physical direction. For a single mirror
  with nonsingular H a zero denominator is impossible in a tiling. For the
  identity transformation and K totally real the ratio belongs to K.
  Taking the embedding images of the same three vectors keeps the
  numerator and denominator nonzero. Including all embeddings in the
  simultaneous test fixes the same t² at all of them, since r is rational.
  Every conjugate of this element occurs by extension of embeddings, so
  it is rational. A positive nonsquare then contradicts any lattice orbit
  count. This uses the actual forced value of r for every competing
  tiling, whole-side contact in the competing tiling and both species
  present. It would be invalid to test only a preferred assembly or
  apply the whole-side formula to partial contacts.

## Independent arithmetic

Replayed the producer and [reconstructed](odd_area_crosscheck.py) the
single specified pair at powers 1,5,7,11. The second program computes
shoelace areas of the direct and reflected images at complex test
vectors, polarizes and samples the determinants at (0,0), (1,0),
(0,1), (1,1). It does not import the producer or sum the pairwise matrix
formula. I obtain seven positive distinct lengths, a unique endpoint
tuple per host (a small endpoint test only), the claimed discriminant
and a four-row determinant −188416/27. Positive closure with strictly
increasing headings through one revolution gives strict convexity.
The only two angle sums give a forced count ratio of one by counting
105° and 150° corners, so the simultaneous contradiction applies.

From the root with assertions enabled, Python 3.12.16 and Sage 10.9
under the repository lock, both runs completed without solver, seed,
timeout or symmetry reduction.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/odd_area_example.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/odd_area_crosscheck.py

No defects or repairs. Whether any tileable pair realizes the nonsquare
condition remains open.
