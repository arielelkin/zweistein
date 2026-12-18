# Four crossing states force a periodic hexagon

18 December 2026. **Finite obstruction. [Independent project review](../reviews/golden-hexagon-transfer-independent.md) passed.**

The [crossing golden stripes](../searches/golden-stripe-hexagons.md)
give an infinite family of local labels containing the following exact
window. Here we discard all box, support-line and right-angle assumptions.
The question is whether the same signals can instead choose arbitrary
convex hexagons, with the geometry carrying the matching rules.

## Claim and hypotheses

Use the indices −64 ≤ i,j ≤ 64 and the explicit integer solution in the
stripe construction. At each index take the eight numbers

    a_i, b_j, F(i,j), F(i+1,j), G(i,j), G(i,j+1), c(i,j), c(i+1,j+1).

They form its symbol. In the abstract hexagonal honeycomb let the six
side directions in cyclic order point toward neighbors at displacements

    (1,0), (1,1), (0,1), (−1,0), (−1,−1), (0,−1).

Suppose a rule assigns to each symbol a convex hexagon with genuine
corners, with the order of its sides specified in this frame. The same
symbol must have the same directed cyclic data at every occurrence,
but different symbols can use different starting corners and either
hand of the same prototype. Actual Euclidean orientation can vary.
Require full-edge matching and complete vertex angle sums wherever
all incident faces are present in this window. Require at most two
congruence classes.

Then some assigned hexagon tiles the plane periodically by itself.
Consequently such a substitution of poses cannot force aperiodicity.
The proof also applies to an occurrence of the window in a larger
assignment with the same deterministic rule. It does not cover a rule
using a larger context, a nontrivial collection of cells per symbol,
or a different transport solution. The earlier picture of many hexagon
shapes illustrates the source, without imposing its drawing on this
test.

## Exact necessary data

For symbol s, side k has length l(s,k). Write x(s,k) for the angle
between sides k and k+1 minus 120 degrees, with indices modulo six.
The x values sum to zero around a face. If four cells at the corners
of an index square are a at (i,j), b to its right, c diagonally above
and right, and d directly above, the two vertices give

    x(a,0) + x(b,2) + x(c,4) = 0,
    x(a,1) + x(d,5) + x(c,3) = 0.

For all shared edges, including any between boundary faces, identify
l(s,k) with the opposite l(t,k+3). This uses observed adjacencies
only. We impose no additional equality by reading a symbol's intended
signal on a side.

There are 36 symbols in this finite window. The 216 lengths become
11 equality classes. The 645 angle equations, retaining one per
ordered triple of variable indices and one per face type, have a
14-dimensional nullspace over the rationals. A rational basis also
spans the real solution space because all coefficients are integers.

## Four symbols suffice

Take the four symbols

    (1,1,0,e,0,1−e,z,z),  e in {0,1}, z in {−1,0},

in lexicographic order of (e,z). When reading one of these, it is
either the first representative of a new congruence class, if fewer
than two are known, or congruent to a previous representative. In
the latter case take all twelve side maps k → h + εk, with
h modulo six and ε = ±1. The corresponding corner index is
h + εk + (ε−1)/2. Merge matched length classes and intersect the
current angle nullspace with the six matched corner equations.
Assignments of other symbols are deliberately left free.

If either of the following tests succeeds at **any** of the 36 symbols,
every geometric realization of that branch admits a periodic alternative.
Each length equality is checked by explicit class membership and each
angle sum by testing that it vanishes on the entire current basis.

1. **Constant pose.** All three opposite length pairs agree and
   x₀+x₂+x₄ = 0. Put this same pose on the entire honeycomb.
   Both vertex equations hold since the complementary sum vanishes too.
2. **Alternating rows.** For some k the lengths at k and k+3 agree
   and x_k+x_(k+1)+x_(k+2) = 0. Renumber this k to zero. Use the given
   pose on even rows, its half-turn on odd rows. Within-row seams match
   by the length equality. Across rows the same native edge meets itself.
   The two displayed vertex equations on an even lower row give the sums
   at indices (0,2,1) and (1,2,0), and an odd lower row gives the
   complementary triples. All vanish.

In either case the
[reviewed honeycomb development](two-hexagon-global-sft-encoding.md)
applies. Equivalently, glue the prescribed polygon edges on the
honeycomb. The two vertex checks remove all cone defects. Compactness
of the periodic quotient gives a complete locally flat torus, whose
Euclidean universal cover realizes the periodic tiling. The argument
requires no convexity or closure conclusion about formal nullspace
vectors, only the actual hexagon in a putative realization.

## Exhaustion

The [replay](../searches/golden_hexagon_transfer.py) terminates each
branch at its first successful test, checking constant then alternating
rows in symbol order. Entries count terminated branches.

| Congruence representatives | Symbols assigned | Constant | Alternating rows |
|---:|---:|---:|---:|
| 1 | 2 | 5 | 4 |
| 1 | 3 | 22 | 14 |
| 2 | 3 | 10 | 12 |
| 2 | 4 | 79 | 41 |

Every branch terminates. No approximate angular or length comparison
enters the result. The arithmetic uses exact integer floors, and
Sage's rational linear algebra. The deterministic calculation completed
without a timeout or search cap in the locked Python 3.12 environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_hexagon_transfer.py
```

This rules out a specific attempt to encode the two interacting stripe
signals by hexagon poses. It supplies neither a classification of other
honeycomb rules nor any conclusion about all convex polygon pairs.
