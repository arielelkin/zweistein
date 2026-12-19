# Exact turns and a partially aligned pair of slots

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species development](heading-two-species.md) and [row transport and cut](heading-species-row-shifts.md). All conclusions concern periodic alternatives under those development hypotheses. No computation or particular new tiling.

## Real turns

The heading nonresonance test of the row theorem suffices **over the reals** with the following prescribed lifts. For each of A and B lift its three directed native headings in counterclockwise order within a single turn, starting with the same slot. Use the differences d_r of these lifts. The real relation test is independent of the starting slot, since changing it adds a common constant to the three differences. As in that theorem the partner species may vary freely.

To prove this, consider a formal triangle vertex on a seam and its six cyclically incident tiles, three per bank. Each bank sees each of the three native gaps between consecutive selected slots once, by alternation of base and intervening triangles. In the actual plane follow the corresponding six centroids linked by spokes through the matched midpoints. This is a simple polygonal circuit by convexity and whole matches. Its empty side in the selected graph is its bounded side. Indeed all unused third spokes are on the same side by cyclic order. The connected infinite graph must reach infinitely many tiles through them and a bounded region contains only finitely many. Orient the circuit counterclockwise, so at each centroid it enters at r and leaves at s with no intervening selected side in the clockwise boundary interval from r to s.

The sum of the **native exterior turns** on these six intervals is exactly 4π. Here each interval is read in its own tile's physical clockwise direction, using the corresponding positive gap in its native model. For detail, let β be the positive clockwise angular sweep of centroid rays from the r to the s midpoint, and α the analogous sweep of outward normals along that boundary interval. Let δ_r and δ_s be the signed counterclockwise angles from the outward normals to the radial rays, in (−π/2,π/2). Then

    β = α + δ_r − δ_s.

Indeed one may follow the continuous radial direction along the boundary and the piecewise constant normal, turning it at corners through the exterior angle. Their difference stays strictly within a right angle since the centroid is interior and the interpolating normals are supporting. The turn of the circuit at the centroid is π−β. At a shared midpoint its turn is the next δ_r minus the previous δ_s, as the outward normals oppose. Thus the total turn is the sum of the six π−α, proving the formula.

Subtracting the two copies of the three A gaps leaves zero. Each B tile contributes the difference in its gap, namely the difference of the corresponding d values in native counterclockwise order. In the notation of the row theorem this yields exactly

    (D_i^+ − D_i^-)(d_i − d_k) + (D_j^+ − D_j^-)(d_j − d_k) = 0

in R. Indeed along either bank traversed rightward the slot list is k,r,s,k, so the weighted consecutive differences telescope to (x−z)(d_r−d_k)+(z−x')(d_s−d_k) on the upper bank, before the hand sign. Reversal of the circuit direction on the other bank and the two hands give the indicated relative signs. The row argument now applies unchanged.

## Midpoint obstruction with two aligned slots

Consider a possible remaining slot k of the formal development, with i,j the same-hand slots. Assume d_i=d_j and d_k differs. Rotate the native models to make their directed i and j headings coincide. Write m_r for native midpoints and define native vectors separately in each model by

    A = m_i−m_k,   B = m_k−m_j,   V = A+B.

Here the vector letters A,B in formulas are unrelated to the species names. Use Δ for value on species 1 minus value on species 0. Take a unit vector e along the axis of the linear reflection exchanging the two directed native k unit tangents, also when they are antiparallel. Suppose

    Δ(A−B) ∉ {0, ΔV, −ΔV},
    e · Δ(A−B) ∉ {0, e · ΔV, −e · ΔV}.

The second condition implies the first. Then an array with this remaining slot yields a periodic alternative. Thus one may combine this test with other sufficient tests on the other possible choices of k.

Indeed on any seam the real turn identity gives ε_upper(x−x')=ε_lower(y−y'). A change on either bank means both change. In the same-hand case necessarily y=x and y'=x', while in the opposite-hand case y=1−x and y'=1−x'. Name the first upper step i, interchanging i,j if needed, which negates V and preserves A−B.

Use physical coordinates with the first upper tile's native orthogonal map equal to the identity, allowing reflection of the coordinate system. Since i and j align across species, the next two maps are −Id and Id. Thus the displacement between the two shared k midpoints is

    A_x + V_z + B_x'.

For equal hands the first lower map is −Id by the k match and y=x. The reversed step order gives lower displacement B_y + V_w + A_y'. Equating displacements implies

    (x−x') Δ(A−B) + (z−w) ΔV = 0,

contradicting the first condition. For opposite hands the first lower map is the reflection R exchanging the two native k tangents, since the directed counterclockwise tangents oppose and the hands differ. The unchanged step order gives lower displacement R(A_y + V_w + B_y'). Projection on e therefore gives

    (x−x') e · Δ(A−B) + (z−w) e · ΔV = 0,

using y=x' and y'=x. This contradicts the second condition. Thus each bank on every seam is constant in species. Each row alternates two constant choices, leaving only finitely many row words with hand and phase. A repeated row gives the claimed translation by the cited cut.

This condition needs no transport of individual step sums or differences, and places no restrictions on the two banks of a constant seam. Outside the stated resonances and tests the broader variable-partner question remains open.
