# Hostile audit of the binary angle-rank bound

18 December 2026. **Pass in the claimed scope**, conditional on the
two-length incidence exclusions and the isolation setting. The one-gain,
whole-side 430-face expansion with exactly two lengths has angle rank at
most two if neither polygon has a periodic singleton tiling.

- **Compulsory ring.** The forced-link predicate is valid in positive
  source link order. The shared old radial edge runs from corner
  `j` to `j-1` on a face and from `l` to `l+1` on its successor,
  since their perimeter directions along the edge are opposite.
  A complete source link containing the two outer ends is their
  common other endpoint. The test only uses complete trivalent
  endpoints of the one-thin two-thick type, and they remain unsplit.
  The 16 marked centres cannot all stay unsplit even with the
  thin-contact condition disabled. The empty domain is at the
  first search-tree node. This is sufficient even with incomplete
  boundary links left free.
- **Local ring table.** A gained face has two consecutive native
  indices in source-link traversal, with its added side between them.
  Rotating a chord to positions 0 and 2 covers every chord of the
  five-cycle. On the triangle the indices are the second of 0, the
  only one of 1, and the first of 2. On the quadrilateral they are
  the first of 0, second of 2, and only ones of 3 and 4. Across an
  old seam from last index `t` with step `d` to first index `j`
  with step `e`, its opposite corners are `t+d` and `j-e`.
  Matching the lengths of that seam and the remaining sides at
  the outer endpoint gives exactly the tested necessary conditions.
  Allowing either thin traversal and independent choices on the
  five endpoints retains all actual rings. The masks require all
  seven angle sums for one ring, with alternatives joined by union.
- **Exclusions.** An adjacent supplementary pair is the Type 1
  condition after taking the complementary three corners. For a
  nonadjacent pair, dihedral relabeling puts the corners at c and e.
  Equal sides leaving the two corners, or equal sides entering after
  reflection, supply the Type 2 side condition. Both periodic
  constructions appear in Rao’s [Table 2 and Figure 2](https://arxiv.org/pdf/1708.00274).
- **Linear coverage.** The thick sum and split rows give kernels
  of dimensions three or four. An isolated corona extends the
  six coordinates linearly and preserves rank because it keeps
  every thick angle and the straight angle. Any true relation of
  a rank-three realization in a three-dimensional rational kernel
  vanishes on the kernel. A free last column gives a last basis
  vector with positive straight angle and earlier basis vectors
  with zero straight angle. A pivot last column forces straight
  angle zero. Degenerate and supplementary identities are
  checked directly on the basis, never inferred solely from
  equality at an integer projection.
- **Dependent split.** The sole surviving four-dimensional input
  kernel is the displayed `00101` kernel. A nontrivial thin sum
  reduces it to dimension three. If the thin sum vanishes
  identically, a failed projected ring check certifies that at
  least one of the actual ring equations is nonidentical on the
  space. The relevant multisets are the two all-thick cells and
  the five mixed triples. The code tries every length-matched
  signature of those three types. The stated pivot elimination
  gives an independent basis for the restricted kernel. A last
  pivot again forces zero straight angle. This also excludes an
  actual rank-four realization.
- **Arithmetic.** Three pivot rows have Euclidean norms at most
  five, including the straight-angle entries. Clearing free-column
  denominators divides a common pivot determinant, so each
  coefficient is a determinant, possibly reduced by a common
  factor, with magnitude at most 125. Thin substitution multiplies
  this by at most five. In the exceptional kernel the extended
  coefficients have magnitude at most eight, evaluations at most
  48, and restricted coefficients at most 768. These bounds cover
  all NumPy contractions and the sums of five projected angles in
  signed 64-bit arithmetic. Extra coincidences in an integer
  projection may add allowable placements and cannot delete
  a true placement. The independent set-based propagation checks
  the same projected vectors.

The [subsequent integer replay](penrose_vertex_binary_rank_exact.md)
reproduced this result independently using arbitrary integers and
rational kernels. The original implementation and the replay commands
below use NumPy and provide differential reconnaissance under the
research protocol.

The original replay reproduced all documented per-pair counts,
including 360, 284 and 36 final projection failures in the three
thick words. The independent inventory reconstruction agreed on
the geometric board, all twelve binary splits, isolated coronas,
and signature sets. The audit script shares the projection and
ring filters. It runs the independent set-based propagation on
each retained vector and optionally checks the inventories.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_rank.py 00001 --inventories
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_rank.py 00011 --inventories
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_rank.py 00101 --inventories
```

The two-length incidence exclusions retain their CP-SAT trust
dependency. The rank bound gives no lower-rank exclusion by itself.
