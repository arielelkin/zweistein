# Two exact staggered junctions on one shared seam

18 December 2026.

Two convex tiles share a proper partial side. The pentagon hosts a hexagon and a pentagon at one break. The hexagon hosts a pentagon and a hexagon at the other. The exposed break angles are different and neither is a right angle. Eight exact six-face patches close a further trivalent star at each remote end. The longest of the subsequent forced-fan trials reaches nine faces. None of the saved forms supports an aperiodicity claim.

## Domain and method

Let (z=(3+4i)/5). Form the seven upper-half-plane rational unit rays with real part at most (3/5) among (i^qz^k), for (0 leq q leq 3) and (-2 leq k leq 2). Use these rays to encode genuine native angles. Exact products and half-turn counts give 870 ordered pentagon words and 3,540 ordered hexagon words. Orientation has no role in the target problem. The pose search includes both hands of each relevant native corner.

Align the central pentagon's first side along ([0,a]) and its hexagon neighbor's opposing side along ([d,d+b]), with (0<d<a<d+b). At (d), the hexagon and a pentagon flank fill the open half-plane against the pentagon host. At (a), the roles exchange. The four-face template matches each radial join along a whole side. In the six-face template, require a further native corner at each far end and both of its flanks to match whole sides. These extra constraints define this particular pilot.

Lengths and positions in the fixed angular template are rational linear expressions. QF_LRA enforces both polygon closures, all native length positivity, the radial and optional remote-cap equalities, and the staggered interval inequalities. Each side is restricted to ([1,24]), with a unit margin on each staggered segment. Exact convex separation of every six-face pair is a disjunction over fixed native side normals. The separate packing checker verifies both patch sizes with exact rational arithmetic. The solver limit is 500,000 Z3 resource units per model. The fixed random seed is 101. The run can examine up to 11,520 word draws or 72 distinct templates with both junctions present, and stops when it has saved 24 exact witnesses.

The same mechanism under all-right endpoint splits already occurs in the [swapped-arm Cairo construction](../lemmas/partial-contact-cairo-swapped-arms-periodic.md). This experiment changes both complementary angle pairs and uses a pentagon–hexagon inventory. It also requires the two hosted junctions in one actual packing, beyond the [previously separated planted Smith junctions](smith-pilot-2026-12-01.md). The earlier [two-host bridge](../searches/two-host-two-edge-bridge.md) joins disjoint flat hosts rather than using opposite banks of the same staggered interface. These are repository comparisons only.

## Initial run

| Stage | Result |
| --- | ---: |
| Ordered angle-word draws | 113 |
| Distinct templates with both central junctions | 26 |
| Six-face model tests | 61 |
| Six-face models with exact packing | 8 |
| Four-face models with exact packing | 16 |
| Shape pairs equivalent to the frozen Smith cohort or verified mixed controls | 0 |
| Equivalent records within this pilot | 3 |
| Known pentagon monohedral family | 13 |
| Exact overhang and cyclic side-cover exclusions | 5 |
| Verified repeat | 1 |
| Undecided metrics after initial preflight | 2 |

The 53 unsuccessful six-face solves are UNSAT in the stated normalized domain. The four-face fallback also failed at both remaining angular templates. The whole-patch strip attack looked for vertex-difference vectors whose exact projection width and total tile area agreed. No tested vector met the area condition. The shape-only bounded period attack found a period for the hexagon of sample 011. Its two congruent hexagons cover a fundamental parallelogram of a rank-two lattice. The exact [positive witness and patch coordinates](../certificates/staggered-seam-pilot-2026-12-18.json) bind the two-face cell to the same hexagon as the six-face patch. The [verified atlas record](../../atlas/catalog/staggered-seam.json) draws this cell. A similarity comparison against all catalogued hexagon faces found no match.

## Follow-up of 013 and 015

The two undecided metrics each have a six-face patch with two closed T-junctions and two closed trivalent vertices. To test its extension with unrestricted contacts, consider any positive unfilled angular gap strictly smaller than (pi) at a known vertex. Any tile that contributes there uses a genuine native corner because a side-interior sector needs (pi). Its apex and first ray already fix its placement for the chosen native corner and hand. A subsequent corner uses the last ray of the preceding corner. Induction therefore enumerates the complete ordered fan inside that gap. Exact separating axes admit partial side overlaps and overhangs automatically when their interiors stay disjoint. The procedure leaves flat and larger gaps unresolved.

For both seeds the first forcing gap examined for branching touches a central tile and has boundary rays ((3/5,4/5)) and ((-4/5,-3/5)). Its first twelve compatible fans fit locally. In metric 013 the full tree has 28 states, of which 25 have an unfillable proper angular gap. For metric 015 the tree has 33 states and 30 such failures. No node, fan, or addition cap was reached in either tree. No branch buries both central tiles. The [exact closure certificate](../certificates/staggered-seam-closure-2026-12-18.json) includes the poses, chosen rays and number of possible complete fans at every branch. This excludes every occurrence of the two saved six-face patches, including reflected plane placements of either patch. The argument does not classify plane tilings of either fixed pair that avoid the saved patch.

The expanded prototype period attack for both pairs allows up to 384 three-face motifs per inventory and also tries rational partial-edge motifs. The normalized-coordinate span skips the integer-grid search at each inventory. The saved-patch period recovery has no area-compatible basis. Neither bounded attack finds a period for 013 or 015. The exact failed fans explain why checking only a pair of completed remote caps is insufficient to select this mechanism for growth. Reapply the complete proper-gap and packing filter to any new returned seed before requesting high-budget growth.

## Replay

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.staggered_seam_pilot /tmp/staggered-seam-pilot.json
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.verify_staggered_seam
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.staggered_seam_closure /tmp/staggered-seam-closure.json
```
