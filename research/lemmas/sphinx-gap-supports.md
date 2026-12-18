# Four reflected offsets on the triangular contact grid

18 December 2026. **Status — computer-assisted proof, independent review pending.** This extends [the gap clique analysis](../searches/sphinx-gap-cliques.md). No new plane example or novelty claim is made.

## Result

Let each directed unit edge vw of the triangular lattice carry a complex offset z and a contact v+(w−v)z. The alphabet includes the conjugates of all values used. A hub joins the six outgoing contacts at a site cyclically and is a convex hexagon or a convex pentagon with one additional flat contact. In every elementary triangle take the directed boundary edges in counterclockwise order and read the two contacts of each in traversal order. Exactly one such pair coincides, and joining consecutive contacts by straight chords gives a convex pentagon with five genuine vertices. Both cell boundaries are given counterclockwise. All hubs are mutually congruent and all pentagonal gaps are mutually congruent. Reflections are allowed.

A gap registration is the word of six offsets modulo triangle symmetries with conjugation under reflection. Hub words are identified up to cyclic shift and conjugate reversal. In a plane assembly each of these conditions suffices for a periodic alternative with **at most four sites** per repeat, hence at most twelve tiles.

* The alphabet contains at most four actual values, counting conjugates. There is no restriction on the number of hub or gap words.
* All offsets are real, without a size or sign restriction.
* There is just one gap registration, with any alphabet.

In the first two cases the assembly itself has at most two gap registrations. The conclusion about periods concerns an alternative assembly. No assumption that these polygons enforce the grid is needed. A construction using at least five offsets, some nonreal, and multiple registrations of the gap remains outside these bounds.

## Real offsets

The three diagonals joining opposite contacts at one hub have pairwise alternating endpoints and therefore meet pairwise in their relative interiors. Indeed, each diagonal passes through the polygon interior since no side can contain both of its ends, even with one extra flat point. The cyclic order puts the other two endpoints on opposite sides. Their three supporting lines are the distinct lattice axes through the site. Hence the site lies strictly inside the hub and no contact radius vanishes. All six radii have the same sign, since consecutive vectors from this interior point have positive determinant.

Every site has an incident exposed edge, since two consecutive incident edges cannot both collapse. Pose such an edge from 0 to 1 with the adjacent triangle above it. Write r,s for the endpoint radii and b,c for the outgoing radii from those same sites to the third vertex. The exposed segment runs from r to 1−s. The preceding and following contacts have imaginary parts b√3/2 and c√3/2. Strict convexity of the gap requires both b and c to have the sign of 1−r−s. Thus r and s also have this sign. Two negative endpoints contradict 1−r−s > 0. Consequently every site has positive radii, and every exposed sum is below 1. Collapsed sums equal 1, so all radii lie strictly between 0 and 1. The [hexagonal](sphinx-dual-registration.md) and [pentagonal](sphinx-flat-hubs.md) radial theorems apply.

## One gap registration

The [one-template certificate](../certificates/sphinx-sector-subsets.json) gives a positive mask contained in any viable hub support for that gap. A mask is a subset of the listed hub orbits, with a periodic array using only that subset. Its geometric realization follows from [oriented boundary cancellation](sphinx-sector-subsets.md#geometric-application). Only masks supplied with more than four sites require attention. Purely real words reduce to the previous argument. A letter absent from both the gap and its conjugate cannot occur.

The [script](../searches/sphinx_gap_supports.py) lists the nine remaining masks. In the original one-template convention even symbols are real and odd symbols are paired with their negatives. Seven masks with at most one real label and at most two conjugation orbits are excluded in the [independent audit](../reviews/sphinx-slots-independent.md#independent-one-face-check). The two remaining cases are

| Gap | Mask | Hub words |
|---|---:|---|
| 2,2,4,7,7,4 | 6 | 222222 and (−7,4,−7,4,7,4) |
| 2,5,5,2,7,7 | 5 | (−7,−7,−7,−7,−7,−7) and (−5,2,−5,2,5,2) |

In each case the constant hub is regular, so its partner has six genuine vertices of a regular hexagon. Three equally spaced occurrences of a common offset determine the circumcenter at the lattice site. The common value must be nonzero for distinct contacts. Successive rotations through 60° force the whole word to be constant, a contradiction. This deals even with the five-letter second row.

## Four values and three or more gaps

An alphabet with a nonreal value can be enlarged to four labels without changing its assembly. There are either two conjugate pairs or two real letters and a conjugate pair. For integer calculations dilate the whole construction by 2, including all offsets, and use coordinates in the basis 1, ω with ω = exp(iπ/3). Two endpoint values are complementary precisely when they sum to (2,0). Conjugation is (x,y) ↦ (x+y,−y). Write Z(r,s)=(r−s,2s), with r,s real variables. Negative odd labels are the conjugates of their positive names.

| Case | Label 2 | Label 4 | Label 3 | Label 5 |
|---|---|---|---|---|
| one | — | — | Z(1,y) | Z(u,v) |
| both | — | — | Z(1,y) | Z(1,v) |
| cross | — | — | Z(x,y) | Z(2−x,−y) |
| fixed | (1,0) | (m,0) | Z(1,y) | — |
| swap | (m,0) | (2−m,0) | Z(1,y) | — |
| LM | (m,0) | (2−m,0) | Z(x,y) | — |
| L | (1,0) | (m,0) | Z(x,y) | — |
| Z | (l,0) | (m,0) | Z(1,y) | — |

Require distinct values and exclude complementary pairs beyond the identities of each row. This exhausts the nonempty complement relations up to renaming. Complementation is single-valued, symmetric and commutes with conjugation. Two nonreal orbits may exchange with each other, or one or both may have internal exchanges. Two real values may exchange, have one fixed point, or have no complements. Mixing real and nonreal values in a complement is impossible.

Each word t=(a,d,c,f,e,b) starts with its complementary pair, on the side from 0 to 2. Its five corners are

    a, 2+ω²c, 2ω−ω²f, 2ω−ωe, ωb.

Keep the lesser of each word and (Cd,Ca,Cb,Ce,Cf,Cc), with C denoting conjugation. The other two pairs must be noncomplementary. For an ordered polygon p put A(p)=Σ det(pᵢ,pᵢ₊₁) in this basis. Then A(H)+2A(G)=8 for a hub H and a gap G. Indeed all displacements are bounded for fixed finite alphabets and the cell counts in large lattice parallelograms have only linear boundary errors, as in the [area argument](sphinx-multihub-metric.md#direct-geometric-sweep). In particular A(G)<4.

### Exact elimination

For each pair of words impose all ten squared distances and ten oriented triple determinants of their five vertices, testing each of ten dihedral bijections. Squared norm is x²+xy+y². Under reversal, determinants evaluated in the mapped index order must be negated. Requiring all increasing triples strictly positive in the original order tests convexity. Also require 4−A(G)>0 and the positive squared norms enforcing distinct labels and the absence of accidental complements.

Every expression has degree at most two. The script stores twice each coefficient, obtained by evaluating at 0, the unit vectors and all sums of two unit vectors, allowing repetition. Mixed coefficients are recovered by second differences and pure quadratic coefficients by half a second difference. Use columns for quadratic monomials, then variables, then the constant. Eliminate leading columns by integer row operations, keeping positive leading coefficients in pivot rows. Whenever a pivot row is affine, add equations obtained by multiplying it by each variable. These equations are necessary for the actual monomials. Each new pivot fills one unused column, so the procedure terminates. Reject a constant nonzero equation or a strict positivity condition reduced to a nonpositive constant. Reduction of a positivity condition uses only positive rescaling and adding multiples of equations. All other outcomes are retained, even when some free monomials might have impossible signs.

Test one representative per simultaneous letter permutation preserving conjugation and complements, and restore all images of surviving pairs. Renaming is valid since each row ranges over every valuation with its exact complement relation. Make a graph on words using these surviving pairs. Any actual support is a clique. Recursively append larger common neighbors, visiting **every** clique including nonmaximal cliques. For a support of size at least three, reduce by the same simultaneous permutations and proceed as follows.

1. Pose each word by both reflection choices and all three cyclic shifts by two. Require every initial edge pair to admit a reversed pair across the edge. For each pose take the arc from (a,d) to (b,e). Enumerate all closed walks of length six with matching spoke pairs. A walk gives a hub q of six first components, realized by the points ωⁱqᵢ. Retain the list of poses used by walks with each hub orbit. Every pose must occur on some walk, since any occurring triangle can be moved to each pose by a symmetry of the entire assembly. This test preserves the full sector including its two opposite endpoints.
2. Impose all gap congruences simultaneously against the first word with shared variables. Try every combination of dihedral bijections, rejecting branches by the same elimination.
3. For each surviving branch and each hub add its area equation. Require positive determinants on all increasing triples of contacts except cyclically consecutive triples. Indeed the only possible collinear triple is the one containing the flat contact between its neighbors. Require positive sums for each pair of consecutive-triple determinants, since at most one may vanish and none may be negative. Eliminate again, dropping impossible hubs. Every pose must still occur in the union of the surviving walk lists. No common hub congruence test is needed for this part.

| Case | Words | Pair representatives | Graph edges | Cliques of sizes 3,4,5,6 | Representatives ≥3 | Spoke coverage | Joint gap test | Branches after hubs |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| one | 210 | 5601 | 440 | 174,34,4,0 | 56 | 0 | 0 | 0 |
| both | 312 | 6190 | 212 | 40,8,0,0 | 6 | 0 | 0 | 0 |
| cross | 288 | 10506 | 252 | 48,4,0,0 | 14 | 0 | 0 | 0 |
| fixed | 273 | 18657 | 64 | 8,0,0,0 | 4 | 1 | 1 | 0 |
| swap | 300 | 11432 | 520 | 112,26,4,0 | 37 | 0 | 0 | 0 |
| LM | 196 | 4894 | 726 | 476,180,42,4 | 179 | 5 | 3 | 1 |
| L | 120 | 3630 | 145 | 20,2,0,0 | 11 | 4 | 4 | 0 |
| Z | 210 | 5601 | 488 | 170,36,4,0 | 57 | 1 | 0 | 0 |

No larger clique occurs. The only terminal branch is LM with words

    (2,4,−3,2,−3,2), (2,4,2,−3,3,2), (2,4,3,2,2,3).

Its gap equations alone have pivot rows

    x − 3y − m = 0
    ym − 2y = 0
    24y² + 28ym + 3m² − 32y − 8m + 4 = 0.

The script asserts the rows directly. Since y≠0, we obtain m=2, then y=−1 and x=−1. In the first gap, the first point is (2,0), and so is the third point 2ω−2ω². This violates strict convexity. Hence at most two gap registrations occur.

With two registrations the [two-pair result](sphinx-multihub-metric.md) and [mixed-alphabet result](../searches/sphinx-gap-cliques.md) force a single hub orbit. The [signed one-hub theorem](sphinx-chiral-hubs.md) and oriented boundary cancellation give the required repeat. A separate computation of the two-registration restriction is included in the [audit](../reviews/sphinx-gap-cliques-independent.md).

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_gap_supports.py
~~~

Python 3.12.16 integer arithmetic, no solver for the new three-or-more-word bound. No seeds, resource limits or numerical approximations. The larger symbolic theorems and their certificates are dependencies for the periodicity conclusion. The cases above exhaust their stated finite domain and no bounded absence of a periodic quotient is used.
