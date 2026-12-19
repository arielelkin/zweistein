# Integer replay of the rank-three exclusion

18 December 2026. **Completed replay**, pending independent review of
the new implementation. The scope, external dependencies and hypotheses
are exactly those in [the earlier review](penrose-vertex-binary-rank.md),
including the compulsory ring and the two-length incidence results.
The new [verifier](penrose_vertex_binary_rank_exact.py) replaces both
array arithmetic paths with Python integers. It imports the existing
modules, which import NumPy, but never calls their NumPy routines.
It shares the already reviewed split kernels, exclusion predicate,
isolated corona and link inventory and final propagation.

* In dimension three group coronas by the five total thick corner
  multiplicities. The thin sum is equivalent to that multiplicity
  vector dotted with the thick angles being seven straight angles.
  This linear functional has absolute value at most (15+7)125 on
  each basis row. Extended entries have absolute value at most 625.
  Thus all thin exclusion tests have magnitude at most 1875 there.
  Each evaluation vanishes on projection by powers of 10000 exactly
  when it vanishes on every row, by successive reduction modulo 10000.
  This permits first projecting and then testing these conditions.
* The four-dimensional branch checks the thin sum on the basis.
  When it is identical, the full projected ring fails and all
  relevant nonconstant ring equations are tried. Otherwise restrict
  to the thin sum itself. The first nonzero cut multiplies each
  remaining basis vector before eliminating its pivot coefficient.
  The resulting three vectors are independent by their nonpivot
  coefficients. The bound checked in project covers each region
  evaluation including repeated slots. A pure straight-angle cut
  would force a degenerate point and can be dropped.
* Independently enumerate the 100 ordered gained face pairs, matching
  chord lengths. With that pair fixed, choose the remaining triangular
  face and the other two quadrilateral faces independently. For a face
  starting at k with step d and gain g, edge j has index k+dj for
  forward reading and k+dj−1 for reverse. The incident old seams
  are edges −1 and g, with remote indices k−d and k+(g+1)d.
  Their free sides are −2 and g+1. At each seam require matching
  length and a thin corner with both free lengths and the remaining
  angle. The triangle takes the last corner of the first gained face
  and first corner of the second, the quadrilateral takes the other
  two. Each projection occupies its own byte with value zero or one.
  Bytewise AND and OR impose conjunction and alternatives. No carries
  or fixed-width limits enter this calculation.

Replay in the pinned environment, no seed or time limit, assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_rank_exact.py
```

All twelve before/after counts agree with the
[rank table](../searches/penrose-vertex-binary-rank.md). The 360,
284 and 36 cases passing the ring all lost support. This check is
restricted to the stated board and rank. It asserts no lower-rank result.
