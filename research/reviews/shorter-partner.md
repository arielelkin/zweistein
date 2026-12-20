# Independent review of the longer partner theorem

20 December 2026. **Verdict — valid.**

## Claim and hypotheses checked

I reviewed [the partner theorem](../lemmas/shorter-partner.md) for
genuine convex polygons admitting an unrestricted plane tiling with
neither singleton tileable, all A sides shorter than all B sides and
no π sum of A angles even with repetitions. It concludes that B must
be a pentagon with an angle at most 72°. In the tiling obtained by
the [reviewed patch argument](shorter-islands.md), the ratio of B
tiles to A islands has lower limit at least four. I checked the
stronger counting inequality as well.

## Attempts to invalidate the argument

* **An island corner becoming a full vertex.** Before passing to
  the limit, every noncircular A chain touching B in a clean disk
  belongs to a mixed fan. One switch gives a single outer A chain.
  Two switches with A outer on both sides give two distinct such
  chains separated by B. Each chain has one outer ray with A on
  a straight B side and one terminal ray at an A-B switch. If the
  A side on the outer ray has length a and B side length b, the
  arriving arrow puts their common endpoint distance a away. The
  other B endpoint is b−a away. Both distances have uniform positive
  lower bounds by strict length order and the finite lists. The
  switch also provides a native B corner at the chain's location.
  These contacts and the intervening whole A seams can be held fixed
  in relative coordinates during extraction. The A partners cover
  each open side in full, preventing new seams across the chain ends.
  Conversely every island corner arises from such a chain by the
  side-partner argument. Thus neither the straight B nor the native
  B corner can disappear in the limit.
* **Spurious vertices under replacement.** Each exposed edge is one
  A side on one B side. Its open segment lies in the relative
  interior of that B side, with both half-planes occupied locally,
  so it cannot carry a T. Separate island corners cannot be adjacent
  sectors because that would give a shared A segment. Every island
  sector is outer at a T by the preceding incidence. Therefore all
  full vertices are B-only, every T has B straight and there are at
  most two island sectors per T. With two such sectors at least
  one B corner intervenes. With none, the fan has at least two B
  corners since each native angle is strictly below π.
* **Counting multiplicities and boundary losses.** The side bound
  from the patch theorem and bounded A lengths give a uniform
  perimeter and diameter bound. Every island has area at least the
  fixed A area, so area packing controls the boundary band even
  without an enumeration of possible islands. In the notation of
  the theorem, Q = V + 2W up to O(R). T angles contribute π in
  native sectors and full vertices contribute 2π. Twice the B
  incidence bound gives 2nM ≥ 6F + 4U + 2V + 2W up to O(R).
  Substituting three times the angle count gives
  (6−n)M ≥ 3Q − 6I + U − V − W − O(R). Substituting the island
  incidence count gives exactly 2Q − 6I + U + W − O(R) on the
  right. The coefficient of W is positive even though these T's
  can have just one native B corner.
* **Vanishing island density.** [Uniform occurrence](../lemmas/two-type-uniform-density.md)
  forces quadratically many A copies. Each island contains boundedly
  many by its diameter and the A area. Changing anchors from A tiles
  to their islands loses at most O(R) copies. Thus I is of quadratic
  order. The inequality and Q ≥ 5I exclude n ≥ 6. The smaller
  values n = 3, 4 would supply singleton tilings. With n = 5,
  division by I gives the claimed lower limit uniformly as the
  window grows. The 72° bound is inherited directly.

## Defects, repairs and limits

No proof defect found and no repairs required. The lower limit is
a statement about aggregate counts in the constructed tiling. It
does not entail convergence of frequencies or assign four private
neighbors to every island. No computational evidence or novelty
claim is needed for this implication.
