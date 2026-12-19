# Closed groups of sides must occur together

18 December 2026. Internal proof for independent review. No priority claim or computation.

## Statement

In a plane tiling by finitely many genuine convex polygons, label each entire side by a color. Require agreement across positive-length contacts. Allow an arbitrary color set, infinitely many colors and different assignments per tile, either hand, omissions and partial contacts. Require that on each tile the counterclockwise vectors of the sides of each occurring color sum to zero and include at least two nonparallel vectors. Thus they form a convex polygon of positive area in their inherited order. Indeed their direction gaps are less than π by closure and noncollinearity, and the partial sums measured normally from any one side first increase then decrease back to zero.

**Conclusion.** Any two occurring colors occur together on tiles of positive lower count per area in growing squares centered at the origin. Each occurring color itself has the same density guarantee. There are finitely many colors. For each color, all tiles carrying it are connected through contacts of that color alone.

## Proof

Fix a color a. Integrate the vector increment equal to physical displacement on its sides, zero on all other sides. This agrees across contacts and closes around each tile. Thus there is a continuous piecewise affine map F to the plane, taking the origin to zero. Indeed subdivide at all native vertices, integrate on the connected edge graph (a generic segment crosses finitely many sides by area packing), and sum faces inside each simple edge circuit to get zero. Extend affinely on centroid triangles with the mean of the native image corners at the centroid. All this uses only finitely many models up to isometry since a tile needs only its subset of a-sides. In particular F has a uniform Lipschitz bound, and is constant on every tile missing a. Its integral of the Jacobian determinant over each tile carrying a is the area of its a-polygon by triangle cancellation, bounded below by some δ>0 independent of a. Call such tiles active.

First there are quadratically many active tiles around one fixed active tile T. Let N(j) count active tiles at positive-contact graph distance at most j from T, with paths required to stay active. Sum the signed image areas of this finite patch. Its planarized oriented boundary is a union of closed walks by cancellation, even at multiple incidences. Nonconstant image edges on the boundary have active neighbors, so they come only from tiles at distance j. Their combined image length is at most P times N(j)−N(j−1), where P is the maximum perimeter and N(−1)=0. The absolute signed area enclosed by an image walk is at most its squared length, by translating its first vertex to zero in the shoelace sum. Therefore

    δ N(j) ≤ P² (N(j)−N(j−1))².

Subtracting square roots gives √N(j)−√N(j−1) ≥ √δ/(2P). Graph distance j reaches only physical distance O(j+1), proving the claim with a uniform asymptotic constant. Since each tile uses boundedly many colors, summing over any finite set of colors already bounds its size uniformly.

Now rescale all color maps simultaneously as F(Rx)/R along any sequence R tending to infinity. Extract a locally uniform limit G for each by the uniform Lipschitz bounds, and take weak-star local limits ρ of the corresponding active tile indicators at Rx. The basic Lipschitz and determinant compactness facts are as in the [area test](area-signature-obstruction.md). In detail first derivatives converge distributionally and weak-star locally in bounded functions, and for any two scalar coordinates u,v even of different maps the identity

    det D(u,v) = ∂₁(u ∂₂v) − ∂₂(u ∂₁v)

passes to distributions by uniform convergence and the derivative bounds. The identity follows by smoothing. Replacing the determinant on each scaled tile by its tile mean costs o(1) against any fixed smooth test function, by vanishing diameters and uniform bounds. Hence for positive uniform constants c,C,

    det DG ≥ c ρ,     |DG| ≤ C ρ      almost everywhere.

The second assertion uses vanishing derivative on inactive tiles before passing to the limit. The quadratic count implies ρ has positive integral in a bounded disk, since tile areas have a positive minimum. Thus G is nonconstant and |DG|² ≤ K det DG for some finite K.

We include the needed noncollapse argument to avoid invoking any planar quasiregular mapping theorem. No fiber of G can have positive area. Otherwise after translation suppose G=0 on a positive-area set in a disk which also has positive area where |G| exceeds some fixed b>0. Work in a larger disk and choose M so large that L(r)=log(M/r)>1 there for r=|G|>0. For 0<ε<b use the target vector field

    V(y) = y / (s² L(s)),       s=max(|y|,ε).

Its divergence w is 1/(s² L(s)²) outside the small circle and 2/(ε² L(ε)) inside. In either case |V|²≤w. Choose ε decreasing to zero with preimage of its circle null, possible since at most countably many levels have positive measure. By the same determinant identity applied to coordinates of V(G) and G, for a smooth compactly supported cutoff η equal to one on the first disk,

    ∫ η² w(G) det DG ≤ 2 ∫ |η| |Dη| |V(G)| |DG|.

Indeed the left integrand without η² is the sum of Jacobians of (V₁(G),G₂) and (G₁,V₂(G)). Integration by parts places derivatives on η² and the G coordinates. The chain rule holds off the excluded level. Cauchy–Schwarz and distortion now bound ∫ η² w(G) |DG|² independently of ε. Thus the gradients of log L(max(|G|,ε)) have bounded squared integrals on the first disk. Poincaré's inequality bounds the variance there, impossible by divergence on the zero set and boundedness on |G|>b.

It follows that {ρ>0} has full measure. In fact at any point in its essential support, every neighborhood eventually meets scaled active tiles by weak-star convergence. The same graph-distance estimate from such a tile gives ∫ρ ≥ c' r² in every radius-r disk about the point, by using tiles in the inner half and allowing scaled diameters to vanish. Off that support G is locally constant by the derivative estimate, impossible by the fiber argument. Lebesgue differentiation proves the assertion.

If two colors had subquadratic joint counts along some sequence of centered squares, rescale by the side lengths along that sequence. On compact subsets inside the unit square all mixed Jacobians between coordinates of their two maps tend distributionally to zero, since the finite-scale products vanish outside jointly active tiles. Thus all cross determinants between rows of the two limiting derivatives vanish almost everywhere there, impossible because both derivatives are invertible almost everywhere. Finally split any color by the connected components of its tiles under contacts of that color alone. The assumptions still hold. Distinct components could never occur together, so there is only one. This proves the theorem.

## Angle gains and hexagons

Choose a real side value b_i on each indexed prototype. Suppose that on each polygon each equal-value class separately satisfies the vector closure and nonparallel hypotheses above. Require the changes b_(i−1)−b_i at corners to sum to zero on every actual full star and half-fan of native corners. A sufficient condition is to check every multiset summing to 2π or π, respectively. Then heights h_T on tiles exist making

    a = h_T + ε_T b_i

equal across all contacts, with ε_T the hand. This is the dual integration in the [spin argument](angular-spin-budget.md), since the gains telescope around every vertex and flat sectors contribute zero. Use a as the color. Thus every pair of attained side values differs by a difference of two original b values on one polygon. This bounds the entire set of heights modulo one additive constant, improving logarithmic growth in this case. No integrality is needed. The same conclusion holds for vector-valued b by coordinatewise integration. For additive homomorphisms on the direction group one may simply color the physical directed side by the homomorphism, which vanishes on reversal.

For two hexagons neither tiling alone, suppose each has two such groups, necessarily triples. Require the gain condition only on angle-legal triples. By the [hexagon limit](hexagon-limit-and-periodicity.md) one can use a whole-edge trivalent tiling. Let d,e>0 be the two within-prototype spreads for scalar b. Then either d=e or their ratio is 2 or 1/2. Indeed the attained colors lie on a line and realize exactly those distances by the theorem and occurrence of both shapes. Three ordered points with at most two distances must be equally spaced, and four need at least three distances.

If d=e there are only two colors. Each tile has at least four cyclic changes of color, since two consecutive monochromatic runs would place one of the two closed triples in a semicircle. At a trivalent vertex there are at most two changes. Counting on large squares with the usual O(R) boundary error, there are twice as many vertices as tiles up to O(R), by counting corners. Thus only O(R) tiles have more than four changes. Each species has positive lower quadratic count by [uniform occurrence](two-type-uniform-density.md), so both native partitions must have word 001011 up to reversal, cyclic order and exchange of labels (two runs of lengths one and two per color). This excludes even one alternating partition when the spreads agree. The surviving words and the unequal-spread case are not classified here. No claim follows for groups consisting of a parallel pair, or for arbitrary angular gains failing the separate closure tests.

## Scope for finite banks and restart

The proof never needs a bound on bank lengths, nor a complete straight line. In particular it applies unchanged if every bank is finite. At a partial contact the two sides must carry the same color. In the gain application this holds on every positive-length contact including overhangs. Equal color totals on opposite banks alone do not ensure agreement of the physical subsegment increments used here.

For a trivalent hexagon graph one can impose the angular gain equations on just a proposed support of triples and test simultaneous separations of the two vector-closed triples per shape. Two independent variable spreads would allow a linear combination avoiding the three ratios above, an obstruction. For a one-dimensional residual gain with equal nonzero spreads, pass to a limit without the O(R) defects as in the hexagon limit. Then exactly one corner per vertex is monochromatic. The two monochromatic corners per face of 001011 are two corner steps apart. Any finite cycle of one color on the primal edge graph would separate the tiles inside and outside, each carrying the other color, contradicting connectivity along the latter. These are additional constraints on the residual hexagon graphs. A period proof or exclusion for these graphs, the three-color factor-two graphs, and the large class without such gains would still be needed to close this approach for hexagons.
