# Which construction and angle results survive the priority check?

19 December 2026. This extends the [18 December comparison](results-priority-2026-12-18.md)
and [angle notes](website-2026-12-19.md). The recommendations concern
Results. The atlas can illustrate a known construction with credit. The
search found two closer arithmetic precedents and an earlier approximation
criterion. No priority claim follows for the remaining statements.

## Golden stripes

**Remove the arithmetic demonstration as a result.** Even the explicit
horizontal and vertical flows in the [hexagon construction](../searches/golden-stripe-hexagons.md)
are specializations of [Kari, Labbé & Mostert, Theorem 8.1, pp. 33–36](https://arxiv.org/pdf/2606.24693#page=35).
Their theorem constructs striped Wang tiles for integer vector data and
any solution of their density equations. Choose first components
`(A₁,B₁,C₁,D₁) = (−1,−1,0,1)` and second components `(0,1,−1,0)`.
The expressions in (1.1) are then `xy+x−1` and `y−x`, an invertible
change of the two equations for Ammann’s tiles on p. 3.

Set both densities to α = (√5−1)/2 and the initial row value to zero.
Write pⱼ = ⌊jα⌋ and bⱼ = pⱼ₊₁−pⱼ. Equations (8.2) and (8.6) give the
paper’s row parameter Yⱼ = α(j+pⱼ)−j. Thus ⌊iYⱼ⌋ = K(i,j)−ij, with K
the project’s integer floor function ⌊αi(j+pⱼ)⌋. Substitution in
(8.1), (8.10) and (8.11) gives

    cᵢⱼ = pᵢ(1+bⱼ) − Δ₂K = F−2
    balᵢ(Yⱼ) = Δ₁K − j = G−1.

Here cᵢⱼ denotes the paper’s first carry. The project’s separate diagonal
carry implements the other equation. This comparison does not equate
the full local rule sets.

**Geometric result worth distinguishing.** The project moves the support
lines of clipped rectangles so width plus height detects stripe crossings.
For every allowed bounded flow and the specified box inequalities, the
two totals require at least three congruence classes. Keep only if showing
this obstruction. The cited arithmetic does not give that geometric bound.
The chosen arrangement has no period. Shape-only enforcement remains unproved.

## Multiplying rows

**Remove the row dynamics as a result.** [Kari, §§2–3, Propositions 1–2](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4)
uses multiplication by 2 and 2/3, balanced floor differences and carries.
On [2/3,2) choose doubling below 1 and multiplication by 2/3 elsewhere.
The two images partition this interval. In coordinates α = 3x/2 this
is exactly the [project map](../searches/multiplier-junctions.md) on
[1,3) with threshold 3/2. For multiplier n/m the project's carry is
m times Kari’s state evaluated at the rescaled slope. This rescaling
changes the digit alphabet. The second test, with multipliers 2 and 1/3,
also has precedent. Divide its parameter by 3 to recover the Kari–Culik
row averages on [1/3,2), as in [Siefken, pp. 7–8, Proposition 7](https://arxiv.org/pdf/1410.1572#page=7).
[Culik’s original machines, pp. 247–248](https://www.sciencedirect.com/science/article/pii/S0012365X96001185/pdf#page=3)
read in the reverse direction, multiplying by 3 and 1/2.

**Geometric result worth distinguishing.** For the seven specified binary
corner words with fixed split offsets, two pentagons and two hexagons are
necessary and sufficient. The separate exhaustive test forces a periodic
alternative for every assignment of the tested carry labels to either
diagonal or no split, even after dissections confined to whole cells.
These are restricted geometric statements. A repeating hexagon alone
already defeats the displayed proposal. The four-shape bound has no
generality outside that template.

## Sphinx

**Keep the explicit periodic witness and its consequence.** The substitution,
nonperiodic hierarchy and periodic pairing are established background.
[Lee & Moody, §5](https://arxiv.org/pdf/math/0002019#page=15) obtain regular
model sets using a lattice substitution. Such a description does not itself
verify every neighborhood of a periodic candidate. [Goodman-Strauss,
pp. 1–4](https://arxiv.org/pdf/1608.07168) enforces the hierarchy with
additional colors. The proof does not require the colors to be locally
recoverable from the uncolored source.

The method of checking a periodic seed and substituting it is older.
[Beckus, Theorem 6.2.3 and Proposition 6.2.7, pp. 185–187](https://arxiv.org/pdf/1610.05894#page=193)
treats primitive block substitutions with aperiodic subshift. A periodic
configuration whose blocks on a fixed domain containing the binary cube
are legal suffices for periodic approximation. The proposition tests
four translates of a repeated 2×2 block. [Band, Beckus, Pogorzelski &
Tenenbaum, Theorem 2.14 and Corollaries 2.16–17](https://arxiv.org/pdf/2408.09282#page=13)
give a more general lattice criterion and examples where approximation fails.

The [project certificate](../lemmas/sphinx-periodic-approximants.md)
supplies the missing geometric input for this source. All six vertex
neighborhoods of a two-Sphinx repeat occur by translation in one fourth-order
patch. Inflation then copies every view of any chosen finite radius, including
any fixed depth of parent data, into the nested source. The repeat may depend
on the radius. Consequently every deterministic bounded local recut into
finitely many polygon types permits a doubly periodic alternative. The
[triangle and trapezoid check](../lemmas/sphinx-triangle-trapezoid-plane.md)
illustrates recognition after cutting, without establishing enforcement.

## Pentagons and hexagons

* **Keep the [two-angle pentagon theorem](../lemmas/two-angle-pentagon-pairs.md).**
  [Zhu & Wang, pp. 1–3, Theorem 1.1 and Lemma 2.1](https://arxiv.org/pdf/2612.10328#page=2)
  fix equal-area circumscribed Cairo and prismatic pentagons, prove mixed
  tilings have whole-edge contacts and classify doubly periodic mixed symmetry
  groups. In the difficult project case both pentagons have separated right
  angles, with arbitrary lengths. The conclusion guarantees some doubly
  periodic alternative whenever tileable, allowing omission and partial contacts.
* **Keep the [three-angle finite reduction](../lemmas/three-angle-pentagon-finite-reduction.md).**
  [Rao, §§1–4](https://arxiv.org/pdf/1708.00274) supplies the computer-assisted
  monohedral implication and a finite angle search for one shape. This audit
  did not rerun it. [Džuklevski, §3.2](https://arxiv.org/pdf/2612.06357#page=14)
  distinguishes unbounded protoset size from fixed cardinality. Neither gives
  the project’s transfer of tilability and periodic alternatives through a
  finite set of length comparisons. The cutoff of 75 counts terms on each
  side of a comparison. The algebraic list remains unbuilt and unclassified.
* **Keep the [opposite right angle theorem](../lemmas/opposite-mark-mixed.md).**
  [Frettlöh, Glazyrin & Lángi, Corollary 1](https://arxiv.org/pdf/1911.12752#page=2)
  already imply finitely many T-junctions for any such pair by normality.
  [Zhu, Wang & Yan, Main Theorem](https://arxiv.org/pdf/2508.01404#page=4)
  treat congruent hexagons with at least three tiles at every vertex.
  The project guarantees a doubly periodic alternative with at most twelve
  tiles per repeat for two shapes with those opposite right angles. No
  sharpness claim.

## Search boundary

Web search and the arXiv literature index, 19 December 2026. Primary
passages inspected are linked above. Representative literal queries were

* `Ammann wang tiles quadratic irrational cancellation flows geometric realization "hexagons" Fibonacci product honeycomb side lengths`
* `"convex hexagons" "Kari" Wang tiles geometric polygon tiling multiplier rows vertex splitting`
* `Kari Culik tiling rows "2/3" interval [1,3) tiling floor carry Sturmian binary projection Beatty shifts`
* `"Anderson-Putnam" "Sphinx" tiling torus periodic legal substitution collar periodic approximability`
* `periodic approximation Sphinx substitutions strongly aperiodic limit periodic subshifts`
* `"dihedral tilings" pentagonal tilings two prototiles noncongruent convex pentagons angle combinations pentagons plane Cairo`
* `convex polygons aperiodic pair pentagons two prototiles three angles tiling plane algebraic decidability`
* `two convex hexagons tiling plane mixed hexagonal tilings prototile periodicity`

I found no earlier proof of the specific geometric statements recommended
for retention. This selective check cannot exclude earlier work under other
terminology, in books, unpublished notes, other languages or unindexed papers.
