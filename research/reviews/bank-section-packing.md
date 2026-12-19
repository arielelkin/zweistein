# Independent audit of [bank section packing](../lemmas/bank-section-packing.md)

18 December 2026. **Valid** for the path estimate, the conditional
sign bound and the finite reduction for fixed parameters. No repair.

I tested a cycle crossing the end of the chosen segment, repeated
states, reflection and a horizontal top edge. A convex genuine tile
cannot occur twice on the same bank interval. The slice at positive
height strictly below the top has open segment inside the tile, so
the total length bound follows even when endpoints touch. The zero
convention at the top loses no integral and avoids a boundary contact
issue. Reflection preserves a slice width. The common weights (or
common integral average) are essential to the sum estimate.

Loop erasure removes departures only, leaving an actual count
decomposition including the final state. A cycle of smaller diameter
contributes nonnegatively. At most (s+2)J maximal-diameter cycles
therefore fit after allowing sD loss on the simple residual path.
Splitting the original geometric segment at every maximal-diameter
occurrence leaves genuine subpaths to which the smaller-diameter
estimate applies independently. This handles arbitrarily disparate
scales. If using separate strongly connected components, each is
visited in one interval. With s_i states locally the b_i sum is at
most b, and hence the sum of b_i²+2b_i is at most b²+2b.

For the free version h cuts into at most h+2 nonempty strings give
n ≤ a(h+2), hence h−2t ≥ (n−B)/a. The clipped-string argument in
the short sign cutoff applies with the same a. There is no assumption
of a bound on clipped block size from boundary counting alone.
Widths, maximum heights and diameters use finitely many vertex
comparisons and linear intersections, including the zero convention.
Affine dependence in dimension s preserves both the widths and total
weight while eliminating extra heights. This verifies the finite
semialgebraic test for prescribed J,t. I found no implication that
a suitable J exists uniformly or that failure diagnoses tileability.

## Joint extension with [cycle drift](../lemmas/bank-cycle-drift.md)

**Valid**, including the replacement F=(2t+2)b. I checked this
extension after the initial review. It uses D_max globally for
strong cycles, so every path can charge at most (s+2)J strong cycles
regardless of which species occur. Counting their departures plus
the final simple path gives b. Removing neutral cycles need not
leave a directed path after reinserting strong ones, since only
residual counts enter (*). The bound on j follows by applying
physical length to the projected equality. For a line lap, repeating
the lap gives excess at most 2D_max independent of repetitions.
Thus the lap has nonpositive total excess and a closed decomposition
contains only neutral cycles. Equal lap lengths give equal projected
multiplicities. If there are no neutral cycles no periodic line lap
is possible. The suggested H works when neutral cycles exist because
m_C(w·l) ≥ D_max/J. The rest uses exactly the reviewed sign budget,
fixed-depth rooted graph transfer and periodic lap argument, so the
conditional scopes of those results remain in force.
