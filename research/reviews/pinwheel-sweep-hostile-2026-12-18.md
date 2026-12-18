# Hostile review of the pinwheel fusion sweeps

18 December 2026. **Verdict: valid over the stated finite domains.**
Both full [sweep replays](../searches/pinwheel-sweep.md) were
byte-identical to their retained certificates. A separate exact
reconstruction verifies the spinning and control rules and exhausts
the placements in the displayed spinning two-placement obstruction.

The two one-step rules were reconstructed from the large-triangle
coordinates and checked for containment, pairwise separation and
area equality. Both rules give triangles similar to the native
shape. The long-leg vectors are parallel to `(2,-1)` or `(1,2)`
in both normalized rules. The parity of the signed determinant of
the long and short legs distinguishes the two direct and three
reversed rotating children from the five reversed control
children. Modulo quarter turns, if a parent has hand
`e` with values +1 or -1, its child adds `e` to the exponent of
`w`, and the child's hand is the product of the two hands.
After `k` direct steps, a reversal followed by direct steps gives
`2k+2-n` at depth `n`, for `0 <= k < n`. Distinct exponents give
distinct directions modulo quarter turns because no nonzero power of
`w` is a root of unity. In the control the hand changes at every
step, bounding the exponent to 0 or 1.

For the finite search, a path through the interior of a convex target
can avoid all atomic vertices. Thus a convex target cluster has
connected positive-length-contact graph. If a target contains a
current cluster and any of its vertices is strictly to the right of
an exposed directed segment, convexity forces an open subset of the
atom across that segment to be in the target. Induction therefore
preserves at least one branch within each admissible target. The
convexity assertion compares exact areas, the congruence signature
contains every squared pairwise distance in cyclic order up to
dihedral reindexing, and protected atoms cannot belong to a cluster
crossing the source boundary at the given cap. The exact-cover search
checks disjointness of all occupied atoms, which matters even for atoms
outside the protected subset. The scope was clarified to apply when
the displayed patch is used intact.

The independent verifier regenerates the 1,875 rotating
`fan111` atoms, recomputes all distances from the boundary using
positive-length collinear overlaps, and checks that 1865 and 1871
are protected. To exhaust placements of each of classes 13 and 67
at each atom, it maps the first hull edge to each ordered pair of
nearby mesh vertices of the required length, testing both hands.
Any placement has all hull vertices within the hull diameter of a
chosen point in the required atom, so the bounded vertex set loses no
possible occurrence. Containment and the sum of areas of wholly
contained atoms certify candidate hulls. The only placements are
class 67 at atom 1865 and class 13 at atom 1871, exactly as stored.
The five oriented edge determinants for each polygon at
`(920,900)` are strictly positive. Both interiors therefore contain
the same point.

The exhaustive counts rely on the reviewed sweep implementation and
its replay. Independent enumeration was limited to the four
class–atom incidence queries in the drawable rotating certificate.
The separately recorded preflight statuses agree with the summary
but were not needed for this review of the source exclusion.
The result leaves arbitrary source dissections and unrestricted
tilings by the surviving pairs open.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_december_source_examples.py
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.pinwheel_sweep /tmp/arisearch-source-review-pinwheel-spin.json --spin
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/arisearch-source-review-pinwheel-spin.json research/certificates/pinwheel-spin.json
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.pinwheel_sweep /tmp/arisearch-source-review-pinwheel-control.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/arisearch-source-review-pinwheel-control.json research/certificates/pinwheel-sweep.json
```
