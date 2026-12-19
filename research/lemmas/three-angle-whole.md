# Unequal three-angle pentagon inventories without straight fans

18 December 2026. **Internal proof, review pending.** No novelty claim.

Let two genuine convex pentagons together use exactly three interior angle values, with different angle multiplicities. Suppose neither polygon admits a singleton tiling and no nonnegative integer combination of the three angles equals π. If the pair tiles the plane under the original rules it admits a doubly periodic tiling. The argument imposes no restrictions on positive side lengths or handedness.

## Angular filters

Use the [three-angle inventory](three-angle-pentagon-star-inventory.md), in units of π with sorted triple p. It gives 95 possible triples via the two shape rows c,d and a full star of three native corners. Both species have positive lower density in every tiling. Otherwise there would be arbitrarily large disks devoid of one species by packing fixed radius disks and bounding tile diameters. Translate centers to the origin and take a placement limit, using the bounded number of tiles hitting each bounded disk by area, compactness of frames and diagonal extraction. The limit covers by compactness, has disjoint interiors by openness of overlap, and omits the missing species. This contradicts the singleton hypothesis.

Double every mass-one vertex row to obtain a formal mass-two row. Let S consist of all nonnegative integer rows r with r·p=2. The open segment from 2c/3 to 2d/3 meets conv(S). Indeed summing normalized rows with weights proportional to actual native angle and using the perimeter error from the inventory gives that condition after taking a subsequence of tile proportions. Endpoints are excluded by positive lower densities.

[Independent inventory code](../reviews/three_angle_inventory.py) projects the plane of rows onto the first two coordinates, injectively since the third angle is positive. Intersect the species line with the hull by taking stars on the line and crossings of every pair of stars straddling it. These points generate the intersection since its endpoints lie on the hull boundary, including the lower-dimensional and collinear cases. The coefficient of d along the line is read from any differing coordinate. The intersection reaches the open segment exactly if its minimum coefficient is below one and maximum above zero.

There are 111 inventory pairs at the 95 triples, 23 pairs at 20 triples after intersection. Discard cyclic words with adjacent supplementary angles by the [half-turn construction](two-angle-pentagon-pair-cairo-reduction.md). Enumerating all permutations modulo rotation and reversal leaves 26 pairs of cyclic words on 12 inventory pairs at 11 triples. These filters also work with straight fans. In the rest of the proof remove the eight word pairs admitting a formal straight fan, detected by an all-even row of S. This leaves 18 cases. No tile corner can lie in the interior of a side, since that would require such a fan. Thus every contact along a side is whole-edge.

## Necessary conditions for the ten lengths

Index the corners by 0 to 4 and 5 to 9, separately cyclic. Side i goes from i to i+1. Enumerate all 115975 partitions of the ten side slots via restricted growth strings, assigning each new slot an old class or the first unused integer. Test all partitions simultaneously with bit masks.

At a vertex, traverse the sectors clockwise. A state consists of a native corner i and sign d=±1. Its entering boundary ray leads to corner i−d and its exiting ray to i+d, with either sign available at each sector. For successive states a=(i,d), b=(j,e) require equality of the side lengths along the common ray. The opposite endpoint requires the ordered pair ((j−e,e),(i+d,d)), reversing the two tiles, keeping each tile's sign. Encode a by 2i plus a bit which is one when d is negative. In the code, other moves to the exiting neighbor, and toggling the bit before and after this move instead reaches the entering neighbor.

Repeat the following deletion until stable. For each starting state a, find every directed path from a to i with accumulated angle exactly 2 including i and having an allowed closing arc i to a. Mark that closing arc supported. The dynamic program temporarily excludes the last state's angle and advances by positive integer masses in units of the common angle denominator. Union over choices and intersection along paths act independently on each partition bit. Delete a partition if any native corner lacks a supported occurrence of either sign. Keep an arc only when both it and its opposite are supported. Every actual star certifies support of each of its arcs by choosing the starting position after that arc. Its neighboring star certifies the opposite. Thus every tiling survives each round.

Process survivors in decreasing order of class count. Keep a partition as a root if it does not identify all the equalities of any earlier root. Every surviving partition therefore has at least one root whose equalities it respects. All subsequent tests on a root allow additional equalities.

## Closure and periodic alternatives

For a root with k classes assign one shared real length per class. Write D for the least common denominator of p and ζ for exp(πi/D). On each polygon rotate the first edge to direction 1 and accumulate successive exterior turns of π times one minus the intervening interior angle in units of π. In a counterclockwise realization every edge direction is a power of ζ. Summing these directions within each class gives a row annihilating the length vector by polygon closure. Append the conjugate rows for both species, obtaining four rows. A nonzero k-row minor rules out any positive realization.

For this test the [checker](../searches/three_angle_whole.py) replaces ζ with an element of exact order 2D modulo a prime q. It checks primality by trial division and order by all smaller positive exponents. This gives a ring homomorphism on the cyclotomic integer ring by the standard irreducibility of the cyclotomic polynomial and the factorization of X^(2D)−1 into cyclotomic polynomials, since all proper divisor factors are nonzero at this element. A nonzero reduced determinant is decisive. No inference uses a zero reduction.

For the other roots the [certificate](../certificates/three-angle-whole.json) supplies oriented faces and a fixed-point-free involution of their sides, keyed by zero-based word-pair number among the 26 and the root string. The absolute face code is species 1 or 2. Positive faces run forward from corner zero of the species, negative faces backward from that corner. Each pair of sides is glued with reversed boundary orientation and has the same length class. The vertex permutation sends an outgoing side to the side following its mate. Each cycle has total angle 2π, verified by exact fraction addition. The polygon gluing gives a compact oriented surface with Euclidean charts, since each link is a single circle of this total angle. Any connected component develops from its complete simply connected flat universal cover, isometric to the Euclidean plane. Its deck group acts freely by orientation-preserving isometries, hence by translations since every nonidentity rotation fixes a point. Compactness makes it a rank-two lattice. The lifted faces tile the plane. These are conditional gluings only, with no assertion that a particular metric exists.

There are 473 roots. The rank test excludes 187. The certificates give 12 two-face, 170 four-face and 104 eight-face gluings. There are no uncovered roots in these 18 cases.

## Replay

Run from the repository root in the locked Python environment with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three_angle_whole.py
```

The standard-library replay uses no randomness, timeout or solver. It includes the inventory checker. Optional flag `--generate` rebuilds the certificate by attempting a connected gluing starting with a positive first species, adding mates from existing faces or new signed faces with equal side classes, pruning overfull links and wrong closed angles. It tries up to two, then four copies of each species with a 10000-node budget per attempt. No negative conclusion depends on this heuristic. Only the verified positive maps and modular rank exclusions count. The separate `--flat` mode is outside this theorem.

## Extension to any whole-edge witness

**Internal proof, pending review.** Under the same unequal-inventory and no-singleton hypotheses, the conclusion also follows if the pair admits any whole-edge tiling, even when formal straight fans are possible. Other tilings of that pair can have arbitrary contacts. A whole-edge tiling here pairs every native side with exactly one entire side. The [additional certificate](../certificates/three-angle-flat.json) covers the eight omitted word pairs. Replay the same script with `--flat` appended. Both the incidence and support arguments apply to this witness. Among 1392 roots, 1093 have full column rank. Maps of 2, 4, 6, 8 faces cover respectively 18, 154, 12, 70 more. The 45 null entries satisfy the following elementary exclusions, checked for membership by the script. Numbers below refer to zero-based case numbers among all 26 word pairs.

### Four half-plane exclusions

In cases 2 and 5, respectively, the first pentagon has angles in degrees

    36,108,144,144,108        or        72,72,144,108,144.

The two uncovered side strings per case are 01002, 01121 and 00102, 01020 respectively. Letters denote equality constraints. Within each case one string is a relabeling of the reflection of the other, reversing the sides for case 2 and fixing side 0 while exchanging sides 1 with 4 and 2 with 3 for case 5. It suffices to check 01002 and 00102.

For 01002 the directed edges have headings 0,72,108,144,216. Project onto heading 144. The grouped coefficient of letter 0 is cos(144°)+cos(36°)+1=1. The other coefficients both equal cos(72°)>0. For 00102 headings are 0,108,144,216,252. The grouped coefficient vector for letter 0 points at 108° with positive magnitude 1+2cos(108°), and the other two point at 144° and 252°. All lie in an open semicircle. Closure is impossible with strictly positive lengths in either case.

### Forty-one roots of case 1

The first pentagon P has angles 36,126,126,126,126 in degrees. The second Q is equiangular with angle 108°. Each remaining root requires at most two lengths on Q, with both sides 1 and 3 of P among those lengths. Q must therefore be regular. In fact its unit edge directions are the five fifth roots of unity up to common rotation. A two-valued closure would force a proper nonempty subset of those directions to sum to zero after subtracting the smaller length. Even a subset of size one or two cannot vanish, and taking complements covers sizes three and four.

Write B for the common Q length. In P the headings measured from side 0 are 0,54,108,162,216 in degrees. Projection perpendicular to 108° makes sides 0 and 4 equal in length A, since sides 1 and 3 both have length B. Denote the length of side 2 by C. Projection along 108° gives

    2 cos(72°) A = 2 cos(54°) B + C.

Hence A exceeds both B and C. Call the 36° corner a tip, the two 126° corners adjacent to it outer corners, and the other two central corners. Call sides 1 and 3 flanks.

In a whole-edge tiling a Q sector cannot be adjacent to a tip, by length. The only possible Q star is one Q and two 126° corners. Indeed the number of 126° sectors is even by the sum in units of 18°, and a star of Q sectors and tips would need an adjacency between them. The other stars are ten tips or two 126° corners and three tips. Every Q side therefore abuts P. In a star of two 126° corners and three tips, neither 126° corner can be central, since each must neighbor at least one tip and central corners have no length A. Both outer corners here touch a tip across their long side, so they are adjacent to one another across their flanks.

Every central corner borders exactly one Q sector. Consequently P is either of type I with its middle side 2 against Q and neither flank against Q, or of type II with both flanks against Q and its middle side away from Q. Every outer corner of type I is in a three-tip star, since it cannot contact Q along either side. Every outer corner of type II is in a Q star. In particular every long side of type II is paired to a long side with outer ends aligned. At the outer endpoint the two 126° corners share this long side, and the other endpoint identifies two tips.

Each three-tip star thus uses two type I outer corners. Its three tips are consecutive, and the first and last tips touch an outer corner along a long side. Neither can be a type II tip because of long-side alignment. These two distinct tip incidences therefore belong to type I. Counting in a square gives as many three-tip stars as type I tiles up to perimeter error, but at least two type I tips per such star. Thus type I tiles have zero density.

Finally each Q must border at least one type I tile. Otherwise all five adjacent P tiles present flanks. At every Q vertex the long or middle sides of the two neighboring P tiles match, so their two flank ends are either both outer or both central, since A differs from C. Each flank has one end of each kind. Alternation on a cycle of five edges is impossible. The positive lower density of Q forces positive lower density of type I, a contradiction.

This proves the extension. The eight word pairs still require analysis for tilings admitting no whole-edge witness.
