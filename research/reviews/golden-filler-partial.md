# Review and construction for the acute golden heptagons

18 December 2026. **Verdict on [partial contacts](../lemmas/golden-filler-partial.md) — valid.**
The hypotheses are a regular unit pentagon and a convex heptagon with
angles 2,3,4⁵ in any order in units of 36°, both hands and unrestricted
contacts permitted. Plane tilability implies existence of a tiling with
a nonzero translation. I checked the dependencies on the parity and
whole-edge arguments. The two exceptional metrics actually admit the
lattice cells constructed below. Both six-face realizations subsequently
[passed independent review](golden-filler-realization.md).

## Attempted failures of the reduction

* A flat encounter at a native P corner with no cost was a potential
  loophole in the far-end 334 arguments. Such an F23 needs a P host,
  hence the adjacent PP contact would extend only partway along the
  opposite P side. The two equal-length P sides would necessarily
  stagger and the opposite P must host the other division on that same
  PP side. This cannot occur when that P has a native cost or has
  already hosted a division on a different side. At the far end of
  a stagger's short PQ portion the adjacent PP side is different.
  At the far end of the other tip side the same observation holds.
  The two native P sectors and one 4 are therefore forced. No second
  division can occur inside an existing interval with fixed neighbors
  by convexity. A further division along a Q host's unit portion would
  charge that P again. Two flat sectors cannot accompany a native
  corner. These checks cover switches and the possibility of removing
  a unit at each end of one Q side.
* The equality stars force the tip choices DD, VV, EV/VE, WN/NW.
  In particular at a flat Q the native P pays once, the Q tip supplies
  a full PQ side and the host supplies a separate unit portion.
  This accounts for one removed interval per g, giving coefficient 2,
  not 3, in the charge. At 244 the two outer 4 sectors meet one
  another as well as the tip, requiring C-C and two C-D matches.
  Counting half-edges gives four C for two D. Allowing either
  endpoint order for a residual match is a safe relaxation, even
  when distinct matches cannot be realized simultaneously.
* In the parity count equality fails only on O(R) objects by the
  integer slack. Fixed-radius exclusions cost O(R) by area, without
  any lower bound on lengths of contacts. The costs sum to
  q+2z+f+g up to this error. Even omission is covered, since
  f+g+2z is bounded by the tip count up to boundary error, and
  p+q is quadratic. The argument for at most five unit sides in
  the whole-edge lemma uses only closure, so applies here.

## Finite coverage and limit

I inspected and reran [the search](../searches/filler_probe.py) with
assertions in the pinned arisearch environment.

```
mise exec -- conda run --no-capture-output -n arisearch python research/searches/filler_probe.py
```

The pattern, group, sample and exception counts reproduced respectively
(229,12,29,0), (587,35,109,1), (546,36,137,1).
No randomization, solver cutoff or incomplete case occurred.
This is source audit plus replay, not an independent implementation.

Reversal exchanges missing exponents j and 7−j. At each retained unit
set the remaining two or three columns have rank two unless just two
are opposite, in which case the code also allows a line. Exact
consistency and nullity tests suffice. The sorted cuts include zero
as a comparison length and all offsets −2 through 2, accounting for
every positive residual, unit, strict short test and residual equality.
The affine root expression uses both signs of each integer offset.
The positive quadratic embedding is asserted. The preliminary unit
filter leaves unspecified QQ sides unrestricted. Pruning never needs
a positive frequency lower bound for individual patterns. Every
eliminated occurrence either has a bounded-distance eliminated mate
or contributes at least one unit of a common-sign charge balanced
only by O(R) errors. Iterations are finite for each fixed metric.
Both non-DD exceptions have their exact singleton pattern asserted.

The limit is only needed after subdivisions disappear or all positions
are fixed. In either case normalized adjacency balls have finitely many
poses and bounded disk coverage follows by area and a transverse path.
At both ends of each PP side the same Q continues across the endpoint
on its bank. The short and long bank arcs in the exceptions have two
and four intervals, leaving zero or two singles between doubles.
An infinite run on one bank would force a single Q along the entire
opposite bank. Consequently runs have length two. Equal forward
advance is unnecessary, since the four step directions have strictly
positive axial projection. The common period and matched cut pentagons
justify strip repetition. The constructions below also bypass the
exceptional limit entirely. No repair is required. Sparse defects in
arbitrary admitted tilings remain unclassified.

## Exact six-face cells for both exceptions

Use w = exp(iπ/5), r = 2(w+w⁻¹)−1 = √5 and j = 2 or 3.
Let a₀ = 0. Add vectors with directions w to powers 0 through 7
omitting j, with lengths in order

    (L, 1, (3−r)/2, 1, 1, 1, 1),     L = r for j=2 and 2 for j=3.

Write Q for a₀ through a₆. Closure is checked exactly. The positive
lengths and strictly increasing directions making one full turn with
gaps below π give a strictly convex polygon. Set h = a₁−1.
Let Pᵢ be the external regular pentagon on the directed segment
aᵢ to aᵢ₊₁ (indices cyclic), replacing the starting point by h for
i=0. The remaining sides turn clockwise by 72° each. Write cᵢ for
its center. Take the six representatives and two periods

    Q, h−Q, P₀, P₁, P₃, P₆
    t = a₂+a₃−h,      u = c₃+c₄−h.

The [exact check](golden-filler-cells.py) works in the tenth cyclotomic
field. It traverses all polygons counterclockwise, splitting the first
edge of Q at h and the rotated copy correspondingly. Each of the 36
directed segments is counted by start modulo the period lattice and
actual displacement. For reduction the two rational coordinate columns
B of the periods in the field basis have a rational left inverse
(BᵀB)⁻¹Bᵀ. Subtracting the periods with coefficients the floors of
the two projected components gives identical representatives exactly
for lattice-equivalent starts. The script checks reversed segments
with equal multiplicities and the sum of polygon areas equal to
det(t,u), using conjugation for determinants. The latter is positive,
so the periods are independent in the plane.

In the resulting locally finite periodic family the number of covering
interiors off the edges is constant. Along a generic transverse path
every entrance cancels an exit by the segment checks. Its average is
one by area in the period cell. Hence interiors are disjoint, and the
union of closed tiles covers by local finiteness. This proves existence
for each metric independently of the reduction.

```
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/golden-filler-cells.py > research/certificates/golden-filler-cells.json
```

[Drawing geometry](../certificates/golden-filler-cells.json) uses IDs
`golden-filler-2` and `golden-filler-3`. Floating conversion is solely
for rendering. During catalog screening I compared records in
`atlas/catalog/*.json` with face sizes {5,7} and equilateral pentagons
(side spread below 0.00001). All nine had different heptagon length
multisets normalized to pentagon side one. This is a numerical catalog
cross-check on native vertex lists, excluding neither differently
subdivided drawings nor equivalences by recomposition. The two new
metrics differ by their longest side.
