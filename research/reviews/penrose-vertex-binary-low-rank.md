# Hostile audit of the binary low-rank search

> The example with straight coordinate 87 below is superseded by the
> [independent correction](penrose-binary-pure.md).

18 December 2026. **Valid cover and necessary tests, unresolved global
exhaustion.** The [search](../searches/penrose-vertex-binary-low-rank.md)
inherits the [rank review](penrose-vertex-binary-rank.md) hypotheses,
including the 430-face whole-side expansion, one gain per face, two
lengths, periodic singleton exclusions and the conditional incidence
reductions. This audit covers the recursive and NumPy fast paths,
the integer ring filter and the isolated-vector metric test. It does
not certify later extensions or the entire binary family.

## Attempts to lose a valid angle tuple

* The symmetry acts on corner slots. Reversal sends outgoing edge i to
  the edge preceding the image corner. The independent audit enumerates
  all 120 permutations and retains edge-label preserving cycle maps. It
  checks coverage of the original rational thick subspaces by comparing
  canonical row spaces, and recovers the canonical thin coronas. A thick
  map need not fix a thin corona because all its images occur before
  thin canonicalization. Transforming the isolated corona does not
  constrain the unrelated split witness.
* The four-dimensional exceptional kernel causes no extra assumption.
  Extension keeps all original coordinates, hence is injective.
  A nonzero thin-sum evaluation or later event cuts dimension by one.
  Each nonpivot row retains its own nonzero coefficient in basis
  coordinates. Primitive rescaling preserves that property. Pivoting
  only at the last slot kills the straight coordinate. This also covers
  a thin sum identically zero in dimension four. Identity exclusions
  persist in every subspace. The normalized line test intersects strict
  open intervals, so even a singleton feasible only on an endpoint
  cannot correspond to genuine pentagons.
* In a projection with radix 7M+1 each region evaluation has signed
  digits strictly smaller in magnitude than the radix, even with repeated
  indices. If it vanishes, reduction modulo the radix and division
  successively force every digit to vanish. Taking a primitive multiple
  changes no equality. A missing mixed identity requires one of the
  enumerated cuts, and a failed generic ring requires a cut among its
  three types. A ring success still explores every other signature cut.
  Duplicate branches can waste time but cannot lose a witness.
  Propagation uses only region sums from the reviewed small-link
  inventory and length labels. Out-of-range projected angles are allowed
  **only as identity encodings**. Testing their metric as actual angles
  would be unsound.
* For fast lines both candidate directions result from the same
  elimination. A nonidentity mixed relation with zero slope cannot
  vanish. Every other relation gives its unique candidate up to scale
  by the displayed determinant. Testing the other group covers the
  intersection even when that group already has an identity. A failed
  identity exclusion remains failed at every point. The bounds 625,
  3500 and 4,375,000 follow by triangle inequalities before cancellation.
  The stated final 98·4,375,000² bound suffices including the sign
  correction. The optional fixed-width path is computational
  reconnaissance under protocol §10. Earlier shards using the NumPy
  ring test also require integer replay for a substantive exclusion.
* For the new Python integer ring, each byte-aligned field has a guard
  G strictly above 14 times the entry bound M. With k selected angles
  the biased sum lies between 0 and 2(k+2)M, target (k+2)M.
  Adding G minus the target or subtracting the sum from G plus the
  target gives values in [0,2G) without inter-field carry or borrow.
  Both guard bits survive exactly at equality. The geometric recursion
  is the earlier reviewed ring test. A separate [integer replay](penrose_vertex_binary_rank_exact.md)
  replaces the older rank-three NumPy search.

## Metrics, scope and defects

With the straight coordinate fixed, rank ten in the ten angle columns
forces a unique point. Every generating generic space lies in all its
projected signature equations and both sum equations. Thus a rank-ten
survivor cannot have arisen generically. A lower rank alone would not
justify assigning the projected metric. For early metric checks the
exact flag requires an actual isolated branch, with a generic collision
overriding it within the shard. Across shards the generic occurrence
must pass its own tests.

Exterior turns from side i−1 to i use angle i. Transport by roots of
unity therefore gives the stated two complex closure equations. A zero
coefficient with nonzero constant is impossible and two zero terms
leave the ratio free. Otherwise simultaneous closure requires a real
common positive ratio distinct from one. Equality and conjugation are
field tests and the specified embedding determines the sign. Congruent
species under rotation or reflection violate the problem definition.

For matching words, two agreeing angles at the ends of a corresponding
edge suffice for congruence. Align that edge and its inward normal.
The adjacent sides are then determined by the two angles and lengths.
The remaining vertex must lie on two known circles. The centers are
distinct and strict convexity places the vertex on the side of their
chord opposite the aligned edge. At most one intersection lies there.
This argument applies only when lengths correspond throughout the
word, and when both equalities hold throughout the tested space.
This additional observation needs a fresh review.

The [audit script](penrose_vertex_binary_low_rank.py) checks all orbit
inventories, compares fast and recursive tagged outputs on strided
samples of each kernel, checks log intervals and final survivor counts,
and tests distinct retained vectors. It shares the reviewed inventories.
For fixed points it independently reduces the antisymmetric cross sum
A conjugate(B) − conjugate(A) B modulo the cyclotomic polynomial after
rotating side four to direction one. A nonzero remainder excludes any
real ratio. It handles full congruence separately. For free families it
checks endpoint agreement on a particular solution and each normalized
null direction. It prints open cases beyond these tests. A printed open
case need not survive stronger tests.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_low_rank.py --live
```

Pinned environment, no random seed or time limit. Omit --live to reject
in-progress logs and add --complete to require full interval coverage.
The live audit reproduced all twelve root totals and the sampled outputs.
In particular the two equal-word 00011 survivors with thick angles
(5,10,4,9,8) and straight angle 12 have congruent species under identity
or reversal. Some 00001 equal-word families pass the endpoint check,
including (30,114,58,58,1,30,−56,114,58,115,87). Their projected
coordinates are not physical angles.

No mathematical loss found in the covered branching or metric logic.
The checkpoint logs alone do not authenticate the ordering, flags or
implementation used to produce them. In particular full-corona and
reduced runs must use separate directories. Inline rejection counters
omit the rejected vectors. A completed interval union is therefore
insufficient to certify a full exclusion without rerunning the actual
generation and filtering. Use a clean directory, integer ring and
non-NumPy enumeration for proof-relevant replay.

The revised scalar mixed_events test is valid. For the straight-zero
direction and positive-straight origin, a group containing an identity
places no restriction. Otherwise its allowed line parameters are exactly
−a/b for the nonzero slopes, encoded by coprime pairs with b positive.
The loop intersects the finite sets, including the empty set, and
returns None only when both groups are unrestricted. Thus b times the
origin minus a times the direction has positive straight coordinate
and satisfies both groups. The strict bounds and singleton tests then
apply directly. The endpoint_congruence implementation tests the two
possible alignments on every nullspace row, as required.
