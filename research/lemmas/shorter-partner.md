# The longer sides must belong to a pentagon

20 December 2026. [Independent review](../reviews/shorter-partner.md) passed. An extension of
[convex patches of the smaller shape](shorter-islands.md).

**Theorem.** Suppose A and B are genuine convex polygons, neither
tiling alone, which tile the plane under the unrestricted convention.
If every side of A is shorter than every side of B and no nonempty
list of angles of A sums to π (repetitions allowed), then **B is a
pentagon with an angle at most 72°**. The number of sides of A is
unrestricted. In the tiling of the preceding lemma there are at
least four copies of B per convex A component in the limiting
count, with the more precise estimate below.

## Proof

Use the tiling constructed in [the patch argument](shorter-islands.md)
and replace each component by its convex polygon. Call these polygons
islands. They have at least five sides each and uniformly bounded
perimeter, hence uniformly bounded diameter. Their areas are bounded
below by the area of A. The 72° bound was proved there.

Every island corner lies strictly inside a B side. To see this, work
first at a group of consecutive A sectors with B neighbors in the
good disks of that proof. A mixed fan has one switch or two switches
with A on both ends. In either case every group of A sectors touches
one outer ray of the fan. Its A side on that ray shares its far
endpoint with the B side straight through the vertex, by the incoming
arrow. The vertex is thus interior to that B side, at a distance
from its ends bounded below by the smaller of the minimum A length
and the minimum B length minus the maximum A length. The entire
group of A sectors and its two terminal B side contacts persist in
the limit as proved there. Consequently this incidence persists for
each island corner. Each such fan also has at least one native B
corner. For example, at the other end of the A group its last side
starts together with a B side. This too persists.

In particular no full vertex has an island corner. Each T has B
straight and has either zero, one or two island corners. Indeed
there cannot be consecutive island sectors in the native fan, as
that would give a shared segment. The surviving group incidence
just proved puts each island corner at an outer ray. The interiors
of the island sides cannot carry a T since they are single A sides
contained in B sides.

In a square of side R count islands I and B tiles M by centroid.
Let Q be the sum of the numbers of sides of these I islands.
Write F for the number of full vertices and let U,V,W count T's
with zero, one, two island corners respectively. Denote the number
of sides of B by n. All equations below allow O(R) error by packing.

* Counting island corners gives Q = V + 2W.
* Total native angle in units of π gives
  2F + U + V + W = Q − 2I + (n−2)M.
* Counting B corners gives nM ≥ 3F + 2U + V + W.
  Indeed every full vertex is B-only, a pure T needs at least two
  corners and a mixed T has at least one B corner.

Eliminating F and V yields

    (6−n) M ≥ 2Q − 6I + U + W − O(R)
            ≥ 4I + U + W − O(R).

By [uniform presence](two-type-uniform-density.md) the A tiles have
positive lower density. Each island contains a bounded number by
area and diameter, so I has order R². Thus n<6. Triangles and
quadrilaterals tile alone, leaving n=5. This proves the theorem.
