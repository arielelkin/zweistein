# Half-phase crossing flux still forces a singleton hexagon carrier

18 December 2026. **Exact finite obstruction. Independent review requested.**

Test the full coupled stripe flux with a different choice of its
bounded flows. Keep the two binary mechanical words and the diagonal
carry from the [crossing golden stripes](golden-stripe-hexagons.md).
Replace the original h by frac(−α i y_j+1/2), where y_j=frac(jα).
Its finite differences modulo one are unchanged by this shift, so
the formulas for F,G are still integral and obey the same divergence.
The same estimates using 0≤h<1 give the original flow bounds.
In the integer formulas this replaces k with
floor(α i(j+p_j)+1/2), equivalently floor((p(2i(j+p_j))+1)/2).
This gives a full-plane solution of the symbolic transport equations.
The attempt below concerns transfer of the labels to polygon poses.

The exact diagonal edges out of (0,−1) and (0,0) join these symbols,
in the order (a,b,Fwest,Feast,Gsouth,Gnorth,cin,cout).

    (0,1,2,1,1,1,−1,0) → (1,0,1,2,1,0,0,−1)
    (0,0,2,1,1,1, 0,0) → (1,1,1,1,0,1,0, 0)

The first edge's sequence of incoming/outgoing carry pairs
cannot accompany the second edge's stripe sequence, by the
carry equation at the first face. Thus the joint graph is a
proper subset of the product of its stripe and carry projections.

On all (i,j) with −32≤i,j≤32 prescribe one directed cyclic pose of
a convex hexagon for each distinct symbol, using at most two
congruence classes. Require native honeycomb full-edge length
matches and all complete vertex angle sums. Use only those
geometric equalities, so the test applies even if the new
outlines abandon the cut-box metric entirely. The existing
[transfer gate](../lemmas/golden-hexagon-transfer.md) describes the
two singleton tests, the four rooted symbols, and the complete
congruence branches, including all reflected maps. The present
[replay](golden_half_phase_transfer.py) supplies the alternative
source table to that exact rational brancher. There are 35
symbols, 563 angle equations, 11 length classes and angle
kernel dimension 14. The complete branch counts are

| Representatives | Symbols assigned | Constant | Alternating rows |
|---:|---:|---:|---:|
| 1 | 2 | 5 | 4 |
| 1 | 3 | 22 | 14 |
| 2 | 3 | 10 | 12 |
| 2 | 4 | 79 | 41 |

Every branch forces a periodic tiling using one of its hexagons,
conditional on geometric realization. The root symbol test
leaves other source symbols free, so it only uses necessary
conditions. The radius-29 window contains all four roots but
insufficient equalities for this particular brancher to close.
No claim of a minimal obstruction radius is made.

The search is deterministic with no resource cap and uses Python
3.12 and Sage rational linear algebra in the locked environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_half_phase_transfer.py
```

This gate reaches singleton alternatives before trying to grow
a two-outline patch. It leaves open using more than one pose per
symbol, replacing multiple cells with a differently partitioned
macro, or changing the transport itself. No distinct polygon
plane tiling is established by this conditional test.
