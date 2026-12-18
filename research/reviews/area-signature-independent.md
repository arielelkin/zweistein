# Review of the area-signature obstruction

**18 December 2026. Verdict valid** for the [bounded-increment theorem](../lemmas/area-signature-obstruction.md)
when neither shape tiles alone. The extension to edge-to-edge tilings uses
a uniform lower bound on both species in translated large squares, as
ensured by relative density. A lower bound in squares centered at the
origin alone would leave a gap in the localization argument.

**Cycle and endpoint checks.** I tried arbitrarily long runs, a translated
pair of incommensurate banks with no common endpoints, and a breakpoint
simultaneously native on both banks. A bank transition always uses two
different incident corners with their actual multiplicities. Deleting a
closed walk subtracts a sum of simple cycles, counting a shared vertex
once per traversal. The remaining simple path has bounded length. Thus
subtracting k times physical length from each bank leaves a uniformly
bounded discrepancy between any two endpoints, also on infinite runs.
Coincident anchors force agreement at every further common endpoint by
rational additivity. In the disjoint case independent origins work because
every planarized interval still receives one vector from the difference
of its assigned endpoints. No global anchor choice is needed before
integrating this closed cochain.

**Integration and concentration.** In a compact region the inscribed-disk
packing bound leaves only finitely many faces and cut vertices. Cancellations
over the interiors of simple edge circuits are therefore finite. Affine
interpolation agrees on every subdivided boundary interval, including
a reversed or collapsed image. I checked the case of subdivisions with
very small physical base and bounded image oscillation. The product of
the triangle area and the norm of any barycentric gradient equals half
the opposite side length. This controls the first derivative in L¹.
The absolute Jacobian integral per triangle is its unsigned image area,
also uniformly bounded. The signed sum is determined by the image boundary
because radial edges cancel and intermediate collinear vertices telescope.
Reflection reverses both the traversal and image orientations, so it
preserves the area form entering the average.

**Weak limit.** Tile counts in a fixed rescaled compact neighborhood are
O(R²). The preceding unscaled estimates pick up a factor R⁻². This gives
bounded total variation of first derivative measures there, enough for
weak convergence against continuous tests once distributional convergence
is known. Uniform convergence of the functions on compact sets then allows
one factor in the divergence formula for the determinant to pass through
that limit. This argument avoids assuming uniform local L² bounds on the
sequence. Smoothing for the product rule only uses local Lipschitz continuity
of one fixed interpolant or of the limit. The bounded absolute Jacobian
integrals independently control the error from freezing a test function
on each tile. Relative density of each species gives a positive lower bound
in every rescaled square before differentiation. Under the theorem's
non-omission hypothesis, absence of relative density would yield a
one-species plane tiling by compactness.

**Index.** Fixed-direction support coordinates have exactly the two
translation kernel directions, including along the equal-turn homotopy.
The circulant endpoint has one positive and n−3 negative eigenvalues
after passage to closed edge lists. Since the assignment into the two
lists is injective, their direct sum yields at least d−2 negative directions
on W. The limiting gradient is linear in W at a common point chosen using
finitely many polarizations. The determinant there has negative index at
most two, including when the gradient map has deficient rank. This gives
d ≤ 4. The number of independent cycle restrictions is zero or a−1 and
there are at most four scalar closure equations, giving the stated rank
bounds. No issue arises from noninjective single-shape projections.

No mathematical repair was needed. I requested an explicit local meaning
of uniform densities in the optional edge-to-edge formulation. This is
a necessary obstruction only. The review does not certify any numerical
screening implementation.
