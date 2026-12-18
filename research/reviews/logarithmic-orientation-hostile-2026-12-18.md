# Hostile review of the logarithmic orientation bound

18 December 2026. **Verdict: valid under the stated deformation
hypotheses.** Reviewed [the whole-edge and bank-graph clauses](../lemmas/logarithmic-orientation.md),
including reflected tiles, arbitrarily short planarized segments,
points on multiple boundaries, and scale changes.

A positive-length contact relates the two native directions up to
sign and conjugating either as appropriate. These directions and
their inverses lie in the stated group. A short generic broken path
avoiding the vertices gives a contact chain whose length is uniformly
bounded when the endpoints are within bounded distance. Uniform
packing follows by comparing the sum of tile areas with the area of
a fixed-width neighborhood. This works even for endpoints on
boundaries by moving each endpoint through the chosen tile's interior.
The native height variations along that chain are uniformly bounded
per contact.

For unrestricted contacts, the [reviewed straight-run decomposition](../lemmas/area-signature-obstruction.md)
gives full native side partitions on both banks. A rational-linear
length functional gives identical coordinates at shared endpoints
if both banks were anchored at a shared endpoint. The signed
residual from `k` times physical length sums to zero over every
cycle, so removal of loops from a finite bank walk bounds the
residual on every interval of whole sides. Consequently the
increment for a short planarized segment is bounded uniformly,
without dividing by its length. Entire-side increments, summed
along the native vertex order, are the common linear placement
applied to the native derivative equation, plus a term proportional
to the native ordinary closure. On reflected tiles this uses
`J*conjugate = -conjugate*J`, exactly matching the sign in the
native contribution to `H(d)`. Hence the summed displacements
are closed. Integrating across simple loops cancels internal
planarized segments and requires only finitely many faces by packing.

Subtracting `h(T) Jx` on a tile leaves uniformly bounded oscillation,
including at the centroid by its affine averaging rule. The
parallel projection along a chord cancels every `h(T) Jx` term
regardless of the number of hand changes. Intersections of a
convex tile with the chord are intervals and the number of tiles
meeting the chord is bounded linearly in its length. For a
nondegenerate comparison triangle, closing the three increments
and subtracting one common spin gives two independent rotated
edge vectors. Their lengths are of order `L` and their determinant
is bounded below in magnitude by a fixed multiple of `L²`. This
bounds spin differences by a constant per comparison. In the
doubling step and in the final comparison to any length between
`L` and `2L`, the perpendicular auxiliary chord of length `L`
gives uniform angle bounds. Reversing the chord leaves its spin
unchanged. The unit-scale contact chain and oscillation bound tie
each endpoint tile's height to that spin within a fixed constant.
There are logarithmically many comparisons.

No mathematical defect was found. The discrete-height consequence
was clarified to require a uniform bound on the path lengths.
The argument assumes solvability of the derivative equations, and
in the unrestricted case also requires the bank cycle condition.
It gives no further restriction on plane tilings lacking these
hypotheses.
