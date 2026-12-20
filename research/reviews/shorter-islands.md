# Independent review of the shorter-side patch theorem

20 December 2026. **Verdict — valid.**

## Claim and hypotheses checked

I reviewed [the theorem](../lemmas/shorter-islands.md) for two
genuine convex polygons admitting a tiling with arbitrary contacts and
isometries, with no singleton tiling, every A length strictly below
every B length, and no π sum of native A angles with repetitions.
It asserts existence of a possibly different tiling where A sides
match in full or share an end with a containing B side, the components
joined over whole A edges are finite convex polygons with between
five and ⌊2π/δ⌋ sides for δ the minimum B angle, and finite blocks
have the stated A counts and a nonzero A imbalance somewhere.
I checked the 72° consequence and the length sum for equilateral B.

## Attempts to break the proof

1. **Several species changes at one T.** An arriving arrow follows
   an outer A side to a point interior to B by strict length order.
   Its origin is the unique other endpoint of the A side. The two
   outer rays have separate arrival capacities. In particular two
   arrivals are possible, so a one-arrival argument would fail.
   The no-π-sum condition forces a B corner somewhere in each fan.
   With B straight, a fan with one or two outer A's needs at least
   one or two switches respectively. With A straight its arrival
   capacity is zero. Full vertices receive nothing and mixed ones
   send at least twice. Thus outgoing minus incoming is nonnegative
   at every vertex, and strictly positive at every claimed exception.
   Summing costs O(R) from the boundary band using area packing and
   the finite side counts. This disallows a positive density of
   defects without assuming recurrence or uniform contact sizes.
2. **A side with many internal breakpoints.** In an exception-free
   disk a T on a straight A would have a B-only fan. A B flank
   starting there runs past the corresponding A endpoint. At that
   endpoint B is straight and A is outer. Its required arrow needs
   that very B flank to start at the opposite A endpoint. This is
   impossible. Thus there is a single containing side. Applying
   the same argument to an A partner gives equality. For a B
   partner at least one A endpoint lies in its interior, and the
   required arrow at that end forces the other endpoint to agree.
   Each check stays within a fixed number of tile diameters.
3. **New coincidences in the limit.** Relative density of exceptions
   would contradict the O(R) bound by disjoint disks. Hence one can
   recenter arbitrarily large clean disks and use [placement
   compactness](../lemmas/two-type-uniform-density.md). Each indexed
   A side fixes only finitely many relative partner possibilities
   once the matched endpoint and native indices are specified.
   For a fixed limit corner one may pass simultaneously to constant
   choices for every incident A chain in the approximating tilings.
   The number of corners around a point is bounded by the positive
   minimum angle. These finite assemblies persist, since anchors
   remain separated. No new partner can displace an existing one
   covering the entire open side. A chain was a full A circle or
   part of a mixed fan containing at least one B angle, so a
   noncircular chain still has sum at most π−δ. Additional point
   coincidences do not join distinct chains across edges.
4. **Returning to the same planar point or winding around a hole.**
   The abstract whole-edge gluing separates point contacts without
   an incident edge chain. At any preimage of a vertex the chain
   supplies one embedded convex sector or a full disk. A small chart
   has positive distance from its center to its outer arc, so a
   path leaving it cannot give zero distance to a different preimage.
   For any fixed intrinsic radius the planar image is in a disk of
   that radius, meeting only finitely many original tiles. The
   closed intrinsic ball is closed in the finite union of compact
   images of those tiles, hence compact. A sequence of paths with
   lengths decreasing to the infimum, on a common parameter interval
   at constant speed, has a uniformly convergent subsequence in such
   a ball. Length is lower semicontinuous by finite partition sums.
   The minimizer locally straightens in the charts, so its planar
   image has one constant direction when parametrized by arclength.
   This proves both injectivity and convexity.
5. **Unbounded component.** The image is closed by local finiteness.
   If it had no boundary it would cover the plane, excluded by the
   singleton hypothesis. Each boundary vertex has a supporting-normal
   arc of width at least δ. A normal in the open arc has that vertex
   as unique maximizer, so the arcs have disjoint interiors even for
   an unbounded set. Exposed sides are whole finite sides with
   nonflat endpoints. There are finitely many, with degree two at
   each endpoint. A cycle bounds a convex interior filled by the
   component, and the supporting half-planes of its sides trap the
   entire component there. Area gives finitely many tiles. A triangle
   or quadrilateral patch would give an A-only tiling by repeating
   congruent filled patches. At least one A occurs, so five or more
   turns of size at least δ imply δ ≤ 2π/5.
6. **Infinite blocks carrying all imbalance.** Each A side has a
   simultaneous endpoint, hence is an end side of its block. Two
   on opposite banks at one end pair exactly and end the block.
   If every finite block balanced A totals, scaling A alone by any
   positive factor would preserve both polygon closure and the
   finite equalities. The [reviewed deformation theorem](bank-length-deformation-independent.md)
   requires no infinite-block conditions for plane existence. Since
   A cannot tile alone, a fixed disk radius is impossible to cover
   by a packing of A alone by compactness. At scale ε the B tiles
   therefore come within ε times that radius of every point. A limit
   of B packings tiles by B alone, a contradiction. When B has side
   b, the nonzero A difference must be a multiple of b. A single
   side or two on opposite banks yield magnitude below b, leaving
   two on one bank with sum strictly below 2b and hence equal to b.

## Defects, repairs and limits

No proof defect found and no repairs required. The argument joins
patches across common sides, keeping mere point contacts separate
as specified in the proof. It makes no claim that the original
tiling has these patch properties or that the conditions suffice
for tilability. The review relies on the cited compactness and
deformation results. No realization or novelty claim was assessed.
