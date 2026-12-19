# Independent review of mixed walks

18 December 2026. **Verdict valid.** Reviewed the [mixed-walk lemma](../lemmas/zero-perimeter-mixed.md)
for d ≥ 5, assuming a plane tiling and excluding both singleton tilings.
The uniform mixed-block lower bound survives without visibility. The mixed-walk
count requires visibility as stated.

* The [area pencil](../lemmas/periodic-area-pencil.md) uses exactly the same W,
  so a strip anywhere, including in an unrelated limit tiling, contradicts
  d ≥ 5 by the [strip theorem](../lemmas/unrestricted-one-to-two-periods.md).
  Parallel boundary lines cut out a strip of whole tiles, with the boundary
  included by local finiteness. Compactness for varying labeled isometries
  suffices, even if labels are forgotten in the limit.
* I tried to defeat the extraction by very long blocks, rays, coincident lines
  and ends outside the counting square. Uniform failure supplies ratios tending
  to zero with R tending to infinity. For each fixed j choose a sufficiently
  late square, so the collar and endpoint disks leave positive area. A block
  meeting the fixed inner disk with neither endpoint in the large open disk
  covers its whole chord by connectedness along its line. For each fixed point
  on a limiting line take projections onto the approximants. Those projections
  eventually belong to the chords. A tile boundary through each projection
  persists by local compactness, since the incident tiles have bounded diameter.
  The same subsequence of tilings works for all three lines. A transverse
  limiting intersection is stable at bounded distance and would lie strictly
  inside two distinct approximating blocks. This contradicts the native
  partition even at a junction. Coincidence of all three limits violates
  the two component bounds on a unit normal. No preservation of a mixed
  contact or block partition in the limit is used.
* Relative density is uniform over all tilings by the same compactness argument
  applied to singleton exclusion. An open transverse path in the enlarged disk
  can avoid the finitely many vertices even for tangential disk contacts.
  Distinct blocks reaching a collar use distinct native sides there,
  giving the linear loss independently of incidence counts on long blocks.
* The [zero-perimeter lemma](../lemmas/zero-perimeter.md) controls exceptional
  **walk** incidences. No exceptional block incidence bound is needed. A change
  in species in cyclic order produces a gap, even if that block vertex occurs
  repeatedly on one walk. Uniformly positive tile turns bound the number of
  gaps per retained walk. Reflections preserve adjacency and unsigned turns.
  In the pentagon case a mixed walk needs a common line. Both ranks must then
  be two by the dimension of their sum. Killing that line while staying
  nonzero on B kills two adjacent evaluations and leaves at least four others.

No defects or repairs. Remaining uncertainty concerns applications to hidden
slots and the unrestricted bound on d, outside this claim.
