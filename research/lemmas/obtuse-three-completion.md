# Further three-length palettes and two exact periodic examples

18 December 2026. **Adversarially reviewed with the correction at 217.** The [continuation review](../reviews/obtuse-three-completion-hostile.md) confirms the unaffected scope and identifies the original defect. The [terminal audit](../reviews/obtuse_three_final_audit.md) confirms the replacement at 217. The [clean replay supplement](../reviews/obtuse-three-replay-supplement.md) confirms the remaining producer replays.

Use the [three-length hypotheses](obtuse-three.md) and [frequency continuation](obtuse-three-balance.md). The two shapes are a pentagon A and heptagon B, both strictly obtuse with genuine vertices, using exactly three numerical lengths altogether. Both hands and all contacts are permitted. Refer to a length word pair by its zero-based index in the [274-row list](../certificates/obtuse-three-tail.json). This continuation shows that for 29 further pairs of words, plane tilability implies a lattice tiling with 4, 6, 8, 12 or 16 faces per translation cell. The cumulative total is 1,236 of 1,239 shared palettes. The outstanding indices at this stage are 270, 271 and 272, addressed by the [final continuation](obtuse-three-final.md). No novelty claim is made. These results leave the unrestricted problem open.

## Two periodic constructions

Lengths p,q,r have labels 0,1,2. The global vertex indices are 01234 for A and 56789ab for B. Side i starts at vertex i. Use excess angles E equal to the interior angle minus 90°, in degrees. To give exact vertices start each polygon at zero heading east, step by its stated lengths, and turn left by 90°−E on entering each subsequent vertex. The positive turns total 360° for each polygon. With positive lengths, closure then gives strict convexity. Indeed the signed transverse position relative to any side increases and then decreases back to zero in one traversal.

### Index 197, four faces

For t in a neighborhood of 36° take

    A  00011     E = (t−30, 30, 30, t−30, 90−2t)
    B  0000121   E = (90−t, 30, 30, 30, 90−t, t, t)
    p = 1,  q = 1/cos t,  r = √3−2 tan t.

In A orient the last two sides at −t,t. The first three headings are 120°,180°,240°, giving sum −2. In B orient the r edge at zero. The q headings are ±(90°−t) and the four p headings are 90°,150°,210°,270°. This gives closure. Positivity, strict angle bounds and distinct lengths at 36° persist near it. The [four-face code](../certificates/obtuse-three-additional.json) uses only the triples 019, 278, 356 and 4ab, whose excess sums are identically 90°. The [displayed member](../certificates/obtuse-three-197.json) uses 36°.

### Index 267, minimum twelve faces

Take

    A  00011     E = (20, 10, 10, 20, 30)
    B  0000002   E = (40, 50, 30, 30, 30, 50, 40)
    p = 1,  q = (1+2 cos 80°)/√3,  r = √3−2 sin 40°.

Orient the last two A edges at ±30°. The other headings are 100°,180°,260°, giving closure. In B the headings are 0°,40°,100°,160°,220°,260°,310°. The middle four p edges sum to √3 in direction 130°, while the first and sixth sum to 2 sin 40° in direction 310°. This proves the other closure. The [all-direct twelve-face code](../certificates/obtuse-three-additional.json) gives the [displayed lattice](../certificates/obtuse-three-267.json).

Strict obtuseness forces trivalent whole-edge contacts by the earlier argument. In any tiling every copy of A has a corner between its two q sides. The other incident tiles there must be A, since no B has this length. Their corners at q endpoints have excess at most 30°, attained only between the two q sides. The two remaining excesses must sum to 60°, so every such vertex uses three copies of the designated corner. Each lattice cell therefore contains a multiple of three A faces by counting vertex incidences. Each B has a unique r side, all paired to another B, so the number of B faces is even. Such a pairing cannot pair a side to its translate in its own orbit since it reverses boundary traversal. The counts in a cell are equal and positive, so each is at least six. This proves minimality.

The [geometry replay](../searches/obtuse_three_197.py) uses the 180th cyclotomic field. It checks distinct positive lengths, exact closures, strict side support, a connected development with every paired endpoint matching modulo integral lattice offsets, and area equal to the period determinant. Its decimal output is only for drawing. An optional catalog comparison found no matching pentagon signature among the 664 earlier lattice records at the time of generation. It compares all ten intervertex distances divided by the largest one, sorted, with tolerance 10⁻⁵. This check is editorial and has no mathematical role. The four additional nonlattice atlas entries use other constructions.

## Four completed rows left pending by the previous calculation

The [independent row and link script](../reviews/obtuse_three_last_metrics.py) works directly from the 171 pending paths at these four indices. The affine equations are the two polygon sums and the listed triple sums. The following restrictions are verified as row-space inclusions, ignoring any further equations from closure.

* **140, words 00121 and 0000111.** Put d=E₀−E₂ and f=E₃−E₄. In every pending space d=±f. By the [pentagon reflection argument](obtuse-three.md) this forces d=f=0. The links of a single eight-face cell use 057, 168, 29a and 34b, all implied after this restriction.
* **141, words 00001 and 0111102.** Up to reversing A about its last side the excesses of A are (u−30, 90−2u, u−v, 30, v), where 30°<u<45° and 0<v<u. Orient the last side at zero. The four equal sides have headings 120°−u, 120°+u, 210°+v, 270°+v. Their transverse sum divided by √3 times the common length is cos u−cos(30°−v), strictly negative since |30°−v|<30°.
* **144, words 00011 and 0111102.** Here E₇=E₉ and E₅+E₆=Eₐ+E_b. Orient the unique final B side at zero. Among the four equal q sides, the first and last have opposite signed headings by the sum relation, and the middle two do also by E₇=E₉. Thus the remaining two p headings 90°−E₅ and −(90°−E_b) must have sines summing to zero. This implies E₅=E_b. An eight-face cell uses 016, 25b, 38a and 479, all now implied.
* **198, words 00112 and 0000002.** Write E₅=E_b=60°+d. Up to reversing B about its last side, the five intervening excesses are in the table. The first two cases have d=E₀>0 and the third has d=−E₀<0. Let a=30°, b=30°+2d, c=30°−2d. Orient the last edge west, so the first and sixth headings are −150°−d and 150°+d. The table gives the other four equal-side headings.

| Intervening excesses | Headings | Failure |
|---|---|---|
| a,c,a,b,c | −90°−d, −30°+d, 30°+d, 90°−d | Transverse sum √3 sin d in units of p |
| c,b,c,a,a | −90°+d, −30°−d, 30°+d, 90°+d | East component of all six is 2 cos(30°+d)−2 cos(30°−d)<0 in units of p |
| a−d,a,a,a+d,c | −90°, −30°, 30°, 90°−d | Transverse sum cos d−1 in units of p |

## Refining the remaining 28 searches

The [simplex pass](../searches/obtuse_three_simplex.py) and [order pass](../searches/obtuse_three_order.py) inherit signed-star enumeration, positive-frequency support, angle branching, chain equations, crown reciprocity and quotient verification from the [previous proof](obtuse-three-balance.md). In this section x=E/90. For any row of the angle system, the contribution from A is a strict convex combination of the five A coefficients, since A has sum one. The contribution from B is between the sums of the three smallest and three largest B coefficients, since B has sum three and entries in (0,1). This follows by transferring mass between two unequal coefficients until one coordinate reaches zero or one, then continuing to a vertex. The bounds are strict unless all seven coefficients agree. The simplex pass uses the sum of those two ranges including an endpoint only when the whole range is a singleton. This is a necessary test also on rows obtained by eliminating a variable between two equations.

Let α,β,γ be the limiting frequencies per A of AAA,AAB,ABB. We have 3α+2β+γ=5 and the total frequency of all stars is four. Thus some AAA or AAB star has positive frequency. Both passes require this. If A is equilateral, let k be the number of B sides of its length and h the number of B corners between two such sides. Counting the two unlike seams at each mixed vertex and the two ends of each such seam gives β+γ≤k. Also β≤h. So 3α≥5−k−h. For k+h≤4 an AAA star is required.

### Ordering an equilateral pentagon

For an equilateral A handle the regular case by the [regular-pentagon result](regular-multiple.md). If all five excesses are fixed rationals in the angle system, closure forces regularity by the [five-direction argument](rational-equilateral-heptagons.md), independently of any hypothesis on B beyond those imposed here. Hence the remaining pass may assume A nonregular.

For cyclic i put d=Eᵢ−Eᵢ₊₂ and f=Eᵢ₊₃−Eᵢ₊₄. Orient the two edges starting at i and i+1 so their mean heading is zero. The two starting at i+2 and i+4 have positive resultant magnitude and mean heading 180°+d/2, by adding the successive turns. The intervening side has heading 180°+(d−f)/2. The separation of the two outer headings through that intervening side is less than 180° by strict obtuseness. Transverse balance therefore says that d and d−f are either both zero or have opposite signs. Thus d,f have the same sign including zeros, and when nonzero |d|<|f|.

The order pass checks all assignments of ranks 0 through 4 using an initial segment of the ranks, ties permitted. Exactly 21 satisfy these five sign equalities. Up to cyclic rotation and reversal the ranks in native index order can be taken as 00000, 01102, 02112 or 03214. In particular we may take

    x₀ ≤ x₃ ≤ x₂ ≤ x₁ ≤ x₄.

This replaces the arbitrary mixed-seam anchor of the earlier pass on A, keeping all ordinary corner and mixed-star obligations. Both orientations of every tile remain legal. Write g₁,…,g₄ for the four successive differences in this sorted list. Taking i=3 and i=4 above gives g₁≤g₃ and g₄≤g₂. In each comparison equality is possible only when both sides vanish, and either vanishes exactly when the other does. Use nonnegative coordinates

    (t₀,t₁,t₂,t₃,t₄) = (x₀, g₁, g₂−g₄, g₃−g₁, g₄).

Their normalizing equation is 5t₀+6t₁+3t₂+2t₃+4t₄=1. Each row on A is a weighted mean of the five values obtained at the simplex vertices. The code scales those values by 60. To attain an extremum the t₀ vertex must have that value since t₀>0. Also either both t₁,t₃ vertices or both t₂,t₄ vertices must have it by nonregularity and the strict gap comparisons. The endpoint test enforces these necessary conditions when the B contribution is constant.

### Correction for index 217

An AAA triple must repeat a native label since three distinct native angles have excess sum less than one. The initial order pass further required a positive 114 star when k+h≤3. The justification by subtracting an iij equation from the pentagon sum applies only to i≠j. In the case iii it gives twice the repeated excess as the sum of the four other excesses, with no strict comparison to each of those four. In particular 111 needs separate treatment. The [hostile review](../reviews/obtuse-three-completion-hostile.md) gives an explicit pentagon demonstrating the failed strict comparison. We withdraw this requirement from the proof.

Among the eleven equilateral rows in the order pass, **only index 217** has k+h≤3. The [replacement pass](../searches/obtuse_three_217.py) repeats that row from scratch, removing the 114 mask before any search. It retains the justified requirement of some AAA star for k+h≤4. The [replacement record](../certificates/obtuse-three-217.json) supersedes the original row of the order batch. It closes the nonregular case with 13,460 visits, including 723 angular visits, 17 rational-angle exits, no crown calls and no pending paths. The regular case is handled separately as above. No other row depends on this extra requirement.

## Later pending paths

The [supplemental producer](../searches/obtuse_three_twelve.py) groups the paths after row reduction and the symmetric-chain implication of the previous proof. A second [verifier](../reviews/verify_obtuse_three_completion.py) starts from the paths themselves, recomputes rational row spaces, detects axes afresh, and verifies all positive and negative outcomes. Its link routine uses the orientation and binary side pairing from the [balance verifier](../reviews/verify_obtuse_three_balance.py). For each additional code the cells are ordered with A first and B second. A sign gives the hand and the decoded bytes give the side mates in face order. Reversal of boundary traversal, equal labels, connectivity, a length-three cycle of corners at each vertex and all required angle sums are tested. The resulting compact flat oriented surface develops by its universal cover to a lattice tiling as in the original proof. The code need only work on every actual metric of its indicated space.

* **197.** All 167 paths force, up to reversing A about corner 4, excesses (t−v, 30, v, t−30, 90−2t). Thus 30°<t<45° and 0<v<t. Orient the q sides at −t,t. The three p headings are 90°+v,150°+v,240°. Their transverse sum vanishes exactly when cos(30°+v)=1/2, forcing v=30°. The remaining B symmetry follows by the chain rule on 0000121. The single four-face certificate applies. Direct row reduction after these implications gives the family above.
* **266, words 00001 and 0000102.** All 686 paths collapse from 19 to 13 affine spaces after the chain rule. Three distinct sixteen-face certificates cover them. Each uses eight direct A, four direct B and four reflected B. This targets a hand pattern the earlier fixed search omitted.
* **267.** Of 1,674 paths, 1,389 have twelve-face certificates with either all direct tiles or half of the A faces reflected. The other paths reduce to fixed angles. In 271 of them the six p headings on B sum to a vector nonparallel to the last edge. The verifier divides the vector sum by the last unit heading and tests inequality to its complex conjugate in the 360th cyclotomic field. This excludes every positive metric on these paths.
* **The final 14 paths of 267.** The forced A excesses are (6,1,1,6,7) in units of 90°/21. B has (10,9,9,9,9,11,6) or its reversal in the same units. At any vertex the total is 21. Give B corners of excess 10 and 11 weights 1 and 2, respectively. All other B weights are zero. Every triple of sum 21 that contains an A corner of excess 1 must use two 10s or a 9 and an 11, and cannot contain two 1s. Thus each copy of A demands weight four, while each B supplies only three. Equivalently, summing this inequality over signed star frequencies would give 4≤3. The verifier tests the inequality on all triples including multiplicity without requiring side agreement.
* **268.** Four formal 24-face codes occur in the completed sweep. They all force heptagon excesses (40,50,50,30,50,20,30) up to reversing about corner b. This is the [impossible direction sum](../reviews/obtuse-three-balance-independent.md) of the earlier incomplete prefix. Thus none increases the cell bound.
* **272, incomplete.** All 347 pending visits in the latest prefix have sixteen-face certificates with the same hand pattern as 266. Four formal 24-face codes in this prefix are impossible. In word 00001 the forced pentagon excesses up to reversal about the last side are (30+u,30,30−2u,3u−30,30−2u), so 10°<u<15°. Orient that side at zero. The p headings 60°−u,120°−u,180°+u,300°−2u give transverse sum √3 cos u−sin u−sin(60°+2u) per unit length. The first two terms together exceed √3 cos 15°−sin 15°=√2. Closure is impossible. No assertion follows past the visit bound.

## Computation and restart

The following passes run in the locked Linux environment with assertions enabled, no random choices or solver tolerances, no wall-time limits and no memory stop. Each new pass starts its indexed words afresh. A visit cap N stops a search before visit N+1. A ring cap R stops it before materializing more than R crowns at any one call. The extra quotient pass has no such caps, uses the four- and twelve-face hand patterns above for 197 and 267, and the sixteen-face pattern for 266 and 272. It tries the first twelve-face pattern before the second. Its unsuccessful searches have no logical role. Earlier exploratory hand choices and preliminary crown inspections are discarded.

| Pass | Domain | Workers | N | R | Actual visits |
|---|---|---:|---:|---:|---:|
| [Simplex](../certificates/obtuse-three-simplex.jsonl) | 17 unfinished rows with A nonequilateral | 5 | 350,000 | 8,192 | 1,806,443 |
| [Order](../certificates/obtuse-three-order.jsonl) | 11 unfinished rows with A equilateral | 4 | 350,000 | 8,192 | 1,748,498 |
| [217 replacement](../certificates/obtuse-three-217.json) | 00000 and 0012221, superseding 667 visits in Order | 1 | 350,000 | 8,192 | 13,460 |
| [Rings](../certificates/obtuse-three-rings.jsonl) | 191,212,263,270 | 4 | 750,000 | 24,576 | 829,854 |
| [Extended](../certificates/obtuse-three-extended.jsonl) | 191,263 and 261,264,271,272,273 | 7 | 350,000 for 191,263 and 1,000,000 otherwise | 65,536 for 191,263 and 8,192 otherwise | 4,140,618 |

Including the four old completed rows and supplemental codes, the 29 covered rows have 162, 3, 294, 16 and 70 records for 4, 6, 8, 12 and 16 faces respectively after excluding 268's impossible 24-face codes. These are formal conditional gluings. The two examples above have separate exact realizations. Positive certificates and path reductions have an independent arithmetic checker. Coverage of the branching still depends on the producers. To replay use

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_simplex.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_order.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_217.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_rings.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_extended.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_twelve.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_last_metrics.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three_completion.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_197.py --catalog
```

All seven searches or geometry generators used `--write` for generation. The four multirow batch passes append records by missing index if invoked in write mode. Existing indices are skipped even when incomplete. For a changed method choose a new target. For a fresh restart from the beginning of each residual palette use [extended job](../searches/obtuse_three_extended.py) with a fresh budget table and output path, adding 270 from the simplex data. The saved per-palette status records include the partial pending paths and quotient lists. No mid-tree state is serialized.

| Index | Words | Binding limit | Angular visits | Largest ring count | Next test |
|---|---|---:|---:|---:|---|
| 270 | 00102, 0000000 | 750,000 visits | 285,676 | 2,272 | Anchor the equilateral heptagon by its largest corner and test cyclic order implications before the angular handoff. No pending spaces in the prefix. |
| 271 | 00000, 0001002 | 1,000,000 visits | 105,595 | 580 | Split the three nonregular pentagon order types before signed selection to propagate reflection equalities and strict gap constraints. No pending spaces in the prefix. |
| 272 | 00001, 0000002 | 1,000,000 visits | 159,439 | 2,554 | Cache the extra sixteen-face codes from the outset. All eleven raw pending spaces of the prefix are covered after reflection. Apply the 24-face rejection above to any repeated codes. |

An unrestricted aperiodic pair would still require real metrics, a plane tiling and an exclusion of every periodic alternative. None of the three stopped searches gives evidence of those properties.
