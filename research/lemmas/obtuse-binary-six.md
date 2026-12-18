# Sparse unit contacts force trios of equilateral pentagons

18 December 2026. **[Adversarially reviewed](../reviews/junction-binary-independent.md)** for the bound, equality classification and exact example.

Let P be a convex unit-sided pentagon and Q a convex heptagon. Every angle is strictly between 90° and 180°. Let k count the unit sides of Q and h the vertices where two unit sides meet. All contacts and reflections are allowed and a tiling may omit a shape in principle.

**Theorem.** A plane tiling requires k+2h ≥ 5. At equality the following conditions are necessary and sufficient, using independent cyclic starting positions and traversals. Side i starts at vertex i. Denote the angles by pᵢ and qᵢ in degrees.

* The unit sides of Q are exactly 0,1,4. Sides 2 and 3 have equal lengths, as do sides 5 and 6.
* p₁ = q₃ = q₆ = 120.
* p₀ + p₂ + q₁ = p₃ + q₀ + q₅ = p₄ + q₂ + q₄ = 360.

At equality there is a six-face translation cell and every translation cell contains a multiple of six faces. There is no restriction on the other numerical lengths of Q. In particular, of the [two-length words](obtuse-two-short.md) with P = 00000, this excludes 0101011, 0011111 and 0010111, and classifies 0011011. The conclusion concerns periodic alternatives, without asserting periodicity for every tiling.

## No edge joins two PPP vertices

Strict obtuseness forces trivalent whole-edge contacts. A side interior at a vertex would leave a half-turn, impossible for any number of strictly obtuse corners. A full turn needs precisely three corners. Use fixed native indices even for symmetric tiles. Write xᵢ=pᵢ−90, so the five x values are positive with sum 90. A vertex of three P tiles (PPP) also has excess sum 90, ruling out three distinct indices.

Suppose index i occurs at least twice there. Write x=xᵢ, so x≤45. **Neither native neighbor of i has excess at least 90−2x.** Indeed, if one did, the sum y of excesses at i+2 and i−2 would be strictly less than x by positivity at the other neighbor. Group the two directed edges incident to i, the two edges immediately beyond them, and the remaining single edge in the closure equation. The first pair has resultant length 2 sin(45°+x/2). The headings of the second pair differ by the two exterior turns at i±2 along the complementary arc, hence by 180°−y. Their resultant has length 2 sin(y/2). But

    2 sin(45°+x/2) − 2 sin(x/2)
      = 4 sin(22.5°) cos(22.5°+x/2)
      ≥ 4 sin(22.5°) cos(45°) > 1,

contradicting closure by the triangle inequality.

If an edge joined two PPP vertices, let i and j be their repeated indices, with xᵢ≤xⱼ after choosing the first endpoint. If i=j, both incident tiles have corner i or the third index at the first end, and at least one must have corner i at the other end. This is impossible by the neighbor exclusion and distinct native endpoints of a side. For i≠j, when the first triple is iii, xᵢ=30 and xⱼ≥30, also impossible. Otherwise its third index must be j, since a further distinct index of excess ≥xᵢ would exhaust the pentagon sum without using every corner. At least one of the two tiles must reach j at the other end, again impossible. This proves the assertion.

## Counts and equality

Count vertices and tiles in expanding squares. Finite diameters and positive areas give O(R) tiles in a bounded-width boundary strip of a square of side R. The sums of incidences and angles give

    5P + 7Q = 3V + O(R),     540P + 900Q = 360V + O(R).

Thus P and Q counts differ by O(R) and both have quadratic growth. Normalize by the number of P tiles and take a simultaneous subsequential limit of frequencies of all finite local configurations used below. There are finitely many of each bounded radius up to isometry since sides match fully. Configurations of positive frequency have positive extensions to any fixed larger radius by finiteness. Counts at opposite ends of a seam agree in the limit.

Let α,β,γ denote the frequencies of PPP, PPQ, PQQ vertices. Then

    5 = 3α + 2β + γ,    3α ≤ β,    β ≤ h,    β + γ ≤ k.

The first inequality holds because the three edges leaving a PPP vertex all end at PPQ, and each PPQ has only one PP edge. The next bounds count compatible Q corners and mixed edges respectively. Thus 5≤2β+(β+γ)≤2h+k. For any translation cell the counts are exact without limits.

At equality every bound is attained. The only possible integers are k=3 and h=1, since five unit sides on a seven-cycle cannot be isolated and a single unit cannot form two adjacent pairs. Then α=1/3, β=1, γ=2. This gives the divisibility assertion for translation cells. Work only with positive configurations from now on. Every PP edge has one PPP end and one PPQ end. Every P contains at most one PPP corner, since two could neither be adjacent nor separated by one corner (the middle would itself be PPP). Its mean is one, so it has exactly one. Each P therefore has its PPP corner, two PPQ neighbors and two opposite PQQ corners. The three consecutive remaining sides all meet Q.

Every unit side on Q meets P. The double unit contact has a PPQ vertex at its center and PQQ at the outside ends. The isolated unit has PQQ at both ends. In the run of three Q neighbors of P, the first and last use their double contacts, and the middle uses its isolated contact. Thus every PQQ joins one outside end of a double contact to an end of an isolated contact.

Up to reversal the Q units are 0,1,3 or 0,1,4. In the first case the two QQQ corners 5,6 are adjacent. Every Q sector at QQQ would have exactly one incident edge leading to QQQ. Counting three such incidences gives odd parity, impossible as each such edge accounts for two. Hence the units are 0,1,4. The QQQ corners are now 3 and 6. If q₃ and q₆ differ, the angle sum determines a unique integer multiplicity of corner 3 in each QQQ triple. Equal incidence counts at 3 and 6 would give multiplicity 3/2. Therefore q₃=q₆=120.

## Recovering the metric conditions

All PPQ vertices use the same q₁. Around a PPP vertex the other ends of its three edges thus give three pairs of P angles with the same sum. If the PPP triple consists of one repeated index alone, its angle is 120. Otherwise call the repeated index 0 and the third one 2, possible by the neighbor exclusion. Write the angles in order as (x,v,y,w,u). The two copies of corner 0 have neighboring angles (u,v) each and the copy of 2 has (v,w). The pair between the two 0 copies is either (u,v), (u,u) or (v,v). In the first case equality of the pair sums gives w=u. In the second and third cases the remaining two angles on the 0 copies coincide, forcing v=w and then u=v. Again w=u.

Equality of angles 3 and 4 implies equality of angles 0 and 2. Indeed the endpoints 0 and 2 are exchanged by reflection about the bisector at 1. The chain from 0 to 2 through 4 and 3 agrees with its reversed reflection in lengths and intervening turns. Such data determine a chain up to direct rigid motion, and the two matching distinct endpoints make that motion the identity. Thus x=y=120. If P has two angles of 120, they cannot be adjacent by the same resultant inequality at xᵢ=30. After labeling them 0 and 2, the reflection exchanging them is also a symmetry. To see the converse direction explicitly, reflecting about the bisector at 1 exchanges the incident sides, then the sides at 0 and 2 by angle equality, and therefore the last side. There cannot be three such angles by positivity. All PPP corners are consequently interchangeable by a symmetry of P.

Renumber P with a PPP corner at 1. In the three equal PPQ pairs around a PPP center, the two angles p₀,p₂ each contribute three times in total (counting multiplicities), so their sum equals 360−q₁. Each P also contributes one corner each of angles p₃,p₄ to PQQ.

At every QQQ, two of the three Q copies have the same hand in fixed native frames. Their shared edge leads to PQQ and its two native boundary directions oppose each other. The double-contact outside corners 2 and 0 use respectively nonunit sides 2 and 6. The isolated-contact ends 4 and 5 use respectively sides 3 and 5. Opposite traversal pairs 2 with 3, or 6 with 5, as checked by which endpoints are QQQ. Hence at least one of the PQQ angle pairs (q₂,q₄), (q₀,q₅) occurs positively. The two have equal frequencies by counting the two rows and columns of the pairing table between corners (2,0) and (4,5), each marginal one. Thus both occur and both side equalities follow. The required P angles 360−q₂−q₄ and 360−q₀−q₅ belong to {p₃,p₄}. Their sum is p₃+p₄ by the polygon sums and the PPQ equation. Reversing the traversal of P about 1 if necessary gives the stated order.

## Construction and an exact two-length example

For i modulo 3 put j=i+1. Use three positive-hand copies of each polygon, choosing the prototypes in the traversals of the theorem. Glue by reversed boundary direction as follows. In each column the top side meets the side below it.

| Pᵢ 0 | Pᵢ 2 | Pⱼ 3 | Pᵢ 4 | Qᵢ 2 | Qᵢ 5 |
|---|---|---|---|---|---|
| Pⱼ 1 | Qᵢ 0 | Qᵢ 4 | Qⱼ 1 | Qⱼ 3 | Qⱼ 6 |

Every side is used exactly once, with matching lengths. Following paired sides to their successors gives three-corner links, with one triple each of p₁, q₃ and q₆, and three triples each of the three mixed equations. Thus the connected oriented closed surface is flat everywhere. Its complete simply connected flat universal cover develops isometrically onto the plane. The deck transformations are free orientation-preserving Euclidean isometries, hence translations, and compactness gives a lattice.

Let b be the angle in (90°,120°) with cos b=(1−√3)/2. Put a=210°−b and r=(2 sin a−1)/√3. Use

    P angles    a, 120, a, b, b
    Q angles    a, 360−2a, a, 120, 150, 150, 120
    Q lengths   1, 1, r, r, 1, r, r.

The headings of the first two P sides can be −30°,30°. The resultant is √3 and the other three give −1+2 cos b=−√3. For Q choose headings −(a−90°), a−90°, 90°, 150°, 180°, 210°, 270°. The sum of the horizontal projections is 2 sin a−1−√3 r=0 and the vertical sum is zero. Both polygons close with positive lengths, turns in (0°,90°) and total turn 360°, giving strict convexity. Indeed projection perpendicular to each side increases and then decreases back to zero. The [exact replay](../searches/obtuse_binary_six.py) additionally checks supporting lines, angle products, paired endpoints and area against the two periods. Arithmetic uses s=sin b, the positive real root of 4s⁴−3=0. Only the [drawing coordinates](../certificates/obtuse-binary-six.json) are rounded.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_six.py

This is a fixed exact construction in the locked Sage environment. No solver, timeout, seed or bounded period search enters the theorem.
