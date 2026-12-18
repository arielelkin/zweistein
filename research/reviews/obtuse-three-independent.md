# Independent audit of the three-length reduction

18 December 2026. **Verdict valid** for the [specified 965 palettes and the sharp family](../lemmas/obtuse-three.md). No claim of realizability for every formal quotient.

## Scope and attacks

I checked the assumptions of strict convexity, strict obtuseness, both hands, exactly three numerical lengths and no placement constraints. A local finiteness argument works even for polygons with no prescribed contact types. Tiles meeting a compact set lie in its fixed-diameter enlargement and each has area bounded below. At a corner, two sectors sum to less than a full turn and four exceed one. A side interior there would leave a half-turn, impossible for the remaining strictly obtuse corners. This also excludes partial overlaps of sides with different endpoint sets. In square counts the bounded-width strip has area of order the side length. Summing degrees and angles gives equal leading species counts. Neither species can be dropped, and the face graph is connected by avoiding its locally finite vertex set. These deductions justify demanding all native indices and a mixed seam.

I checked the length-domain boundary against the independent restricted-growth enumeration. The products count *mixed* crowns, with both hands counted even at a symmetric neighboring edge. Any tiling supplies both factors. The exact record totals 1,239 shared palettes, 1,005 with positive product, and 965 included. The five multiplicity counts total 844. Independent link checks and full producer replay returned 2,183 records on 439 palettes, 1,638,727 nodes and no pending cases. The link permutation is a local check, but paired opposite orientations and trivalent full-angle links give a compact oriented flat surface. Its complete simply connected flat cover is Euclidean, and a free orientation-preserving deck group consists of translations. The conclusion therefore concerns actual plane tilings whenever a metric in the indicated angle space exists.

I attempted to break the branching by repeated corners, omitted signed stars, residual ties and previous witnesses. For a fixed tiling choose a native frame on every tile, also on symmetric tiles. The bit for a star contributes every one of its sector transitions. Using sets in the endpoint obligations only weakens them in case of multiplicity. For a selected bit every newly required opposite mask either already has a selected bit or remains an obligation. Deleting a candidate bit after its child does not lose a tiling taking it. Erasing a whole equation when its reduced row fails is valid by strict box bounds. The implied mask carried by star selection can miss an implication but cannot assert a false one. At the handoff the remaining support still contains the tiling's stars and the space still contains its angles. Every angular child removes one dimension. Proportional reduced equations have exactly the same solutions inside the current space. Failure of an implied support by crowns, odd cycle or frequency balance does restart the nonzero branches. Exclusion by full-space closure needs no such restart. Seams counted at opposite ends of a three-record window give the same data after reversing the description, with an error bounded by the strip count. No lower bound on the frequency of each crown was used. Solver failures enter the pending list unless another exclusion applies.

## Additional closure rules checked

* In the palindrome case the six retained edge lengths and their five intervening turns agree under reversal. The endpoints are distinct and the closing chord matches its reverse after reflection. This forces equal endpoint angles.
* For 00121 I recomputed the headings of sides 2 and 4 as 270°−α₁/2−α₂ and 90°+α₁/2+α₀. The latter minus the former is 360°−α₃−α₄, between 0° and 180°. The sum has the asserted mean heading. The sine signs for d and d−f coincide or one is zero in all four tests. Closure forces both zero.
* For 0202222 the equal-side set is the regular hexagon of directions missing 60°. The other pair has mean v−90° in (0°,30°). Reversing the word about the midpoint of side 1 gives exactly the reflected test.
* For 0011122 projection onto 120° annihilates the final equal pair and adds the middle three with total coefficient 1. The first pair contributes −2 cos(θ/2) sin(30°−H). The lower bounds exceed the respective upper bounds since 2 cos²15°=1+√3/2>√3 and 2 cos15°>2−cos30°.
* The two records at positions 4 and 5 in the odd-cycle test do force native corner 5 on each of three distinct B tiles. All three seams join opposite color classes under the checked conditions. This rejects only that crown support.

## Sharp family

The [independent calculation](obtuse_three_family.py) uses the recorded exact lengths and a quadratic polynomial quotient over the real sextic field. It recovers d directly from A closure, tests both polygons by signed distances, and checks a different implicit system. Its variables are the phases of b,d and the two free lengths. The four-by-four differential is nonsingular, and the A minor on the length columns is nonsingular, agreeing with the determinant formulation by elimination. The independent oriented-corner enumeration gives exactly eight crowns before reciprocal pruning. It checks all four unsigned lists, unique crossing at every side, connectivity, a self-transition at side 1 and the sixteen-face quotient against the exact eight triples. I also checked the eight formal products from the angle formulas. All unused choices stay excluded on a common neighborhood by finiteness. Distinct lengths in fixed order anchor both native frames, since neither length word has a label-preserving nontrivial symmetry. The self-transition is a fixed-point-free pairing also modulo any translation lattice, since paired tiles differ by a half-turn. The connected reversible graph makes all eight multiplicities equal. An alignment of one matching state propagates across every finite face path. This proves both the minimum and uniqueness, including tilings not assumed periodic.

## Reproducibility and residual risk

With assertions enabled in the locked environment I ran

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_run.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_sextic.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_family.py
```

All completed. No randomization, numerical metric decisions or timeout. An earlier slow relative-field implementation of the last check was interrupted and discarded in favor of polynomial quotients. The domain, quotient combinatorics and sharp example have independent calculations. Angular coverage relies on code audit and exact replay of the producer, not a separately implemented descent. I found no defect requiring a repair. This verdict does not cover subsequent extensions to the deferred palettes.
