# Hostile review of the opposite-cut contact filter

18 December 2026. **Verdict valid** for [the geometric filter and star counts](../lemmas/opposite-cut-mixed-contact-filter.md). **Invalid** for the first draft's claimed intersection at input 1 below. The error concerns the example, independent of the proof.

## Geometry

I checked that a trivalent whole-edge limit suffices without assuming length separation. At each full vertex at most one right corner occurs, and the count of six incidences and two right corners per tile gives a boundary-sized error in the count of vertices missing a right corner. Packing gives the required arbitrarily large clean disks. A corner's counterclockwise outgoing ray has the polygon to the left, so its clockwise neighbor supplies the incoming side. Exterior angles are strictly acute at the other two corners, making the reciprocal-tangent test exact.

The two far endpoint labels have reversed order and the incident indices change with the hands. Each pruning round requires just one more graph layer. A deep survivor is necessary independently of any simultaneous distant extension. For surviving stars with no mixed contact the [axis-swap proof](../lemmas/opposite-cut-axis-swap.md) applies because after obtaining same-role contacts it uses only within-role equalities. Its [finite audit](opposite-cut-axis-swap.md) is a dependency. The conclusion is conditional on tilability and does not infer a plane tiling from nonempty local support.

## Replay

The [independent checker](opposite-cut-mixed-contact-filter.py) uses the 24 ordered native triples of neighboring vertices, enumerating all 24³ ordered choices at a star without reduction. It tests lengths from integer coordinates and angle sum by multiplication of dot-plus-imaginary-cross factors. Each angle is in (0,π), so positive real product identifies exactly one full turn. It tests opposite endpoints by pairing reversed lists of directed native edges. No solver, seed or timeout. All domains below completed in the locked arisearch environment. Use the same arguments after the producer path to reproduce its counts.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-mixed-contact-filter.py 10 20 2 3 5 4 13 21 5 4 2 3
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-mixed-contact-filter.py 8 9 3 4 3 4 10 11 3 4 5 6
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-mixed-contact-filter.py 9 20 2 2 4 3 11 21 4 3 2 2
```

1. The original first example gives (24,0) as claimed, but the only slant squared lengths are 13 and 41. The axial and slant pools are disjoint. I notified the author.
2. The second gives shared squared length 25 and (528,360) then (264,96), matching the producer. This happens to include a centrally symmetric prototile.
3. A replacement control I supplied gives shared squared length 25 and (30,6) then (24,0), independently reproduced by the producer. Six initially mixed stars disappear. This demonstrates the value of support pruning without asserting global tileability.

The original producer CLI used Fraction correctly. I flagged an integer API risk of floating division, and the revision converts the callable inputs to Fraction before computing tangents. All three comparisons above use exact rational inputs.

## Corrected example and new plane tiling

**Final verdict valid** on the revised proof, three producer controls and the [overlapping-lengths certificate](../certificates/opposite-cut-overlapping-lengths.json). The author now calls the disjoint case a control and supplies a distinct overlapping case. Independent replays in the locked environment completed without a solver or timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-mixed-contact-filter.py 8 9 3 4 5 6 10 11 3 4 5 6
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.opposite-cut-overlapping-lengths
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-overlapping-lengths.py
```

The corrected input has shared squared length 25. The independent enumeration gives (72,24) then (48,0). The producer reconstructed all four placements and passed ten unordered pair tests including the four self-pairs. I checked the retained [verifier](../discovery/smith_period.py): congruence uses every squared distance under cyclic or reversed indexing, lattice-coordinate bounds use exact rational inverses, and flooring the strict lower difference then adding one and excluding the ceiling of the upper difference covers exactly the possible integer shifts in each open projection. Only a tile compared to itself skips the zero shift. The [strict separating-axis test](../discovery/verify.py) allows boundary contacts and uses all normals of both convex polygons. Total area equals absolute determinant.

The [independent four-placement checker](opposite-cut-overlapping-lengths.py) uses a different argument. It binds the two integer prototype coordinate lists and checks the four originals or half-turns by translations. On the period torus, points are identified by their two inverse-basis numerators modulo 280. The 24 directed edges cancel in twelve reverse pairs using actual edge vectors and these start-point classes. Thus in the lifted plane the sum of polygon indicators is constant off boundaries, since a generic segment crosses finitely many edges and the two directed contributions cancel at each crossing. Its mean is the sum of the four areas divided by the covolume, exactly one. Closedness and local finiteness give coverage everywhere and exclude interior overlap. This confirms the tiling independently of the lattice-overlap implementation.

No atlas similarity-search count or priority claim is certified by this review. The certificate establishes periodicity for this pair only.
