# Independent review of the three-length conclusion

18 December 2026. **Verdict valid** for the [three-length theorem](../lemmas/obtuse-three-final.md), including sharpness, and for the [replacement at 217](../lemmas/obtuse-three-completion.md#correction-for-index-217). This conclusion concerns an alternative lattice tiling of each tileable strictly obtuse pentagon–heptagon pair using exactly three lengths. It makes no claim that every tiling has a period, or that the unrestricted problem is settled.

## Scope of the census

I tested omissions of a species, partial contacts, reflections, nonrecurring stars and exceptional angle coincidences. Finite diameters and a positive area minimum bound the number of tiles hitting a fixed-width boundary strip by O(R) for squares of side R. The strict lower angle bound excludes a corner at a side interior and the strict upper and lower bounds force precisely three corners at a vertex. Thus every contact segment between neighbors is a whole edge. The two incidence and angle counts force the species counts to differ by O(R), with positive quadratic leading counts. Passing to one simultaneous subsequence of the finitely many local types makes the frequency of every native corner one per pentagon. If all positive stars were pure, the count of pure A stars would be 5/3 by incidences and one by the excess sum. Thus some mixed star has positive frequency. Every positive local type has positive support for each incident endpoint, crown and reverse crossing since the possible witnesses are finite and the boundary error vanishes. No recurrence assumption is needed.

The [extra check](obtuse_three_final_audit.py) expands the actual 965 words and 274 deferred words by independent dihedral actions and all six label permutations. Their orbits are pairwise disjoint and contain 518,688 labeled pairs. The exact count is

    3¹² − 3·2¹² + 3 − 3(2⁷−2) − 3(2⁵−2).

The first three terms enforce use of all letters. Disjoint palettes have exactly one species with a single letter and account for the two subtractions. A mixed seam rules them out. Among the 274 deferred indices the retained complete records come from 192 balance, 54 chain, 12 simplex, 6 order, 1 replacement, 1 rings, 5 extended and 3 final cases. The 54 chain rows include the four pending cases settled in the later continuation. Incomplete prefixes and the superseded 217 row are excluded.

This synthesis uses the [initial audit](obtuse-three-independent.md), [balance audit](obtuse-three-balance-independent.md) and [continuation review](obtuse-three-completion-hostile.md), with the correction below. All completed records with outstanding angular paths fall into the following sets. The first two audits and the continuation supply the earlier metric or gluing checks.

* Balance extension after the chain pass covers 17, 110, 113, 143 and 150.
* The continuation covers 140, 141, 144, 197, 198, 266 and 267.
* The final pass leaves only the metric check at 272.

## Compulsory stars and angle pruning

At 270 there are four pentagon corners incident to private sides. The neighboring side at each private seam must be the same private side of another A. The third sector is between two common sides, so these four incidences contribute exactly two stars per A. At most one can have an A third sector, using its unique common-common corner. Reflection of A about corner 1 exchanges sides 2 and 4 while exchanging the two private length names. Rotating B brings its chosen corner to 5. This is a global renumbering of fixed native frames. It gives the required 225, 235 or 335 without imposing the old equilateral seam anchors.

At 271 the order normalization is compatible with every B numbering. The B count k+h is 5+3, so there is no added AAA requirement. A rational-angle equilateral A is regular by the five-direction argument. The regular case has the [separately reviewed four- or eight-face alternatives](rank-regular-independent.md). For nonregular A, ordering the excesses at 0,3,2,1,4, the cyclic comparisons at 3 and 4 bound the first and fourth gaps by the third and second respectively, strictly for nonzero gaps. The nonnegative coordinates of the order test then have sum weights 5,6,3,2,4. The minimum coordinate and at least one of the two indicated pairs of gap coordinates are positive. This justifies retaining the possible constant endpoints in that test.

The original 114 requirement at 217 was unsupported for triples with three equal indices. I checked the repair independently. Only 217 in the eleven order rows has k+h at most three. The replacement pops the extra mask before any selection or reduction using the cover list. The surviving AAA requirement is valid because at most k mixed edges and h AAB vertices per B give 3α ≥ 5−k−h for the AAA frequency α. The independent sector check below confirms the exact masks, with no 114 requirement. The replay used 13,460 visits and had no pending paths. No result here relies on the unsupported argument.

For 272 I checked both directions of the private edge and the tie case. Writing a,b,c,d,e for the A excesses, closure requires

    cos a + sin(a+b) = cos e + sin(e+d).

Choose a≥e. For a>e the left side exceeds cos e + sin(e+b), because its difference equals
2 sin((a−e)/2) times [cos((a+e)/2+b)−sin((a+e)/2)], positive since a+e+b<90°. Hence d>b. The original equality now gives a+b>e+d, so 0<d−b<a−e. If a=e then b=d. This independently yields the claimed cone. For the doubled A contribution the first three vertices have positive weights 2s,2t,r. The other weights 2u,v are nonnegative. At any nonconstant B coefficient vector a small transfer between two coordinates changes the B contribution in both directions. Its extrema on the closed domain occur at the zero-one vectors of weight three. This verifies the inequalities and constant endpoint exception, including after elimination between pivot equations. At 003 the endpoint across side 3 of the A at corner 3 requires 014 or 144. The first leaves no excess for the other A corners. The second forces e=a+c+d>a. All other reported starting choices are included.

## Orientation, exhaustion and certificates

The additional script uses [oriented corner tokens](obtuse_four_oriented.py) with positive traversal on each hand. The mate of an outgoing side at one token meets the incoming side at the next sector. Passing from opposite ends of a seam to a three-record window inverts it by

    (p, before, across, after) ↦ (across, next(after), p, previous(before)).

This exchanges the incident faces and uses the third face's other side at each endpoint. Switching a host to its negative hand reverses the order of its window. Equal physical traversal of native sides corresponds to opposite hands. I compared this mapping in both hands with the producer's reciprocal operation on all 16,960, 56,064, 45,184 and 45,184 length-compatible windows at 217, 270, 271 and 272 respectively. No discrepancy occurred. The same check identifies the signed star bits bijectively and verifies the native triples, all transitions, individual endpoint obligations, 66 corner-balance tests, covers and all starting choices. The starting choices at 270–272 split into 4, 24 and 17 parts.

Fix an actual positive support. The first eligible selected bit in it has a branch retaining the entire support. Earlier siblings remove only their own bits except for equations proved impossible. New endpoint requirements are either already met or carried forward. The stored implied mask can omit some implications and still be safe, since a gluing uses only equations actually implied. At the rank handoff dropping the obligation to realize all selected stars enlarges the admissible set. Proportional reduced rows define the same hyperplane. Each angular child adds an independent equation. If no missing cover forces a new equation, the available implied support alone is tested. Failure of its endpoints, cyclic crowns or reciprocal support still branches over the additional equations. The symmetric-chain rule uses a reflected and reversed path with matched distinct endpoints and identical signed intervening turns. This fixes the path by direct isometry, justifying the extra equality. Reflection with exactly one unequal length pair contradicts closure because the corresponding two oriented side directions differ. The exact producer and source audit supply angular coverage. The extra check does not independently enumerate the full descent.

I walked the retained gluing links in the reverse direction, crossing the incoming side. There are 2,076, 97, 2,176, 51 and 380 codes for 4, 6, 8, 12 and 16 faces respectively after removing literal repeats per palette. In particular the supplemental codes for 140, 144 and 197 already occur in the corresponding completed record. These are formal gluings. Connectedness, reversed boundary identification with equal labels and three-corner links imply an oriented flat compact surface for an actual compatible metric. Completeness makes its simply connected flat cover Euclidean. The free orientation-preserving deck group consists of translations and compactness forces a lattice.

The reverse link computation also verifies the eleven distinct 24-face exclusions. Three at 201 contain triple 123, impossible by positivity. Four at 268 force the B excess vector of the [direction contradiction](obtuse-three-balance-independent.md) up to reflection. Four at 272 give A excesses (30+u,30,30−2u,3u−30,30−2u) up to reversal. Positivity gives 10<u<15, whence the two gaps a−e and d−b have opposite signs in either traversal.

For the 287 unmatched paths at 272 the checker recovers four rational row spaces. The initial checker tested only B's excesses. The upper bound on t needs A as well. The revised check now enforces both rows of the formula. Its A entries give 30°<t<45°. With the private B side east, the six equal sides have transverse sum 2 sin(3t/2)−cos(2t)−2 cos t−1 in units of their length. This is strictly below 1−√2. Thus no positive lengths can close B.

## Sharpness and replay boundary

I replayed the [sextic family check](obtuse_three_family.py). The exact closure and strict side supports, eight signed crowns, unique reverse transitions and sixteen-face gluing hold. There is no native length-preserving ambiguity on either face. Each state occurs and its reversibly matched neighbors have the same multiplicity modulo any translation lattice. The self-transition at side 1 pairs same-state faces by a half-turn, impossible within a single translation orbit. Thus the common positive multiplicity is even, giving the lower bound of sixteen.

The new audit used the locked environment with assertions enabled, no random seeds or timeouts. Commands were

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_217.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_final.py --workers 4
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three_final.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_final_audit.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_family.py

All 45 parts of the final producer replay matched the stored records, with 118,907, 1,343,669 and 1,675,057 visits at 270, 271 and 272 respectively. Only the 287 accounted-for paths at 272 remained pending. The 217 replay and the three verification commands also completed.

The earlier continuation review records its own replay boundary. I could not recover the earlier replay session for the superseded rings prefix at 270, the extended batch or the supplemental twelve-face producer. I do not claim independent completion of those producer replays. The earlier arithmetic checks, stored completed records and code audit remain the basis for those earlier cases.

The later [clean replay supplement](obtuse-three-replay-supplement.md) records successful fresh runs of the rings, extended and supplemental producers, including all previously unconfirmed prefixes.
