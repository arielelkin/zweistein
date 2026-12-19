# Hostile review of the double-acute bank reduction

18 December 2026. **Verdict valid.** The [lemma](../lemmas/double-acute-bank-cancellation.md)
bounds necessary equations for the specified common angle word in genuine
convex pentagon tilings with arbitrary contacts and hands. I checked the
reduction to cutoff six, including transfer of periodic existence, assuming
the reviewed bank deformation and strip theorems.

* With r = √3 the vertical closure equation is r(b−e) = d−c and the
  horizontal equation is 2a = b+e+r(c+d). In particular
  a−b = (2c+d)/r, a−d = e+(c+(2−r)d)/r and a−e = (c+2d)/r.
  Substituting c < d+r e in a−c gives the stated strict bound. A
  150° corner needs another 30° in a half-fan, which is impossible.
  Thus both endpoints of an internal side must avoid 150° and the base
  is the sole possibility.
* I tried to use a reflected tile or an overhang at the join of two
  internal bases to avoid the comparison. The half-fan necessarily has a
  single 60° sector between them. The middle sector uses exactly one base
  and one leg, while each outside sector offers its leg. A shorter member
  of either comparison would terminate opposite a straight angle, so
  neither leg in the leg-leg comparison can be shorter, and in the
  base-leg comparison only the base may be shorter. This forces the
  middle tile to have strictly smaller base than the leg owner in the
  latter comparison. Ties in base size prohibit such joins entirely.
  Equality of a leg and the smaller base still uses up the large leg.
* An arbitrarily long internal string with at most one qualifying leg per
  large tile has an injection from joins into large tiles. This holds for
  every finite substring of an infinite bank. Two qualifying legs instead
  force the opposite owner to be small, even if its leg length can be
  realized by either hand. A periodic lap cannot evade these constraints
  by cutting through a tile. Count sides by their starts modulo the lap
  and repeat. Repetition forbids small tiles in the first case and forces
  equal species counts in the second. Positive lengths then give identical
  counts across banks.
* Finite banks of size one contribute one outer side, and banks of size
  two contribute two. The two outer totals always differ by at most 2A.
  In the first case at most three large and one small unmatched internal
  sides remain per bank. For alternation, writing the discrepancy as
  u(A+B)+(v−u)B with |v−u| ≤ 2 gives |u| ≤ 2 and |v| ≤ 4.
  Opposite signs leave at most four on either bank, and equal nonzero
  signs imply |u| ≤ 1 and |v| ≤ 3. Cancellation uses identical indexed
  bases. It never uses a target inequality, and positivity precludes a
  nonempty sum equalling an empty one.
* Unbounded aperiodic blocks require no further equations by bank
  deformation. Periodic transfer first uses a rank-two source and its
  periodic labels. All stabilizer equations above then apply. Positive
  closure and the finite equality and disequality tests are algebraic
  over the stated directions, with dihedral congruences removable by a
  finite test. Sampling does not require fixing the order of the lengths
  beyond the signature.

No defect or repair. No bound on actual block length, sharpness of six,
or decision for any sampled signature follows.
