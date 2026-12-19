# Independent review of the Cairo ring periodic alternatives

**Verdict: VALID.** The [construction](../lemmas/cairo-ring.md) supplies a
doubly periodic tiling for each of the six necessary residual targets of the
[reviewed reduction](../lemmas/partial-contact-cairo-mixed-quotient-six-stratum-reduction.md).
Together they exclude aperiodicity for two Cairo pentagons with four distinct
arms per species and exactly two shared arm lengths. The argument applies to
arbitrary contacts and isometries because that is the scope of the necessary
reduction. A periodic witness suffices to refute the universal aperiodicity
condition. Combined with the separate at-most-one theorem, the exclusion
extends to at most two shared lengths within the same distinct-arm scope.

## Methods and hostile checks

- The independent checker reads original native words from the retained
  first-corona inputs, a separate representation from the construction
  checker. For each affine certificate, it tests coefficient identities for
  native side lengths, including the wraparound segment of a subdivided
  fifth side, exact closure, endpoint positivity, and mate matching. Each
  affine length is nonnegative at both boundaries and has a nonzero
  coefficient vector, hence is strictly positive in the open interval.
  It also checks both normalized fixed rays and the ten side identities
  identifying ray 906 inside the 239 interval.
- The possible fixed darts of the quotient do require a lift. Rotating a
  lifted face state by six heading units across a self-mate gives a different
  state, so gluing remains pairwise with no folded boundary edge. Each
  base vertex walk has exact angle sum 360° and returns to its starting dart.
  In the lift the heading change along the vertex walk is minus the
  accumulated angle modulo 360°. Thus the lifted walk returns after one turn,
  and any return at a smaller positive turn would have a nonzero heading
  change. This gives Euclidean vertex neighborhoods even at straight
  subdivision points. Connectedness and compactness follow from the finite
  reachable-state component. The heading frames agree across each edge.
  A complete simply connected flat surface with its parallel frame develops
  onto the plane, and the frame makes the deck group act by translations.
  Its compact quotient forces rank two.
- The separated-domain handoff was checked against potential gaps. For
  46, positivity of the fourth P arm and second Q arm implies
  w/3 < b < 3w/2. For 49, positivity of its second P arm and fourth Q arm
  implies 0 < u < 7w/3. The swap u=3w−2b exchanges the two words exactly
  and takes these intervals to each other. In the 46 coordinate b, the 46
  certificate covers b<w and the 49 certificate covers b>w. At b=w there
  is an internal arm equality. This argument covers all permitted actual
  order chambers without further conditions. The 239 certificate covers
  exactly the open interval left by the existing reduction. Each positive
  dimension-one ray has Pa>0, so its normalized witness scales to every
  metric on the ray.
- An independent packing audit reconstructs all six exact sample motifs
  and projects them to lattice coordinates. Bounding-box inequalities give
  finite exhaustive sets of lattice shifts that could intersect. An exact
  separating-axis test excludes all interior overlaps, including self
  translates. The sum of areas equals the lattice determinant. Any gap in
  the periodically repeated, locally finite union of closed polygons would
  contain an open disk of positive area. Thus the audit proves plane
  coverage at the six sample parameters independently of the surface
  argument. It checks every drawing vertex, species and basis against the
  corresponding exact sample, using floating point only to compare the
  serialized drawing and select its basis.
- No defect remains in the mathematical claim. The sample cell counts P+Q
  are 8+2 for 239, 8+2 for 906, 4+12 for 575, 16+4 for 759, 10+2 for 46
  and 5+1 for 49. The atlas comparison checks normalized cyclic and
  reflected sidewords against stored finite atlas polygons, including
  those generated outside the static catalog. The closest existing pair
  has separation 0.026584 in maximum normalized side discrepancy. The
  closest two new samples have separation 0.085540. This comparison uses
  serialized geometry and is an atlas duplication screen, with no external
  priority conclusion. No minimum cell size is claimed.

The [independent checker](cairo-rings.py) runs without solver or derived
certificate writes:

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/cairo-rings.py

The result leaves three/four shared arm coincidences and exceptional internally
repeated arms outside its scope. The existing generic repeated-arm dichotomy
already handles generic metrics in those families. A remaining search should
target the event/host equality hyperplanes excluded by that theorem. Where
these yield surviving affine strata, lifted edge-pairing certificates can
cover full open parameter chambers once affine lengths and links verify.
A failed quotient encoding alone carries no untileability implication.
