# Four side lengths for an obtuse pentagon and heptagon

18 December 2026. **[Independently reviewed](../reviews/obtuse-four-independent.md).**

**Theorem.** A convex pentagon A and heptagon B with all angles strictly between 90° and 180° and exactly four distinct numerical side lengths in their union, if tileable in the unrestricted problem, have a lattice tiling with 4, 6, 8, 12 or 16 tile orbits, half of each kind. The upper bound 16 is sharp.

The [five-or-more-length theorem](unrestricted-obtuse.md) supplies the following preliminary facts and the flat quotient argument. The same proof applies to four lengths. Corners cannot fill an open half-plane exactly or occur four at a vertex. Thus every contact is along whole sides and vertices are trivalent. In a square of side R, if the tile counts are m,n and the vertex count is V, then

    5m+7n = 3V + O(R)
    540m+900n = 360V + O(R).

The discrepancy comes from a bounded boundary strip. Hence m and n are of order R², m−n is O(R), and a mixed contact occurs. For lattice quotients these equations are exact, so m=n. Reflection and arbitrary congruent copies are allowed. The argument does not assume either species compulsory at the outset.

## Four-length domain

Side i starts at native vertex i. Use 0 through 4 for the A corners and 5 through b (hexadecimal) for B. Initially assign each corner its own angle variable, allowing accidental equalities. A pair of length words lists numerical equalities, with four different labels. The [producer](../searches/obtuse_four.py) uses the canonical palettes of the earlier theorem. The [cross-check](../reviews/verify_obtuse_four.py) verifies distinct canonical representatives under the 140 dihedral reindexings and first-occurrence renaming. With S denoting Stirling numbers of the second kind, the orbit sizes add to

    S(12,4) − Σ S(5,i) S(7,4−i),  i=1,2,3.

This exactly removes the disjoint length sets. A crown records at every side of a tile the neighbor species, its native side j and the relative sign s of native traversal along the side. The two exposed sides of that neighbor are j−s and j+s. Cyclically matching the exposed lengths gives the preliminary test of having a mixed crown on each species. The checker uses explicit reachability across a length word. Of 6,355 palettes, 3,275 pass, accounting for 4,423,026,625 raw pairs of mixed crowns.

## Branching on vertices

A signed star is a cyclic triple of native corner indices and placement hands, up to simultaneous reflection and reordering in reverse. Traverse the sectors so the next one abuts the direct host's outgoing side. The star encodes a transition at each of its three sectors from a neighbor record on the preceding native side to a record on the following one. For a host of hand h in this circuit, the transition uses sector positions one step back and ahead in the cyclic direction h. If the preceding sector is (p,d), its side is p when dh=1 and p−1 otherwise. If the following sector is (q,e), its side is q−1 when eh=1 and q otherwise. The relative traversal signs are −dh and −eh, since positive boundary traversals on a shared side oppose one another. All side indices wrap inside their own polygon.

The generator puts the least corner index first in positive hand and tries all orders and signs on the others. It identifies stars with identical sets of transitions. The checker also constructs every transition by filling both neighbor records independently and retrieving the records at the other two sectors. The two lists agree, with 2,312 distinct transition sets before requiring matching lengths. Retain the stars matching all three numerical lengths. At each host side and neighbor record, a transition using this record at one endpoint must have another using it at the other. Delete unsupported stars to stability. An occurrence in a tiling supplies its own support. Every corner and at least one mixed star must remain.

Put x_i=(angle_i−90°)/90°. Each x_i is strictly between 0 and 1, their sums on A and B are 1 and 3, and a star triple requires sum 1 with repetitions counted. Maintain an independent set of such equations and a set of available stars. The search covers tilings using only available stars with angles satisfying the equations, even though a periodic alternative may use other stars. These are the tests and branches.

1. Rational row reduction uses primitive integer rows. Any nonzero equation L(x)=b must have b strictly between the sum of the negative and the sum of the positive coefficients of L, including rejection of a nonzero constant contradiction. The same test applies to a linear combination eliminating a common variable of two independent rows. The earlier theorem's reflection obstruction applies when all reflected angles agree and exactly one pair of reflected side labels disagrees. Subtract the reflected closure equation to obtain a nonzero length difference times a nonzero direction difference equal to zero.
2. Remove available stars whose equations fail the row tests on addition, group the others by their primitive residual row and repeat endpoint support deletion. A zero residual is an implied equation. When any corner, or the mixed-star requirement, lacks an implied available star, choose such a requirement minimizing the number of remaining groups meeting it. Branch by adjoining the equation of one meeting group. After each child discard that group from later siblings and propagate endpoint support again. Each such child strictly increases rank. Discarding an earlier group is safe because every solution using one of its stars was already covered.
3. Otherwise try the implied stars alone. Apply the same endpoint test and build full crowns only from the surviving transitions by cyclic composition. Require reciprocal crown support to stability as in the earlier theorem. Across side i with record (t,j,s), a neighbor's crown on j must point back to i with sign s. For δ=±1, if side i+δ carries (p,k,d), the neighbor at j+δs must carry (p,k−δd,−sd). This tests the same three tiles at each endpoint. Without a supported mixed crown, any actual tiling in the current branch needs an additional nonimplied equation. In this case branch over the remaining nonzero groups as in step 2.
4. With supported mixed crowns, a previously checked or newly produced quotient using implied angle equations covers the branch. Two extra tests below handle the remaining cases. Failure of the quotient search alone never eliminates a branch. Any unsupported conclusion would be recorded as pending and prevent successful replay.

For the exceptionally large palette 00000/0010203 the endpoint test leaves only triples i78 or i88 at B corner 8, i a pentagon index, checked by assertion. A rotation of the native indices of equilateral A places that occurrence at i=0. Start two searches with the corresponding equation. The five individual A angles remain separate variables.

### Two extra tests

For 00112/0222203, equations 09a, 067 and 069 imply 6=a and 7=9 as angles. The six-side chain on B from 5 to b has palindromic lengths 022220 and turns at 6 through a. Reversing this chain gives a mirror image, since the reversed lengths agree and the reversed turns have opposite sign. Its endpoint chord closes B, so the two endpoint angles 5 and b agree as well. If 15b holds, one may therefore add 155 and use all consequent equations for a periodic alternative.

For crown counts, consider the two records on the sides flanking a side, together with the record on that side and its host and index. These data have a unique reversed description from the neighboring tile, by the reciprocal formula. For a tiling using only the currently implied supported crowns, count each crown in large squares. Divide by the A count and take a converging subsequence of the finite vector. The resulting nonnegative weights sum to 1 on each species. For each such description the total weighted occurrence count must equal that of the reversed description, by pairing the two sides of each interior contact and discarding O(R) boundary discrepancies. An echelon row in this augmented system forcing a nonnegative expression equal to a negative number, or conversely, excludes that support. This only triggers the additional-equation branch of step 3. Stars absent from this support may still become legal in smaller angle spaces.

## Positive certificates

The [certificate](../certificates/obtuse-four.json) has one entry for each palette with positive quotient records. Each string starts with face hands in order, half A then half B. The portion after the dot is base64 for one byte per side giving its partner index in the concatenated list of positively traversed face sides. A negative hand reverses the side word and reverses the corner word while keeping vertex 0 first. A periodic alternative is accepted only after checking a fixed-point-free pairing of equal lengths, connected face adjacency, and three-corner links with implied sum 360°. The checker merges identified endpoints independently and compares the complete star requirements. A candidate may have no realizable metric, or more than one candidate may cover the same metric.

Small quotients are found by side matching. A second [search](../searches/obtuse_four_lift.py) propagates deterministic crowns with hand and symbolic heading. It tries subsets of small crown lists and identifies identical states modulo translation. Its limits of 10 input crowns and 48 explored faces serve only to find witnesses. All returned pairings undergo the same positive checks. Glue the positively oriented disks by reversing boundary orientation. The links are circles of total angle 360° and the paired sides have equal lengths. The result is a compact oriented flat surface. The universal cover develops isometrically onto the plane by completeness, and free orientation-preserving deck isometries must be translations. Compactness gives a rank-two lattice. This argument uses any exact input metric satisfying the implied equations.

The complete run visits 1,148,039 recursive nodes. It records 553,905 early endpoint or coverage failures, 38,320 reflection rejections, 11 extra two-row contradictions, 6 uses of the palindromic chain, 3 uses of the crown frequency test and 105,279 reuses of a known quotient. These counters overlap and omit intermediate branching nodes. It leaves no pending space. The 1,445 palettes with positive records account for 3,542 quotients.

| Faces | 4 | 6 | 8 | 12 | 16 |
|---|---:|---:|---:|---:|---:|
| Records | 2,351 | 48 | 1,119 | 2 | 22 |

## Exact construction attaining 16

The [cubic replay](../searches/obtuse_four_cubic.py) and [drawing record](../certificates/obtuse-four-cubic.json) use words 01023/0022122. Let t be the unique root in (1.84,1.85) of

    800t³ + 660t² − 3011t − 1680 = 0.

Write U(s)=(1−s²+2is)/(1+s²), and a=U(5/4), b=U(5/2), c=U(t). In the following formulas letters stand for complex numbers, independently of the hexadecimal labels. The unit complex numbers for the interior angles are

    A   a, 1/(ab), −b/(ac), a, c
    B   a, 1/a², a, 1/c², −c/b, b, c.

Each lies in the open second quadrant. Begin the first side horizontally at the origin. Multiply by minus the conjugate of the corresponding unit at each subsequent vertex to turn. The two closures, with real and imaginary parts separated, are four linear equations over Q(t) on the four lengths. The kernel is one-dimensional and scaling label 0 to length 1 yields the positive distinct coefficients given in increasing powers of t in the record. The replay verifies strict convexity against each supporting side. Product one tests the vertex sums exactly because all three angles are strictly obtuse. The certificate gives a connected orientable quotient of 16 faces with the required sums. The replay develops it, computes two period vectors with determinant equal to the full area, and checks that every side identification uses an integer combination of those vectors.

There are initially 6 and 21 length- and angle-compatible crowns. Reciprocal deletion leaves 4 and 2, then 2 and 2. In the following table a signed index denotes the neighboring side, with the sign giving the relative traversal.

| Crown | Records |
|---|---|
| A0 | −5 −9 −2 −8 +4 |
| A1 | +6 −9 +5 +7 +4 |
| B0 | −0 +0 +a +b −1 +7 −a |
| B1 | +2 −6 +3 −3 −1 −b +8 |

For any lattice tiling choose a native identification per tile orbit and extend by translations. In the table each side determines a unique reciprocal crown. Together with the tile hand d, the record sign s forces the neighbor hand −sd. The replay checks that the eight signed crowns are connected by these transitions. Each transition is a bijection on occurrences of its two states, since crossing the specified neighboring side in reverse also gives a unique state. Thus all eight occur equally often in a translation cell. In A0 the record −2 on side 2 pairs that state to itself by half-turn, preserving hand. A half-turn cannot identify these tiles by translation with the same native labeling. In particular this pairing is fixed-point-free on tile orbits, so the common multiplicity is even. At least 16 faces are necessary.

## Second exact construction attaining 12 as its own minimum

The [cyclotomic replay](../searches/obtuse_four_motif.py) and [drawing record](../certificates/obtuse-four-motif.json) use 00112/0222203 with angles in units of 7.5° equal to (13,14,16,16,13) and (17,19,16,16,16,19,17). Lengths are given in increasing powers of exp(2πi/48), with the same direction convention. The replay verifies positive distinct closure, strict convexity and all potentially intersecting translated polygons for the 12-face quotient. All eight compatible A crowns force corner 3 in a triple of three copies of itself. Thus the A count is divisible by three. Label 3 occurs on only one B side and nowhere else, so B counts are even by pairing that side. The equal species counts imply the stated minimum.

## Scope and replay

Linux x86-64, repository-locked Sage and Python, assertions enabled, deterministic four-worker sweep, no solver seed or timeout. Earlier exploratory runs, including interrupted duplicates and floating-point probes for candidate parameters, are discarded reconnaissance. No proof step uses them. All searches are complete within the indicated proof domains. The original cross-check verifies finite inputs and outputs. The [independent angular check](../reviews/obtuse_four_oriented.py) and [metric and minima check](../reviews/obtuse_four_minima.py) use the certificates without importing the producer.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_four.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_four.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_four_cubic.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_four_motif.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_four_oriented.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_four_minima.py
```

This covers continuous length and angle parameters within the four-length domain. Existence of a periodic alternative does not imply periodicity of every tiling. Other polygons, nonobtuse angles, and at most three numerical lengths are outside this result. No literature priority is asserted.
