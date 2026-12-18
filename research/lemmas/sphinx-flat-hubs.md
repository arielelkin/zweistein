# Pentagonal hubs with a hidden contact on a triangular grid

18 December 2026. **Status — proved internally**. [Independent project review](../reviews/sphinx-slots-independent.md#radial-hubs) passed. This extends [the radial registration lemma](sphinx-dual-registration.md) without imposing a common flat-slot choice. It concerns a construction model only.

## Claim

In the radial triangular-grid model, let each directed edge vw carry a number r(v,w) strictly between 0 and 1. Its contact point is v + r(v,w)(w−v). The unit grid has angles 60°. Join consecutive contact points around every vertex. Assume each such hub has five genuine vertices and one flat contact. In each elementary triangle exactly one grid side has complementary radii summing to one. Each other side has strictly smaller sum. Connect the points within the triangle by straight chords at the three corners, obtaining a pentagonal gap after removing the repeated point.

If all hubs are congruent and all gaps are congruent, **any plane realization implies a periodic tiling with at most twelve pentagons per period cell.** Reflections of the two unmarked shapes are allowed. The claim does not presuppose any rule forcing arbitrary tilings to respect the grid.

## Counting physical contacts

A wedge is the unordered pair of radii on two consecutive spokes at a grid vertex. Each occurrence is also one corner of a gap. As shown in [the radial registration lemma](sphinx-dual-registration.md#the-physical-construction-excluded-here), one gap shape admits at most two words of six radii up to triangle symmetries. Each contributes three wedges. The entire plane therefore uses **at most six distinct wedges**.

I show that two genuinely different hub words would use at least seven. This leaves just one hub word up to rotations and reflections. The unsigned two-template theorem then gives a periodic array of at most four grid vertices. Its contact polygons cover the plane by [oriented boundary cancellation](sphinx-sector-subsets.md#geometric-application). There are three polygons per grid vertex on average.

## Geometry of two flat slots

Identify two registrations by an isometry of their pentagons. Each designates the side containing the flat contact. For a fixed side the two opposite pairs of genuine vertices determine the center by intersecting their joining lines, then determine the six rays. The missing point is the unique intersection of the remaining ray with that side. Thus distinct words must designate distinct sides.

Write the five genuine vertices as P₀,…,P₄ in boundary order, with the flat point between P₄ and P₀. The other designated side cannot be adjacent. For example, if it lies between P₀ and P₁, the two registrations have the same directed axis P₁ to P₄ and their centers are between those points. In both registrations the ray towards P₂ is 60° ahead of the ray towards P₁. So both centers are the intersection of that axis with the same nonparallel line through P₂. This would give identical rays, impossible with the flat contact in different positions. Reversing the vertex order covers the other neighbor.

The remaining cases are exchanged by reversal. Take the second flat point between P₁ and P₂. In the triangular basis 1, ω = exp(iπ/3), with common length unit chosen so the first radius equals 1, the first five points are

    P₀ = (1,0),  P₁ = (0,k),  P₂ = (−x,x),  P₃ = (−d,0),  P₄ = (0,−p).

Every parameter is positive. Put u = P₂−P₀ = (−1−x,x). In the second registration P₂ and P₀ are opposite, as are P₃ and P₁. Rotation by 60° sends (a,b) to (−b,a+b), so P₃−P₁ must be a positive multiple of ωu = (−x,−1). Hence d = kx.

Put Z = √(1+x+x²). Intersecting the two new axes gives the second center

    O = P₀ + λu,    λ = (1+kx)/Z².

The vector P₄−O must be in the direction ω²u = (1,−1−x). Comparing coordinates gives p = x(k−1). Write t = k−1 > 0. Put

    B = (1+t+tx)/Z,     L = (1+x+tx)/Z,     r = x(L−B).

The old radial word starting at P₀ and the new one read *in reverse*, starting at P₁, are

    q  = (1, k, x, kx, p, f),      p = xt,   f = p/(1+p),
    q′ = (B, L, xB, xL, r, g),                g = Br/(B+r).

Indeed P₀−O = −λu has length L, P₃−O = λxωu has length xL and P₂−O = (1−λ)u has length r. Subtracting O from P₁ and P₄ gives lengths B and xB. The flat radius between radii a,b spaced 120° apart is ab/(a+b), by intersecting their chord with the intermediate ray. This also supplies the last entries.

Interchanging registrations and reversing the naming order to P₁,P₀,P₄,P₃,P₂ leaves the second designated side between the new indices 1 and 2. Thus we may choose as the first registration the one whose starting length is larger or equal, so B ≤ 1 after normalization. The identities

    L−k = (Z−x)(1−B)/(1+x),     t ≤ (Z−1)/(1+x) < 1

follow from Z² = 1+x+x². Equality B = 1 gives L = k and identical words. For distinct words,

    0 < B < 1 < k < L,     0 < p < x,     0 < f < min(1,p).

## The seventh wedge

When x differs from 1, the first four wedges

    {1,k},  {k,x},  {x,kx},  {kx,p}

are distinct. Indeed kx is larger than both x and p. If x > 1 then kx is strictly larger than all entries in the first two wedges. If x < 1 then kx < k and the last two wedges lack k. Within the first two, equality requires x = 1. Within the last two it requires p = x. The remaining two wedges contain f, the unique minimum, and differ unless p = 1. In all cases max(L,xL) exceeds the largest entry of q. Thus a wedge containing it is new, giving at least seven if p differs from 1.

If p = 1 then x > 1. In addition to a new wedge containing xL, the wedge {B,L} is new. Its smaller member is below 1 and its larger above 1. In q the only member below 1 is f, and its two neighbors are both 1. This gives five plus two wedges.

Finally let x = 1. Each of q and q′ supplies four wedges. The two containing L are new, since L > k. Of the other two in q′, both lie strictly below 1 in both entries, since r = (1−t)/√3 < B and g < r. They are distinct. Only one wedge of q has both entries below 1, namely {p,f}. At least three of the four wedges of q′ are therefore new. This proves the claimed lower bound in every case.

## Checks and limitations

The supporting [algebraic check](../searches/sphinx_flat_hubs.py) directly tests the two words for a union of size at most six, with x,t > 0, Z > 1, Z² = 1+x+x² and 1+t+tx < Z. It retains all symbolic coincidences and returned UNSAT in Z3 4.16.0 under Python 3.12.16 with the pinned environment, no timeout and no random search. This is supplementary to the elementary proof above. The one-hub period bound uses the earlier finite search and its [separate review](../reviews/sphinx-signals-independent.md).

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_flat_hubs.py
~~~

There is no assertion of an existing plane tiling for any newly specified pair. Off-axis contacts, alternative pairings of hub and gap roles, or recompositions spanning several grid cells can escape these hypotheses. No novelty claim is made.
