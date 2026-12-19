# Bounding recurrent bank words by cross sections

18 December 2026. Internal argument awaiting hostile review. No
new tiling or priority claim. Uses the free arrows of
[cycle drift](bank-cycle-drift.md) and the sign budget of
[short sign cutoff](short-sign-cutoff.md). This is a separate
sufficient test. No rational rank or length-ratio condition is used.

Fix an integer J ≥ 1 and two indexed genuine convex polygons. For
each directed native side i place its polygon above the horizontal
axis with i on that axis, using reflection if needed. Let f_i(y)
be the width of its intersection with the horizontal line at height
y>0, setting the width to zero at and above its maximum height.
Write l_i for the side length and D_i for the diameter of its species.
Put s equal to the number of oriented side states (twice the total
number of sides).

Choose any directed graph on these states that contains all possible
successive sides of a single bank at the purified angular signature.
Alternatively use the free graph with t>0 sign tests, as below.
Assume there is a convex combination g_i of the widths at finitely
many common positive heights (same heights and coefficients for
every i) such that **each simple directed cycle C** satisfies

    sum_{i in C} (g_i − l_i) ≥ max_{i in C} D_i / J.           (1)

Count vertices once per cycle, including loops. One can instead
use one or more directed subgraphs covering the path runs if transitions
between them have already been bounded. The proof here needs (1) on
one graph, though its strongly connected components may use different
choices if the argument is applied separately to each component.

**Result.** With b = s(1+(s+2)J), any actual bank path in the
graph has at most a = b+(b+1)b side states, repetitions counted.
The estimate is independent of the diameter ratio. In particular
for the all-transition graph, all blocks have at most 2a combined
sides. There are no rays or lines without simultaneous breaks.

Indeed, realize any finite such path in the given tiling along one
straight interval of length L, and let D denote the largest diameter
among the path's tiles. They are distinct since a genuine convex
tile has at most one side on a supporting line. At each height the
contributing slices have disjoint relative interiors. For heights
strictly between supports the interior of a slice lies inside
the tile. Extreme slices were set to zero. All slices lie over the
interval extended by D at each end. Consequently

    sum_i (g_i − l_i) ≤ 2D,

counting occurrences. Erase simple cycles from the path, retaining
one residual simple path with ≤ s occurrences. Each deleted cycle
subtracts the counts of its departures, so the sums decompose exactly.
The residual path contributes at least −sD. At most (s+2)J deleted
cycles can involve a tile of maximal diameter D. Thus there are
at most b occurrences with diameter D, including residual ones.
For a path using only one diameter this finishes the argument.
Otherwise split at each occurrence of diameter D. Each of at most
b+1 remaining strings uses only the smaller diameter, hence has at
most b occurrences by applying the estimate to that string itself.
This proves the claim without imposing a common scale for the shapes.

A convenient special case uses an integral average on [0,D_max],
where D_max is the larger prototype diameter. This gives
g_i = area(species i)/D_max by slicing. It satisfies the same
packing estimate directly. Thus no choice of heights is needed if
the area test alone gives (1).

## Free arrows and finite reduction

With t>0 use the free arrows in the directed weakening of the sign
test. Require ≥4 changes on each species for each sign test, and
at least two changes in every signed block rotation with equal
bank totals through combined size B = (2+2t)a. If (1) holds for
the free graph then the sign test conclusion holds with B.
Indeed every string of actual free arrows has at most a sides
even if abstract cycles exist. Cutting at h nonfree adjacencies
on both banks leaves at most h+2 such paths. Hence n ≤ a(h+2)
for n total sides. This is precisely the bound in the directed
weakening with at most a−1 consecutive arrows. On clipped banks
apply it separately to each contiguous included string. The cited
proof yields a bounded-block tiling whenever a tiling exists, and
a bounded-block periodic one whenever a periodic tiling exists.
For t=0 take the all-transition result above.

For fixed J,t, angular signature and sign tests all conditions are
semialgebraic, using the side-section endpoints or the area test.
For the convex combinations it suffices to use s+1 heights. Given
more, the s-dimensional vectors of widths are affinely dependent.
Vary the positive coefficients along this dependence until one
vanishes, preserving the combination, and repeat. Hence the class
admits a computable finite list preserving both existence claims by
[angular sampling and transfer](finite-angular-signatures.md).

A cycle with nonpositive width excess at every height fails (1).
The argument does not exclude long paths when such cycles are
recurrent, nor does it provide a uniform J for arbitrary pairs.

## Joint use with the drift test

Here is a version allowing unbounded paths. Use the hypotheses of
the cycle drift test except for its cycle and size assumptions.
Choose the same common g as above and divide the simple cycles into
two kinds.

* Strong cycles have width excess ≥ D_max/J.
* Neutral cycles have nonnegative width excess. Only their projections
  must lie on a common rational line modulo K. Choose w with projected
  neutral counts equal to positive integer multiples m_C of [w], as
  in that test. If no neutral cycles exist take w=0 and H=0. Otherwise
  require max l_i ≤ H (w·l) for a prescribed integer H.

Use (*) in the cycle drift test with F = (2t+2)b instead of (2t+2)s.
Then the same transfer result holds. In each path from that test
erase all simple cycles. Strong cycles number at most (s+2)J
since neutral cycles contribute nonnegatively. Keep all strong
counts as residual terms, obtaining the new bound F. On a free
periodic line bank the closed lap has total excess ≤ 0 by repeating
arbitrarily many laps and applying the section estimate. Thus every
simple cycle in its decomposition is neutral and the same lap
transfer works. All remaining arguments are unchanged.

For example, the size condition follows with H = J max_C m_C if
every neutral cycle has total length at least D_max/J. This is
a condition only on projected recurrent counts and actual cycle
lengths, without requiring each native side to be large.
