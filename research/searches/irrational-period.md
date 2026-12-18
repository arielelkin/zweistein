# Irrational turns with a four-tile periodic alternative

18 December 2026. **[Independently reviewed](../reviews/irrational-period-hostile-2026-12-18.md).** The
[direct sweep](irrational-rotation.md) led to these three
[verified cells](../certificates/irrational-period.json). The same
construction works on a continuum of side lengths.

For each real s > 0 use the following counterclockwise hexagons.

    A = ((0,0), (−3,4), (−3−s,4), (−6−s,0), (−6−s,−3), (−4,−3))
    B = ((0,0), (−3,4), (−5−s,4), (−8−s,0), (−4−s,−3), (−4,−3))

The directions are independent of s, strictly ordered around the circle
with gaps less than π, and lengths are positive. Shoelace areas are
24+7s and 32+7s, so these are distinct convex polygons. The slant
directions involve the angle with unit phase (3+4i)/5. Its ratio to π
is irrational since otherwise twice its cosine, 6/5, would be a
rational algebraic integer.

Use the four placements in order, preserving the indicated vertex
indices under direct translation and half-turn.

    0 = A
    1 = (−3,4) − A
    2 = (1,7) + B
    3 = (−2,11) − B
    u = (9+2s,7)
    v = (2,14)

Repeat by u and v. Here ij denotes the side starting at vertex j of
placement i, both zero-based. The right side in each pair receives the
indicated additional translation. Substituting the vertices gives
oppositely directed coincident segments, exhausting all directed sides.

    00  10   0           11  34  −v
    01  24   0           12  22   u−v
    02  32  −u           14  31   0
    03  13  −u           15  25   0
    04  21  −v           20  30   0
    05  35  −v           23  33  −u

Away from boundaries the covering multiplicity is constant. Indeed
between any two generic points a path crossing sides transversely can
avoid all vertices and isolated edge intersections by local finiteness.
At each crossing the oppositely oriented pairs cancel, including
coincident sides. The mean multiplicity is one by the determinant
112+28s matching twice the sum of the areas. Thus interiors cannot
overlap and the closed locally finite union covers the plane.

The saved cells correspond respectively to s=1,2,4, scaled by 5,
under the candidate IDs rotor-1562-1733, rotor-1563-1734 and
rotor-1565-1736. The half-turn placement lists are cyclically shifted
by three vertices in the JSON. The [producer](irrational_period.py)
searches triangular lattice quotients of indices 2 through 12 in
increasing order, stopping at its first success for each pair.
In all three cases it stops at the 2 by 2 quotient. It verifies
each actual Euclidean cell via the existing independent Cartesian
congruence, determinant and all-translates overlap check. No minimality
or classification is inferred. Reproduce in the locked environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.irrational_period /tmp/rotor-period.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/rotor-period.json research/certificates/irrational-period.json
```
