# Common side length and six independent angle values

18 December 2026. **Repaired after the [initial audit](../reviews/rank-regular-independent.md#rank-six-audit). The [fresh project review](../reviews/unit-star-rank-fresh-2026-12-18.md) accepts the correction.** No literature priority is asserted.

## Statement

Let P and Q be convex pentagons and heptagons respectively, with one common length for all twelve sides and every interior angle strictly between 90° and 180°. If the twelve angles in degrees span a space of dimension at least six over the rationals, tileability implies a translation lattice tiling with 4, 6 or 8 face orbits. Arbitrary contacts, reflections, omissions of species and repeated angles are allowed. The argument also covers lower angular dimensions if one tiling has a limiting positive star inventory of rank at most six, defined below.

The theorem requires no symmetry, rationality or denominator bounds. It gives no classification of tilings of pairs that pass this test. Any aperiodic pair in the common-length strictly obtuse pentagon and heptagon family must have angular dimension at most five and every limiting positive star inventory must have rank at least seven.

## Vertex frequencies

The [obtuse counting argument](unrestricted-obtuse.md) gives whole-side contacts, three sectors at every vertex, and counts of P and Q in a square of side R each of order R², differing by O(R). Label corners of a P by 0 to 4, and of a Q by 5 to 11, in native cyclic order. Each tile has a fixed identification with its prototype even if the shape is symmetric. A star is the unordered triple of native labels meeting at a vertex. There are 364 candidate triples with multiplicity. Represent a triple by the row of its twelve multiplicities.

Count stars in growing squares, divide by the number of P copies anchored in each square and pass to simultaneous subsequential limits. Let S consist of the stars with positive limits. Write x_s for these limits. Counting each native label once per copy yields

    sum_{s in S} x_s s = (1,...,1).

The error before division is O(R), by the same boundary strip estimate. A **limiting positive star inventory** is such an S. Its rank is the row rank over the rationals. A positive star admits a realization by signed sectors for which all three adjacent vertices also have positive stars. More precisely, refine the finite counting to include the signs and orders of sectors, passing to further subsequences. A positive realization must have positive supporting realizations across every ray, since each occurrence requires an adjacent occurrence and each neighbor can supply at most three. This remains true under iterated deletion. We need no assumption on the shapes or regularity of zero-density defects.

Every star row annihilates the column of angle deviations from 120°. The deviations span exactly the same rational space as the angles in degrees, since the five pentagon deviations sum to −60° and its angles sum to 540°. If this dimension is d, the kernel of the map from rational rows to real numbers given by the deviations has dimension 12−d. In particular d ≥ 6 implies rank(S) ≤ 6.

## Generating all supports of rank at most six

Consider the polytope of nonnegative solutions to the displayed frequency equation on S. Their entries sum to four. It has a strictly positive point, so the union of supports of its extreme points equals S. Indeed every bounded polytope is the convex hull of its vertices. Equivalently a solution supported on dependent rows can be split along a nonzero dependence in both directions up to the first zero entry. The two endpoints have smaller supports and the original support is their union. Independent supports have size at most six. Let m be the largest size among the extreme supports. Since twelve labels must be covered, m is at least four.

Inside an extreme support, if a label occurs exactly once counting multiplicity, its row has weight one. Its other two labels must be distinct and absent elsewhere. Strip off all such isolated triples. The r residual rows occupy k = 12−3(m−r) labels with at least two incidences each, whence 2k ≤ 3r.

* **m = 6.** The possibilities (r,k) are (3,3) and (4,6). Enumerate all r-element sets of distinct 3-multisets on k labels with every label used at least twice, respectively 57 and 645 systems. Adjoin the remaining isolated triples. The chosen extreme support already spans S.
* **m = 5.** Only (2,3) is possible. Each label occurs twice. Two distinct rows force the form aab, bcc, with three choices of b. Include the three isolated triples. Either this spans S, or one more row from S suffices. Try all 364 possibilities plus no extra row.
* **m = 4.** Every extreme support partitions the labels into four triples. Fix one root partition. The dimension increase from adjoining a second partition is four minus the number of connected components of their bipartite incidence graph. Its nodes are the eight triples and an edge per label joins the blocks containing it. In fact the intersection of the two row spaces consists of vectors constant on each component. A component has equal numbers of blocks of each partition by counting its labels. Dimension increase one leaves two unchanged triples. Increase two leaves one unchanged triple or two components of two blocks per partition. The generator tests every partition of these forms. If a single such addition spans S we are done. Otherwise, when rank is six, the union property above supplies two additions of increase one whose joint addition spans S. Include every such pair of additions, allowing dependent choices too. Rank four uses the root alone. This gives 2,737 systems including duplicates of spans.

Every generated system consists of required rows and its row span. Some generated systems can never occur. In at least one system for a given tiling, every required row has positive frequency and the span is exactly that of S.

To place the systems on the two cyclic words, first choose the set of k residual labels up to the order-140 action of the two dihedral groups. Then choose a partition of the remaining labels into isolated triples up to the stabilizer of that set. Within this representative, try all residual systems. The additional rows and partitions above range over all choices so no stabilizer restriction on them is needed. When m = 4 all labels start isolated. The generator takes the least representative by explicit group application. For k = 0,3,6 there are 158, 588, 130 placements before choosing the residual system and additions. The [producer](../searches/unit_star_rank.py) functions `specifications`, `canonical_parts` and `maps` implement this enumeration.

## Finite proof check

The [cross-check](../searches/unit_star_crosscheck.py) imports the enumeration above and the [certificate path](../certificates/unit-star-rank.json) only. It uses no quotient search or negative solver result. The following test suffices to check all cases.

1. For a required row set compute its right kernel by rational elimination. The allowed triples are all 3-multisets whose multiplicity row annihilates every kernel vector. They include S in the branch covering the tiling. They also have correct angle sum since each required row annihilates the deviations.
2. Place the three sectors of each allowed triple cyclically in sorted order, taking both signs independently on each sector. Reversing the entire configuration supplies the other cyclic order without changing its rays. At a sector i with sign h the ray towards the next sector goes to native corner i+h, and the other to i−h, cyclically within its species. Record the two signed native corners on each ray, unordered. Across that edge the record must be available with both corners advanced by their respective signs and both signs reversed. An unsigned prefilter checks just the resulting pairs of corner labels. Delete signed realizations missing any required opposite ray until stable. The positive-support argument shows that losing all realizations of any required row excludes the system.
3. For each survivor check whether a certified quotient has every vertex triple in the allowed set. If none does, write the angle variables as (angle−90°)/90°, all in (0,1). A required triple has sum one and the pentagon also sums to one. A nonzero row after exact reduction can violate the open box. Ignore identically zero rows. A triple of three distinct pentagon corners is also impossible since the other two pentagon excesses must be positive. For coefficients c and right side b of a nonzero equation one must have sum min(0,c_i) < b < sum max(0,c_i). A nonzero right side with all coefficients zero is also impossible.

4. For the one remaining case, form the transitions at each native pentagon corner in the surviving signed realizations. A transition starts with the neighboring signed corner on the preceding side, signed in the direction toward the other end of the side. It ends with the neighboring signed corner on the following side advanced to its other end with sign reversed. Thus a pentagon must give a cyclic path of five transitions. For each required star with a pentagon label, require such a path using this star at that label. A positive signed star supplies a complete host with only positive stars on it, by counting the bounded number of hosts within distance one of any zero-frequency star. This test fails at label 0 for (0,1,5) in the two partitions (015,267,38b,49a) and (04a,18b,359,267), using hex digits.

| m | Systems | Placed systems | Quotient covered | Box excluded | No pentagon |
|---|---:|---:|---:|---:|---:|
| 4 | 2,737 | 432,446 | 488 | 1 | 1 |
| 5 | 1,095 | 643,860 | 32 | 0 | 0 |
| 6 | 702 | 117,366 | 25 | 8 | 0 |

The other placed systems fail the endpoint test. The 1,193,672 systems count repeated and possibly unrealizable cases. The producer uses additional crown pruning to find witnesses, so its intermediate counters differ. Across the three lists it stores 35 four-face, one six-face and 14 eight-face records. These counts do not claim distinct geometric examples or minimal orbit sizes.

The certificate uses the [four-length encoding](obtuse-four.md). Signs give face hands, first half P and second half Q. A negative hand reverses the order of native corners starting at the same first corner. Base64 after the dot gives the partner side of each side in concatenated positively oriented face boundaries. The checker verifies a connected face graph, fixed-point-free involution and endpoint identifications with three corners per equivalence class. All lengths are equal. Each link is connected by the endpoint identifications and a circle by the side pairing. Its three sectors sum to 360° as checked above. Thus gluing gives a compact connected oriented flat surface. Its complete simply connected flat universal cover develops isometrically onto the plane. Deck transformations act freely by orientation-preserving isometries, hence by translations forming a lattice by compactness. This supplies an actual periodic tiling for each realizable input, without requiring the original tiling to use only these stars.

## Replay and next rank

The completed deterministic runs use the locked Sage and Python environment, no random choices, solver or timeout, with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_star_rank.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_star_crosscheck.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_star_cost.py

The [cost calculation](../searches/unit_star_cost.py) predicts the following size of the **m = 7 extreme-support branch alone** before independence, frequency, angle and endpoint tests. For r residual triples on k labels it uses inclusion-exclusion over j labels occurring at most once. Choose b of them appearing once. Group those b into h rows by taking the least remaining marked label with up to two others, filling the remaining places in that row by a multiset on k−j unrestricted labels. These rows are distinct because of their marked labels. Choose the remaining r−h distinct triples from the unrestricted labels. Alternating over j gives the exact raw count.

| r | k | Residual systems | Placements per system | Product |
|---|---:|---:|---:|---:|---:|
| 4 | 3 | 171 | 588 | 100,548 |
| 5 | 6 | 174,168 | 130 | 22,641,840 |
| 6 | 9 | 1,010,520 | 11 | 11,115,720 |

The same replay reports raw counts through m = 8. At rank seven the harder remaining branches include m = 6 with one extra row, m = 5 with two extra rows and m = 4 with further partitions. For these cases it should help to check whether the other triples in the candidate span can support a **positive** balance on every extra row before testing cyclic placements. The counts supply no exclusion at rank seven. The cross-check shares the combinatorial generator with the producer, so a separate audit should target the span coverage and symmetry reductions first.
