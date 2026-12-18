# A sharp twelve-face bound for obtuse pentagon–octagon pairs

18 December 2026. **Adversarially reviewed.** The [independent audit](../reviews/obtuse-octagon-hostile.md) confirms the reduction, complete producer replays, and four sharp examples.

**Theorem.** Suppose a convex pentagon P and octagon Q have all interior angles strictly between 90° and 180°, and at least five distinct numerical lengths among their thirteen sides. If the unmarked pair tiles the plane allowing all isometries and unrestricted contacts, at most seven distinct lengths occur and there is a lattice tiling with 3, 6, 9 or 12 tile orbits. Each listed minimum occurs for some pair.

## Geometry and encoding

Interior side contacts would require some corners to fill a half-plane, which is impossible. At each vertex exactly three corners meet. Counting corners and angles for p pentagons and q octagons anchored in a square of side R with V vertices gives

    5p+8q = 3V + O(R)
    540p+1080q = 360V + O(R).

The boundary strip of bounded width contains O(R) tiles by bounded diameters and positive minimum area. Hence p−2q is O(R), both counts have order R², and some side is shared across species by following a generic path. The counts give p=2q on every lattice quotient.

We use the [crown and quotient proof](unrestricted-obtuse.md) and [signed star proof](obtuse-four.md) with the following changes. Each side starts at its native vertex, indexed locally from zero. Angle variables are 01234 and 56789abc in native order. Side lengths have separate labels numbered by first occurrence, identical precisely for numerically equal lengths. The generators take dihedral representatives of set partitions on each species separately, then match any nonempty subset of Q labels injectively to P labels, giving all others fresh labels. At each match we may use the least image under the P relabelings induced by its dihedral symmetries fixing previous assignments. Canonicalizing the Q word under its dihedral group and all P relabelings removes duplicates.

A crown lists one neighbor record (species, native side j, sign s) on each side i. A positive sign means the native traversals agree. The neighbor exposes j−s and j+s at the two ends. Require equal host and neighbor lengths and agreement of exposed lengths between consecutive neighbors. Retain all crowns supporting one another across every side, iterating deletion to stability. The neighbor at j must point back to i with sign s. For δ=±1, if side i+δ carries (t,k,d), then j+δs must carry (t,k−δd,−sd). These are the other two seams at the endpoints. Every actual crown survives.

An angular reflection sending vertex j to t−j pairs sides j and t−1−j. If all paired angles agree but just one pair of lengths differs, closure fails. Indeed a linear reflection sends the directed unit side vectors to the negatives of their mates by the reflected turn sequence. Choose its axis along a fixed vertex bisector, or perpendicular to a fixed side when the octagon reflection fixes no vertex. Subtracting the reflected closure from closure after reversing sign gives the sole length difference times the difference of the two unit vectors equal to zero, impossible by strict convexity.

## Six or more lengths

[Producer](../searches/obtuse_octagon.py) and [certificate](../certificates/obtuse-octagon.json). For each mixed P crown take the adjacent Q crowns supported at its first mixed side. Any tiling realizes such a pair. Impose both sets of vertex equations and both polygon sums by rational elimination. Reject inconsistency and any fixed angle outside the open interval. Keep maximal solution spaces by inclusion for each length pattern.

|Lengths|Patterns|Both mixed crowns|After support|Adjacent pairs|Maximal spaces|
|---:|---:|---:|---:|---:|---:|
|6|69,001|2,080|1,169|4,469|152|
|7|42,172|121|112|187|6|
|8|14,411|4|4|4|0|
|9–12|2,940 + 367 + 30 + 1|0|0|0|0|

Of these 158 spaces, 139 have certified quotients (one with three faces, 128 with six and ten with twelve). One is excluded by reflection. In 17 more, retaining only crowns individually consistent with the angle tests and repeating reciprocal deletion leaves no mixed seam. No angular recursion was needed.

For the last pattern 00123/13134255, reciprocal deletion on lengths alone leaves exactly two P crowns, with all signs negative.

    P1 P0 Q0 Q5 Q3
    P1 P0 Q2 P3 Q1

Across P side 1 the other P must present side 4 against Q1 in the first case and Q3 in the second, by the reciprocal formula. Hence crossing side 1 interchanges the two crowns. It advances around the vertex with three P corners of index 1. Three interchanges cannot return to the same crown.

## Five lengths

[Producer](../searches/obtuse_octagon_five.py) and [certificate](../certificates/obtuse-octagon-five.json). Of 58,460 patterns, 12,358 have both mixed crowns, accounting for 680,880,791 raw pairs. Apply steps 1–4 of [the signed star search](obtuse-four.md#branching-on-vertices) with thirteen corners and sums 1 and 4 for normalized angles (angle−90°)/90°. Each triple sums to 1. This run omits the special heptagon tests.

In brief, enumerate ordered triples of signed corners with the least index first in positive hand up to global reflection. Retain matching lengths and require that each signed neighbor record at a side endpoint also occur at the opposite endpoint. Delete unsupported stars to stability, requiring every native corner and some mixed star. Group equations by primitive residual after elimination against the current rows, rejecting rows whose right side is outside the open range on the unit box. If some required corner or mixed occurrence lacks an implied star, branch over available groups meeting that requirement. Discard earlier groups in later siblings since tilings using them are covered. Each step strictly increases rank. Otherwise test the implied available stars alone by endpoint deletion and reciprocal crowns. A verified quotient using implied equations covers the entire branch, even if it uses stars excluded by sibling order.

**Neighbor cycle test.** In the remaining supported cases, for each host crown list at every side all neighbor crowns satisfying the reciprocal formula with that host. Require a cyclic choice of these neighbors. If slot i points to side j with sign s, the chosen neighbor must itself be supported across j+s by the chosen neighbor in slot i+1, including both flanking records. The code propagates pairs of initial and current choices through one full circuit and requires equal final and initial choices. Delete failures to stability. Any tiling supplies all these simultaneous choices. If implied available stars alone fail any support test, branch on every remaining nonimplied group as above. Failure to find a quotient never excludes a branch.

The run visits 77,920 nodes with 27 cycle failures, 334 reflection exclusions, 32,321 early support failures and 1,251 quotient reuses. The 736 patterns with certificates have 14, 923, 1 and 146 quotient records of sizes 3, 6, 9 and 12 respectively. No pending spaces remain.

## Quotients and sharp examples

Hands list P faces first, then Q in ratio 2:1. Reverse side order for a negative hand, keeping vertex zero first. The five-length certificate gives signs followed by a dot and base64 partner bytes indexing concatenated sides. The higher-length certificate gives face and side pairs directly. Verify a connected fixed-point-free pairing of equal lengths whose reversed boundary identifications form three-corner links with implied sum 360°. Gluing gives a compact oriented flat surface. Its complete simply connected universal cover develops isometrically onto the plane. Free orientation-preserving deck isometries are translations and compactness forces a lattice. This argument applies to every realizing metric. A formal quotient alone need not have a positive metric.

[Three drawings](../certificates/obtuse-octagon-motifs.json) and [nine-face drawing](../certificates/obtuse-octagon-nine.json) give lengths in increasing powers of exp(2πi/m), m=48 except m=72 for nine faces. Angles are in degrees. Begin side zero horizontally to the right and turn by the successive exterior angles. The replays check exact closure, positivity, distinct lengths, strict convexity, quotient development, covolume equal to total area and separating axes for all potentially overlapping translates. Decimal coordinates are for display.

|Minimum|P / Q length words|Translated pair checks|
|---:|---|---:|
|3|01234 / 02450245|32|
|6|00123 / 01456422|44|
|9|00012 / 01133044|62|
|12|00123 / 00411335|80|

Choose native identifications per tile orbit and extend by translations. Three faces is the counting minimum. In the six-face case the unique supported Q crown pairs side 3 to itself with opposite traversal, a half-turn, forcing even Q count. In the nine-face case the unique angle-compatible Q crown puts three copies of Q corner 4 together at every occurrence. Hence the Q count is divisible by three.

For twelve faces the unique supported Q crown pairs side 2 to itself by half-turn, making each Q hand count even. Among the two supported P crowns exactly one has side 1 facing Q1 with matching traversal and side 4 facing Q5 with opposite traversal. The unique Q crown gives both reverse correspondences. Thus occurrences of that P crown in one hand correspond bijectively to Q of the opposite hand via side 1 and to Q of the same hand via side 4. Both Q hands occur equally often, so at least four Q faces are needed.

## Replay

Repository-locked Python and Sage, assertions enabled, no random seeds or timeouts. The five-length run uses two workers. Exploratory parameter probes were discarded. All proof decisions use exact arithmetic.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_octagon.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_octagon_five.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_octagon_motifs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_octagon_nine.py
```

This leaves four or fewer lengths, other polygon counts and nonobtuse angles outside the theorem. No novelty or universal periodicity of individual tilings is claimed.
