# Independent review of the collapsed-direction handedness test

19 December 2026. **Verdict valid.** The
[claim reviewed](../lemmas/ratio-force-collapsed-directions.md) is the
uniform cancellation of signed B counts in whole-edge tilings under the
sign-character and slot-rank hypotheses. The review also covers the
higher-B-rank variant, localization to one transformed line, the physical
area exclusion with a fixed unsigned ratio, and the exact fixture.

## Heading and rank checks

* A tile frame may have rotation factor outside the native group G
  before normalization. If the first tile has rotation factor g, a
  positive contact forces the quotient of adjacent rotation factors to
  be a product of native directions and their inverses, with a possible
  minus sign. A path through tile interiors crossing edges away from
  vertices connects every tile to the first. Thus all placed directions
  belong to the coset gG. The increment can be defined using ε(z/g) in
  the original spatial coordinates. This works even if the square
  axes are fixed while the starting frame varies between tilings.
* The torsion subgroup of the finitely generated circle subgroup G is
  finite cyclic of even order N. The element −1 is the N/2 power of
  a generator. If N/2 is even, every sign character sends −1 to +1.
  Otherwise a generator can be sent to −1 and arbitrary signs can be
  assigned on free generators. This checks both directions, including
  direction groups with infinite free part.
* For matrix entries +1 above the diagonal, the basis e_j−e_n of
  the signed-sum hyperplane gives the same matrix rule. Subtracting
  successive homogeneous equations gives alternating coordinates.
  The first equation leaves one free coordinate in odd dimension and
  gives zero kernel in even dimension. A restriction to codimension d
  can lower skew rank by at most 2d by adding the omitted rows and
  columns back one at a time. In the B image only B length
  identifications and at most one A relation need be counted. An A
  coefficient on a private label can eliminate that relation without
  making any restriction on B. Additional dependencies only improve
  the bound. Pullback by the surjection onto the image preserves rank.
* On a reflected frame the positive traversal reverses and conjugates the
  units, leaving the complex length parameters alone. The skew area
  changes sign. A mirror-symmetric polygon admits both frames on the
  very same placement. Each physical directed side has the same unit
  and numerical length class in the two readings, hence the same
  increment. This proves cancellation for A before taking any limit,
  even with arbitrarily chosen frames. For the asymmetric variant,
  a nonzero B coefficient gives rank at least rank(C_B)−rank(C_A)
  regardless of the A coefficient. If this exceeds two it contradicts
  the Jacobian identity.

## Uniformity, periods and scope

With whole sides, each fixed prototype has finitely many centroid
triangles with positive altitudes. The edge increments are uniformly
bounded on each fixed parameter vector and vanish around every tile.
The tile boundary sums imply that the increments cancel on finite edge
circuits, giving a potential. Its linear interpolation on centroid triangles has a
uniform Lipschitz bound depending on the prototypes and vector, even as
frames or tilings vary. This gives local uniform subsequences of the
normalized blow-down functions. Jacobian measures pass to the limit by
the divergence identity in the [odd area theorem](../lemmas/odd-area-forms.md).
Freezing a test function once per tile gives an error of order 1/R
since all diameters, tile area bounds and interpolated Jacobian bounds
are uniform. For finitely many polarization samples the matrix identity
holds on one common subsequence. The right side at almost every point
has at most rank two, since it is the pullback of a two-dimensional
area form. The signed B density must therefore vanish along each such
subsequence. Its integral on a fixed rescaled unit square converges to
zero since the weak-star tests include the square indicator. Uniform
packing bounds the boundary discrepancy between indicator integrals
and counts by O(R). This disproves the existence of any violating
sequence of square sizes, centers, tilings or frames.

For a lattice tiling one may index the frames by translates since a
compact tile has trivial translational stabilizer. The signed count in
a fundamental cell divided by its area is then the large-square
limit, so the uniform conclusion implies the exact orbit balance.
The convergence assertion concerns the *difference* of the handed
densities. Convergence of either unsigned density would require a
separate argument. The simultaneous physical-area test uses the same frames
and subsequence, and both species' limiting local unsigned densities
are positive by singleton exclusion and the
[uniform density theorem](../lemmas/two-type-uniform-density.md).
Hence a forced count ratio and the vanishing skew terms imply physical
rank at most two.

For the localized claim, a rotation of the transformed line to the real
axis multiplies all varying increments by one unit and preserves area.
The selected parameters are private to B and occur at one slot each,
so they impose no A equations and no B identification beyond the
single signed closure. All zero slots can be dropped from the matrix.
The same rank computation first exceeds two at five surviving slots.
For finite order N=2^v d with d odd, the map u ↦ u^d has image order 2^v
and preserves reversal. Equality of directions modulo reversal is exactly
the required collinearity.

A partial whole-side overlap would put a genuine corner at the relative
interior of another side. With such a corner present, all sectors on
the other side of the line must be corner sectors and sum to π. Thus
excluding every native angle multiset summing to π eliminates this
exception. When partial contacts occur, signed balance requires control of the
extra partial-side skew correction in the Jacobian identity.

## Independent fixture check

The [independent reconstruction](ratio-force-collapsed-crosscheck.py)
uses the two heading words in degrees. It solves the specified length
equations, checks every point lies strictly to the left of each
nonincident oriented side, and checks the mirrored A corner and length
words. Polygon areas are computed by shoelace and polarized to obtain
physical rank four. Applying the ninth power in the heading group
of order 18 gives a five-dimensional closure space and skew ranks
zero and four for A and B. These ranks were checked by evaluating
shoelace areas at sums of real basis vectors and imaginary multiples
of real basis vectors. The Euler-walk formulation tests all multisets
of three of the 12 native indexed corners, leaving four admissible
colored multisets. Each pairs the B corner at 160° with one A
corner adjoining labels 2 and 0, and a second A corner adjoining
labels 0 and 1. The three distinct labels give two cyclic traversals
and three starting positions, so there are 24 ordered stars. Only
five of the twelve corners appear. The 100°, 140° and 160° incidences
give the unsigned ratio one as claimed. In particular neither species
can tile alone under the stated contact permissions.

Both exact scripts completed under the repository SageMath lock, with
assertions enabled and without random choices or solver limits.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/ratio-force-collapsed-fixture.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/ratio-force-collapsed-crosscheck.py

No defects requiring repair were found. Existence for candidate pairs
outside the exclusion and the unrestricted two-tile problem remain open.
