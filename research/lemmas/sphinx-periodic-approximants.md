# Periodic copies of all bounded Sphinx neighborhoods used by a recut

18 December 2026. **Status** — Direct proof with a finite witness. [Adversarially reviewed](../reviews/sphinx-approximants-independent.md). This rules out a construction mechanism. It leaves the general two-polygon problem open.

## Statement

Let `T` be the [nested Sphinx substitution plane](sphinx-triangle-trapezoid-plane.md) with its natural hierarchy. For every finite radius `r` and every fixed depth `k ≥ 0`, there is a doubly periodic tiling `U` by unmarked Sphinxes with a periodic choice of its first `k` parent levels, such that **every** radius-`r` neighborhood in `U` occurs by translation in `T`, including those levels. A neighborhood records complete tiles meeting the closed disk, with all poses, contacts and the containing parents through level `k`. Different neighborhoods can use different translations. There is no claim of a single periodic tiling working for every radius.

Consequently, suppose an output tiling `V` of the plane by copies of a finite set of compact polygons is obtained from `T` by a bounded local rule. Concretely, at each point `x` the complete output tiles containing `x`, centered by subtracting `x`, are determined by the centered source neighborhood of some fixed radius `R`, allowing any fixed depth `k` as above. Then those same output prototypes admit a doubly periodic tiling. This applies even to rules that look across seams, vary with the neighborhood, select multiple clusters, or assign different roles to a child according to its first finitely many ancestor slots. No bound on the number of distinct neighborhoods is used.

Equivalently, if two shapes force aperiodicity while having a tiling above this source, **for every** `R,k` there must be two locations with identical such source neighborhoods and different centered output tiles there. Deterministic local recutting of the bare substitution cannot suffice.

## Exact periodic witness

Use coordinates in the basis `(1,0),(1/2,√3/2)`. Put

    P = [(0,0),(3,0),(2,1),(1,1),(0,2)]
    U₀ = {P + v, −P + (1,0) + v : v in L}
    L = Z(3,0) + Z(2,2).

This is a plane tiling. Denote the two halves of the unit coordinate square with lower corner `(x,y)` by `(x,y,d)`, where `d=0` contains that corner and `d=1` the opposite one, split along the short diagonal. The six triangles of `P` are

    (0,0,0) (0,0,1) (0,1,0) (1,0,0) (1,0,1) (2,0,0).

The second face takes `(x,y,d)` to `(−x,−1−y,1−d)`. Reducing the combined list by

    (x,y,d) → ((x−2 floor(y/2)) mod 3, y mod 2, d)

gives each of the twelve residues once. Thus all open unit triangles have exactly one owner. Taking closed faces gives coverage with disjoint interiors.

A star at a lattice point lists the owners of the six incident unit triangles. This records the full Sphinxes, including those that have the point in a side interior. The six stars modulo `L` all occur in a single unrotated order-four substitution patch. Here `±(x,y)` means `±P + (x,y)` in coordinates relative to the star center. The addresses list the copies in the same order, read from parent to child.

| Vertex in U₀ | Order-four vertex | Relative Sphinxes | Addresses |
|---|---|---|---|
| (0,0) | (5,8) | +(−3,0), +(0,0), −(0,2), −(1,0) | 2424, 2421, 2423, 1344 |
| (0,1) | (3,1) | +(0,−1), −(0,1) | 1411, 1413 |
| (1,0) | (3,8) | +(−1,0), +(0,−2), −(0,0), −(3,0) | 2424, 1343, 1341, 1344 |
| (1,1) | (1,1) | +(−1,−1), −(2,1) | 1414, 1413 |
| (2,0) | (4,8) | +(−2,0), −(2,0) | 2424, 1344 |
| (2,1) | (2,1) | +(−2,−1), −(1,1) | 1414, 1413 |

For a direct check use rotation `R(x,y)=(−y,x+y)` and reflection `F(x,y)=(y,x)`. The children in `2P` are `D_i P + t_i` for

    (D₁,t₁) = (R²F, (3,0))     (D₂,t₂) = (R⁴, (0,4))
    (D₃,t₃) = (R⁵F, (1,2))     (D₄,t₄) = (R²F, (6,0)).

Starting at `(D,t)=(I,0)` in the order-four patch, at step `j=1,...,4` of an address with digit `i` replace the pair by `(D D_i, t + 2^(4−j) D t_i)`. This yields exactly the listed signs and offsets after subtracting the order-four vertex. Checking the incident triangles from the unit list above verifies completeness.

## From stars to all bounded neighborhoods

Let `U_n` result from expanding `U₀` by `2^n` and subdividing every tile by the specified substitution `n` times. The ordered Sphinx vertices are intrinsic, since lengths 2 and 3 meet at the anchor and distinguish the outgoing directions. The operation commutes with translation, scaling its translation vector by `2^n`. Thus `2^n L` acts by periods, preserving the subdivision and its first `n` ancestor levels.

Every point is within `1/√3` of a lattice point. Indeed the Voronoi hexagon is bounded by the perpendicular bisectors of the six unit neighbors and has circumradius `1/√3`. The union of the six incident unit triangles at that point is a regular hexagon of inradius `√3/2`. Since `1/√3 + 1/4 < √3/2`, **every closed disk of radius 1/4 lies in the interior of one such hexagon**. Every Sphinx meeting the disk owns at least one incident triangle. This includes contacts through boundary points alone, as each Sphinx is the closure of its interior and the disk is strictly inside the hexagon.

Choose `n ≥ k` with `2^n/4 ≥ r`. Dividing any query disk by `2^n` puts it in one of these hexagons of `U₀`. By the table its whole star occurs by translation in the order-four patch. Applying the same `n` subdivisions gives all tiles meeting the query disk in an order-`(n+4)` patch, retaining their ancestor assignments up to level `n`. No additional tile can enter the disk from outside the copied star. The translated image remains strictly inside its support.

These patches occur in the actual plane `T`. In the [nested construction](sphinx-triangle-trapezoid-plane.md) the order-`m` outer tile has orientation `R^(2m)`, and its union over `m` exhausts the plane by the interior fixed point `(4/7,8/7)`. Choose `m` a multiple of three with `m ≥ n+4`. Its descendants contain the unrotated patch of the required order, since children 1 and 2 have orders two and three as linear maps and one may choose `m` so that `m−n−4` is even, then follow child 1 repeatedly. This supplies precisely the asserted translations, without introducing any rotations into the neighborhood comparison. The same argument applies to a whole fixed source frame after rigidly moving both tilings.

## Recutting the periodic witness

Let `D` be an upper bound on the output tile diameters. Use the approximation with `r = R + D`. At each point `x` of `U_n`, assign the output tiles containing it according to the given rule on the centered radius-`R` neighborhood. This answer is well-defined because all these neighborhoods occur in `T`. For any assigned tile `Q` and any `y ∈ Q`, use one occurrence in `T` of the larger centered neighborhood around `x`. Since `|y−x| ≤ D`, it simultaneously gives the radius-`R` data about `y`. In the corresponding output tiling the translated `Q` contains both points. Hence the assignment at `y` includes the very same `Q`.

Take the union of all assigned tiles. Every point is covered, and any overlapping interiors would force a point to be assigned two tiles with overlapping interiors, impossible in an actual output neighborhood. Local finiteness follows from the positive minimum area and bounded diameter of the finite protoset. Centered data are invariant under `2^n L`, so this tiling is doubly periodic. Only the existence of this one permitted cover matters, even if some prototype is omitted. If both appeared at least once in `V`, a sufficiently large unrotated supertile contains neighborhoods producing both, by nested exhaustion and taking a sufficiently large multiple of three. It occurs in `U_n` for sufficiently large `n` by following an even number of child-1 steps in a positive parent. Thus one may also arrange a mixed periodic witness.

## Five gates and scope

The singleton and complementary-edge gates concern the chosen output shapes. Even passing both, and then uniquely recovering legal Sphinx clusters, cannot rescue any bounded recut of the kind above. The construction reproduces all its bounded local conditions, including all partial-edge contacts, inside a periodic tiling. A translation-equivariant forced hierarchy descending to a nonperiodic plane is then impossible. The argument does **not** preclude output choices using unbounded information, a many-valued recutting relation with no bounded local selection, or a different substitution system. In particular it says nothing against the existence of a local map in the reverse direction, from an enforcing decorated tiling to the Sphinx source.

[Goodman-Strauss, pp. 2–5](https://arxiv.org/pdf/1608.07168) uses skeleton locations and directions, the role of each supertile in its parent and a channel carrying a termination signal to specified vertices. The depth at which a given small edge is assigned its role need not be bounded across the plane. Treating every marking as recoverable from a bounded unmarked source patch would conflict with the periodic witness. A proposed geometry using the extra signals must address that distinction.

## Replay, audit and literature boundary

Run from the repository root with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_superstars.py --check
```

[Producer](../searches/sphinx_superstars.py) and [exact certificate including drawing polygons](../certificates/sphinx-periodic-approximants.json). The finite scan fixes the positive base at the origin and uses period generators `(3,0),(b,2)` with `b∈{0,1,2}`. Try all 12 lattice poses for the second tile and all six anchor residues. The 216 trials give 213 triangle collisions, two covers failing the specific order-four lookup, and the witness above. An unsuccessful lookup does not exclude larger substitution orders. The proof uses only the displayed positive witness. No extra symmetry reduction, solver, time cap or randomization is used. CPython 3.12.16 and the project's pinned environment suffice. The order-four comparison uses exact integer triangles. The full stated domain completed. The stable atlas ID proposed for `U₀` is `sphinx-legal-star-periodic`, with the two motifs and the lattice in the drawing record.

On 18 December 2026, web and arXiv queries included `Sphinx substitution tilings "matching rules" local rules periodic approximants not finite type Goodman Strauss`, `substitution tiling Sphinx "finite type" "periodic" tilings local rules periodic approximants vertex stars`, and `rep-tiles Sphinx "periodic approximants" matching rules aperiodic substitution finite patches`. The closest primary items inspected were the [Sphinx paper](https://arxiv.org/abs/1608.07168), the author's [earlier notes](https://strauss.hosted.uark.edu/distribution/tilings/SphinxMatchingRules.pdf) and the [general enforcement theorem](https://annals.math.princeton.edu/articles/12903). Their use of extra labels is compatible with this argument. No priority claim is made for periodic Sphinx tilings, this particular motif or its approximation property.
