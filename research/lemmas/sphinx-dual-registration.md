# Two triangle templates with a single hub orbit

18 December 2026. **Status** — Computer-assisted proof and a separate verification by the same author. [Independent project review](../reviews/sphinx-signals-independent.md) passed. This extends [the one-template obstruction](sphinx-sector-subsets.md) in another direction. It does not settle the general problem.

## The physical construction excluded here

At every vertex v of the unit triangular lattice place a hub with six boundary points

    p(v,w) = v + r(v,w) (w−v),     0 < r(v,w) < 1

for the six neighbors w. Each triangular gap has exactly one collapsed side, where `r(v,w)+r(w,v)=1`. On the other two sides that sum is strictly below 1. Thus the collapse marks one junction, while each positive exposed segment transmits the two radial distances to the neighboring gap. Connect the points within each triangle by straight chords at its three corners.

Suppose all hubs are copies of one convex hexagon with six genuine vertices and all gaps are copies of one convex pentagon. **If one such plane assembly exists, those two shapes have a periodic tiling with at most twelve tiles per cell.** This includes arbitrary choices of which segments collapse and which registrations of the pentagon to use. It places no requirement of locality on the dependence of these choices on a hierarchy.

Here is the geometry reducing this claim to two triangle templates. In each hub the three long diagonals joining opposite vertices meet at v. This center is intrinsic, since one can recover it as the intersection of two of them. The six radii therefore have one word up to rotations and reflections. There are at most six radial labels in all.

A *registration* of the pentagon specifies which two edges form the surviving grid segments. They are nonadjacent. Once these are specified, their supporting lines meet at the corresponding triangular grid corner. The directions from this corner towards the two segments and the unit side length determine the grid triangle, hence all six radial labels up to a symmetry of the triangle. Even a symmetric pentagon has at most as many inequivalent words as possible choices of surviving edges.

Number the counterclockwise edges 0 through 4 with the surviving ones 1 and 3. The turn in heading from edge 1 to edge 3 is 120°. The chords 0 and 4 join an interior point of the collapsed side to interior points of the other sides, so neither is parallel to the collapsed side. The alternative choice (3,0) would force a 120° turn from 3 to 0 and make 0 parallel to the collapsed side. The choice (4,1) would likewise make 4 parallel to that side. Thus no two registrations share exactly one surviving edge, as the same argument applies from any registration. Of the remaining possibilities (0,2) and (2,4), at most one is available because they share edge 2. Hence there are at most two inequivalent triangle words. The symbolic result below now applies with reflection fixing each radial label. The oriented-boundary proof in [the geometric application](sphinx-sector-subsets.md#geometric-application) gives actual coverage for the repeated assembly. There are three cells per lattice vertex, one hub and two gaps on average.

The same argument allows a pentagonal hub with one flat contact slot if the six radii are explicitly assumed to have a single orbit. Recoverability of the slot from a pentagonal hub is not used or asserted. Complex off-axis displacements with two templates and the use of multiple hub orbits together with two templates are outside this result.

This last distinction is real. In the triangular basis, take the convex pentagon

    (1/2,0), (0,3/4), (−1/2,1/2), (−3/4,0), (0,−1/4).

From the origin its radial word starting at the first vertex, with a flat slot last, is

    (1/2, 3/4, 1/2, 3/4, 1/4, 1/6).

Indeed, join the last and first vertices to find the point at radius 1/6 on the sixth ray. For positive radii r on six consecutive 60° rays, the turn at i is positive precisely when 1/r_i is smaller than the sum of its adjacent reciprocal radii, by the determinant of successive edges. This verifies convexity here with just the stated flat slot. From the point (−1/3,5/12), starting instead at the third vertex and in direction (−2,1)/√3, the same pentagon has the word

    √3 (1/12, 5/12, 1/3, 5/12, 1/3, 1/15).

Subtract the new center from each vertex and rotate the starting direction repeatedly by (x,y) ↦ (−y,x+y) to check the first five entries. The last lies on the straight segment between the fifth and first points of this ordering, as the reciprocal equation is an equality there. Thus if a design uses this pentagon in different poses, two inequivalent choices of flat contact slot are available locally. This example concerns a single pentagon, without any claim of a plane assembly.

## Symbolic theorem

Use the directed edge labels, triangle word convention and hub words of [the first theorem](sphinx-sector-subsets.md#motivation-and-statement). Assume that reflection fixes each letter. Permit one hub word q up to rotations and reflections and **at most two** triangle words t,s up to their triangle symmetries.

**Claim.** Nonemptiness implies the existence of a doubly periodic assignment with at most four lattice vertices per cell.

If one template suffices to realize a plane, the single-hub part of the first theorem gives the conclusion. Otherwise both templates occur within uniformly bounded distance of every lattice site. Indeed arbitrarily large template-free balls, translated back to the origin and exhausted by a diagonal subsequence over the finite alphabet of q, would produce an assignment with just the other template. In particular both have positive lower density. Take a subsequence of growing squares along which the fraction of s among faces converges to p, with 0<p<1.

Let M(r) count the occurrences of each letter in a word r. Let E(q) count the unordered pairs of cyclically consecutive letters at the hub. Write F(t) for the three unordered pairs contributed by triangle slots (0,1), (2,3) and (4,5), with multiplicity. Reflection does not change any of these counts. Then

    M(q) = (1−p) M(t) + p M(s)
    E(q) = 2(1−p) F(t) + 2p F(s).

There are asymptotically two triangles per vertex, each outgoing label is used in two faces and each hub wedge is used once. Boundary discrepancies grow only linearly in the square width. The first equation also follows by counting endpoints of the unordered pairs in the second.

These equations reduce all mixed cases to a finite computation. A check of arbitrary t,s is possible because q contains every letter used, so six letters suffice. The [producer](../searches/sphinx_dual_registration.py) normalizes letters in first-use order starting at 0. Take the least concatenated word tsq over independent poses of t and s, interchange of t,s, hub poses and common relabeling. Exclude s in the same orbit as t. There are 52 normalized first templates. If the gcd g of differences in the two letter-count vectors is nonzero, integrality forces p=h/g with 0<h<g by Bézout. If g=0 apply the same test to the doubled pair counts. When both vectors are equal any p gives the same right sides and 1/2 suffices. For each possible h enumerate all necklaces of the required multiset M(q), including reflection in the equivalence, and test the pair equation. These are necessary tests only.

There are 2,878 pairs after the first gcd and symmetry tests, 2,177 triples before quotienting by the residual relabelings and 2,093 canonical triples. For each q place the hub at the origin and match a sequence of six allowed faces around it, sharing both labels of every spoke. If no such sequence closes, the triple is impossible. Otherwise proceed to small periodic quotients and finite balls. Use one variable taking values in the orbit of q at each site. A face imposes the table of all triples of hub poses giving a permitted word. Repeatedly delete unsupported values, then branch on each value of a smallest nonsingleton domain. When a quotient identifies several corners, require equality at those occurrences. Try all Hermite forms of successive indices 1 through 4, interleaving complete graph balls of radii one and two after indices 2 and 3. An actual repeated array suffices for existence and a failed ball suffices to exclude a plane. Every case is settled by one of these two tests.

| Outcome | Canonical triples |
|---|---:|
| Impossible around six spokes | 1,691 |
| Spoke test passes, full neighboring hub ring fails | 50 |
| Ring survives, radius two fails | 10 |
| Periodic array of index 1 | 52 |
| Periodic array of index 2 | 180 |
| Periodic array of index 4 | 110 |

The [certificate](../certificates/sphinx-dual-registration.json) keys are eighteen digits giving t, s, q. A positive entry is [w,h,b,rows] for periods (w,0),(b,h) in the basis of the first theorem, with hub words in row-major order. Negative outcomes use the integers 0,1,2 corresponding in order to the first three rows of the table.

The [separate verifier](../searches/verify_sphinx_dual.py) starts from every hub bracelet up to common renaming. It forms triangle candidates by choosing three ordered wedges of that bracelet in every order and orientation. It tests E(q) directly for inclusion in the open segment between 2F(t) and 2F(s), including the singleton case of equal endpoints. It then verifies exact equality of the resulting set of canonical keys with the certificate keys. It reads positive quotient labels and checks all faces in six directions at every site. For the first two negative categories it propagates all possible neighboring hub poses around the six spokes and checks that no cyclic list closes. For the ten remaining negatives it gives CP-SAT one variable per site and direction for all 19 hubs of the radius-two ball, imposing hub and face tables on every site and enclosed face. All ten return infeasible. These are independent implementations of the computations, without stored SAT traces.

The theorem requires no claim that every symbolic witness has a geometric realization. The physical application already supplies the cells for every permitted word from the given assembly, and their rotated and reflected copies fit the repeated labels. If a repeat uses fewer face templates it still supplies a periodic escape.

## Replay and status

Python 3.12.16 and OR-Tools 9.15.6755 from the pinned environment. The solver uses one worker and seed zero. No time caps or stochastic search. Both domains completed. The preliminary screen with real-offset metric filters was superseded and discarded. The retained proof makes no use of those filters. Literature scope is [the same as for the one-template search](sphinx-sector-subsets.md#boundary-of-the-literature-check), without a priority claim.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_dual_registration.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_dual.py
```
