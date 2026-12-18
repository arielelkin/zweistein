# Hostile review of the fixed-site Penrose chord search

**18 December 2026. Verdict valid within the declared finite domain.**
This is a manual review of the enumeration, geometric reductions and
triple-conflict verifier in [the fixed-site chord search](../searches/penrose-chord-cloud.md).
It does not independently reproduce the 1,023 mask totals.

- A polygon meeting a tested root has every corner within its diameter of
  that root. With radius 5 for the roots and diameter at most 4, every
  such corner lies in the closed prescribed radius-9 disk. Any selected
  point inside the polygon also lies within diameter of the root by
  convexity. A root chosen in a flat edge has the same bounds.
- I checked the degenerate fan cases. Consecutive rays with positive
  determinant span strictly less than a half-turn. The stopping
  determinant against the first ray can vanish only on its opposite ray.
  The same forward ray would contradict the positive determinant against
  the preceding ray. The radial interior-segment test catches selected
  points that the open triangle tests would miss. The final ray need
  not be visible because that radial segment belongs to the boundary.
- The squared side and skip-one word determines each consecutive
  unsigned turn by the cosine rule. Strict convexity fixes the turn
  signs for each traversal. The minimized word therefore represents
  genuine congruence, including reflections. The inclusive diameter
  condition, repeated pairs, flat wedges and one-genuine-corner
  requirement all have their expected direction.
- Root reduction is sound because the code checks fivefold symmetry of
  the point labels and compares the full diameter neighborhoods under
  allowed geometric symmetries. On other masks failing at fewer roots
  still gives a necessary-condition failure. A shape absent at all the
  tested roots can be dropped from the relaxed test, which also includes
  a repeated single class.
- The triple verifier attaches an edge of every prototype to every
  possible oriented edge through the root. Both hands occur. An
  admissible polygon has such an edge at a corner or a flat incidence.
  Every prototype's diameter was fixed in the producer, so checking the
  corners lie within the root's radius-√12 list does not lose a
  placement. The verifier reconstructs complete local star lists for
  the saved choices of prototypes. Its shared-placement test quantifies
  over their direct product, rather than assuming pairwise consistency
  suffices for a joint placement.
- The decagon argument is conditional on both complete cluster regions
  being unions of whole physical tiles in the same tiling. For this
  premise their intersection is a union of whole tiles by local
  finiteness and generic interior points. The resulting centrally
  symmetric hexagon permits a periodic subdivision. A cut tile, or a
  marked site instead of a whole constituent tile, leaves the premise.

No counterexample was found to these scoped reductions. The manuscript
makes no forced recognition or plane existence claim. The audit leaves
the code's exhaustive mask counts dependent on the producer and the
three-class completeness count dependent on the same polygon enumerator.
The separate conflict verifier checks the four archived triples, which
would miss an omitted triple from the producer. No repair was required
for the reviewed claims.
