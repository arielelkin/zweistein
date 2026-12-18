# Opposite rectangle cuts with separated edge lengths

**18 December 2026. Finite classification. [Independent review](../reviews/opposite-cut-independent.md) passed.**

## Theorem

Let each of two hexagons be obtained by cutting the southwest and
northeast corners off a rectangle. In its own coordinates the vertices
in cyclic order are

    (u,0), (W,0), (W,H−t), (W−s,H), (0,H), (0,v),

with 0 < u,s < W and 0 < v,t < H. Require u ≠ s and v ≠ t on
each hexagon. Pool the lengths of left and right sides across both
hexagons, pool the lengths of top and bottom sides, and pool the
lengths of the slanted sides. Assume the three pools are pairwise
disjoint. One may choose which box axis is horizontal for each
hexagon before applying the test.

If these shapes admit any plane tiling under the unrestricted rules,
they admit a doubly periodic tiling with a cell of four tiles. This
covers arbitrary lengths satisfying the hypotheses. No rationality
is required in the theorem. The [preflight implementation](../discovery/clipped_boxes.py)
recognizes a subset on exact rational Cartesian inputs.

## Why testing whole sides suffices

Consider a plane tiling, allowing reflected or omitted species and
arbitrary contacts. At a native vertex let k be the number of incident
native corners and h the number of passing straight sides. Then h is
zero or one, the native angles sum to (2−h)π and k+h ≥ 3. Thus
k−3(2−h)/2 is nonnegative, with equality only at three native corners
and no passing side. On each hexagon the six corner contributions
1−3θ/(2π) sum to zero. Summing over vertices in a disk of radius R
leaves O(R) contributions from tiles meeting the rim, since diameters
are bounded and interior disks have uniformly positive radius.
Every defective vertex contributes at least 1/2, so only O(R) exist
there. There are arbitrarily large disks without defects, by bounding
the area of the fixed-radius neighborhoods of these vertices.

Inside such disks, after allowing a tile diameter at the rim, contacts
are whole-edge and trivalent. In particular a finite local deletion
argument cannot run out of triangles on account of partial contacts
elsewhere. This argument also treats omission of a shape.

## Recovering the frame

Each vertex in the interior has one right corner. To see this, note
that every slanted side at this vertex has to meet another slanted
side by length separation. At each obtuse corner exactly one incident
edge is slanted. The number of obtuse corners is even, and three right
angles alone do not fill the vertex. Thus exactly two are obtuse.

Across each shared axial side, the two participants have the same box
directions, with no axis exchange by length separation. At each endpoint
one participating corner is right and the other obtuse. Indeed the
two obtuse faces meet along the slanted side. The two sides of the
right corner connect the three boxes in a common frame. After fixing
one pose, this also propagates the choice of cut diagonal. For instance
on a right side running bottom to top the right angle occurs at the
bottom. The next tile's left side must have its right angle at the top.
The same reasoning applies to horizontal contacts and their reversals.
Hence throughout a connected interior patch every tile is in its
chosen orientation or rotated by π. Reflection was allowed in deriving
this restriction.

## The finite test

Give the two poses of each shape consecutive labels 0,1 and 2,3.
Write a* = a XOR 1 for the half-turn. The three arrays X,Y,Z on
the labels give respectively the left length H−v, bottom length W−u,
and ordered southwest leg pair (u,v). Right, top and northeast use
the same arrays at the opposite label. On the slanted seam the
ordered leg pair must agree because both frames are fixed. Within
a species the two entries of every array differ.

Three tiles meeting at the northwest right corner of b form a triple
(a,b,c), where b lies to the right of a and c above b. They obey

    X[a*] = X[b],   Y[b*] = Y[c],   Z[a*] = Z[c].

The other kind of vertex is converted to this form by a half-turn.
Across the three edges of this triangle of tiles its neighbors
must therefore support the pairs (b*,a*), (c*,b*) and (c*,a*) in
positions (1,2), (2,3) and (1,3) respectively. Delete triples lacking
such support until stable. Inductively a triple sufficiently deep in
a defect-free disk survives each round. At most 64 strict rounds are
possible, so an empty result excludes every plane tiling.

For each of the three arrays only equality matters. Between a pair
of distinct slots and another such pair one can have no match, one
of four single matches or one of two perfect matchings. The resulting
7³ = 343 patterns include even metrically impossible cases. Exactly
48 survive deletion. All 48 also pass the following constructive
test, checked by exhaustive integer comparison in the linked module.

For m n = 4 and 0 ≤ r < m, quotient the index grid by (m,0),
(−r,n). Put the four labels once each on the standard m by n box,
with label 0 at the origin. Read (i,j) at horizontal residue
i+r floor(j/n) modulo m, vertical residue j modulo n. Test for every
cell that X,Y,Z at its opposite label equal the corresponding values
of its neighbors at displacements (1,0),(0,1),(1,1). The six
permutations with zero fixed suffice because we need only one witness
per surviving pattern. This search has no timeout, solver or random
choices. Its success on every surviving pattern is the only use of
the bound four.

## Developing a witness

Use each label's oriented box parameters. Prescribe displacements
between southwest box origins. Moving right from tile a to b adds
(W_a,−v_b), and moving up from a to d adds (−u_d,H_a).
Around a unit index square with northeast label c these increments
commute. The horizontal identity is W_a−u_c = W_d−u_d, by Y matching
and u_c=s_a. The vertical identity is H_a−v_c = H_b−v_b by X matching
and v_c=t_a. Thus every origin is defined. The axial and cut edges
coincide exactly, with complementary angles at the endpoints.

Both index periods act by translations because the increments are
periodic. Their mean displacement map has columns
(mean W,−mean v), (−mean u,mean H), as can be seen by averaging a
fixed path to a period over all starting residues. Its determinant
is positive since W>u and H>v. This makes the facewise development
proper. The same local homeomorphism and covering argument as for
[the stripe construction](../searches/golden-stripe-hexagons.md)
now gives a plane tiling and two independent translation periods.

## Regression instance

Take the tuples (W,H,u,v,s,t) equal to (11,20,2,3,5,4) and
(14,21,5,4,2,3). The vertical lengths belong to {16,17,18},
the horizontal lengths to {6,9,12}, and the slant squares to {13,41}.
The labels 0,1,2,3 in order with (m,n,r)=(4,1,1) give basis
(50,−14), (−16,24). The [atlas record](../../atlas/catalog/opposite-cut-hexagons.json)
has ID `opposite-cut-skew-hexagons`. A comparison of the normalized
pairwise distance spectra against existing six-sided atlas faces
found no match at tolerance 10⁻⁶. Exact congruence, determinant area
and nonoverlap including translates are rechecked with the Cartesian
period verifier. No minimality or novelty claim is made.

From the repository root using the locked Python 3.12 environment:

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.clipped_boxes
mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery/test_clipped_boxes.py
```
