# Independent review of the quarter-notch pentagons

19 December 2026. **Verdict — valid** for the [square theorem](../lemmas/quarter-notch.md).

## Scope

I tested the indexed P and Q of the theorem with both hands, arbitrary
isometries, partial contacts and no requirement to use both. The claim
is an intrinsic partition of every such tiling into squares, each
containing eight P and four Q. Arbitrary individual square reflections
are legal with unrestricted contacts. The least numbers of pentagon
orbits under rank-two lattices of periods are 12 unrestricted and 24
edge to edge. Both example repeats are included in this review.

## Could a pentagon escape its triple?

I checked strict supporting lines for every pentagon side and the two
length words. Each pentagon has two adjacent lengths occurring only
once apiece. A symmetry must fix both such sides, their common vertex
and their other endpoints, hence is trivial. The two words differ.

My [independent checker](quarter-notch.py) uses the stronger angle bound
θ > π/3, by comparing twice the dot product with the product of lengths.
For rays u,v it multiplies Gaussian integers

    |u||v| + u·v + i |det(u,v)|.

Their arguments equal θ/2. For multisets of two through five corners
the total half-angle lies strictly between 0 and 5π/2. The positive
imaginary axis therefore detects π exactly and the negative real axis
detects 2π exactly. Six corners already exceed a full turn. This recovers
the same five and nineteen multisets as in the lemma. This cross-check
uses no running count of axis crossings.

A bounded set meets finitely many tiles by enlarging it by the maximum
diameter and using the smaller positive area. A straight sector at a
native corner would leave exactly π for native corners. None of
0,4,6,7 occurs in that list. Therefore no incident opposite side can
extend past either end of P side 4 or Q side 6. The opposite bank is
a finite concatenation of native sides, since the noncorner points
along it are covered across the line by straight sectors. Each tested
side has length below 500, forcing one mate.

I tried swapping endpoints and assigning a second Q at the 325 contact.
A reversed identification of 0 with 4 is absent from the full list.
The 250 mate must put 0 against 0 and 4 against 4, determining the
mirror pair. Their 4s leave exactly corner 7. Conversely at 6 the
only full stars are 136 and 369. Of the other corners only 3 offers
325. This forces the same mirror pair via 447. A Q has only one 7,
and the two P sides abutting it have the same lengths as its two
incident sides. The choice of which P meets Q side 6 just reflects
the entire triple. These assignments exclude both singleton tilings.
The three specified pentagons are interior disjoint. Cancelling the
three shared segments leaves the stated boundary with v₉ between
v₅ and v₆. The unique Q fixes the triple's frame without an ambiguity
of hand.

## Could the other elbow enter?

Only native corner 2 fills 002. In its own triple that corner is
at v₂ or v₆. I reproduced both seven-node refutations in the
[original check](../searches/quarter_notch.py). I also tested both
v₆ attachments independently, with a different criterion for gaps.

Each convex triple corner exceeds 60 degrees. At an open gap narrower
than 120 degrees exactly one new triple corner must fill it, so both
rays must match. A half-plane at a side interior and the two reflex
vertices cannot qualify. At a test point I collect rays along all
incident pentagon sides, including both rays on any side passing
through it. I consider pairs bounding counterclockwise angles strictly
between 0 and 120 degrees with no intervening ray. The sum of their
unit directions is an interior test direction. It must lie outside
every incident pentagon's tangent cone. The cone is the intersection
of its inward supporting half-planes through the point. Since no
boundary passes inside the angular interval, that one test suffices.

The first test point is the incoming triple's v₉, at the receiver's
v₁ or v₇. Thereafter the checker tests boundary vertices v₀ through
v₇ of each placed triple and branches on a gap of minimum choice
count. For each of the six convex corners with matching cosine it tries
both assignments of the two rays. In orthonormal coordinates along
the first ray, matching the second fixes the perpendicular sign. All
arithmetic is rational with exact norm checks. It drops a candidate
only when some two pentagons have strictly overlapping projection
intervals on every edge normal of both, equivalent to positive area
overlap for convex polygons. Each leaf must have a gap with zero
choices. A depth cutoff alone fails the assertion.

The independent trees have seven and six nodes including their roots,
with at most three further placements. The stronger two-ray test can
discard a corner that would leave a positive gap too small to fill.
This argument needs only necessary tests in a hypothetical plane
tiling. It assumes no local extension principle.

## Could arrows end, merge, or double back?

Both allowed v₂ assignments give, upon normalizing the donor,
the maps T and S in the lemma. Each donor has at most one recipient,
because 002 uses its sole v₂ and fills the entire neighborhood.
I checked the two placements S∘T and S∘S for overlap. Both send
the origin to (−600,600), so the overlap cannot represent a return
to the original triple. Its frame is unique.

Take any five successive arrows ending at an arbitrary triple, possible
by the compulsory incoming arrow. The first four have a following
arrow, so all four preserve hand. Since T fixes v₁ and rotates by a
quarter turn, they return to the first triple with no earlier return.
The fifth uses its unique outgoing arrow, placing the specified endpoint
on this same cycle. This excludes sinks and infinite exceptional chains
without any assumption of a positive density or a period.

## Could a smaller cell work?

I verified the four square corners, containment, disjoint interiors,
and area 1680². A missed point would leave a relatively open subset
of positive area in the square. Matching undirected sides gives 24
internal pairs and three exposed sides per square side in the stated
order. A reflection in a square symmetry axis changes only the
subdivision inside that closed square. Even simultaneous flips in
infinitely many squares preserve coverage and disjoint interiors.

A tiling translation preserves every step of the construction. Within
one square no two different constituent tiles can be translates under
the period lattice, since that translation would stabilize a bounded
square. Thus each square orbit contributes exactly twelve tile orbits.

I tested shifted rows where an opposite square corner interrupts the
edge. With one square orbit all squares are translates. Any positive
length shared by two squares along a side is on their parallel facing
edges. Opposite intervals of length 1680 have disjoint interiors,
and where they meet within the tested side their endpoints coincide.
They therefore concatenate the same reversed length word. With whole
contacts all three native segments must match successively, even
across a row shift. No cyclic shift of (720,375,585) gives
(585,375,720). This excludes one orbit without assuming a square grid.

The simple translate repeat attains 12. For the other repeat the
diagonal periods give the two parity classes of the square grid.
I checked the coordinates and kinds of both [drawing records](../certificates/quarter-notch.json)
and compared all four seams with the actual adjacent reflected squares.
Each seam matches in exactly three full sides, attaining 24.

## Replay, defects and limits

Both commands completed with assertions enabled in locked Python
3.12.16 using the standard library, no seed, solver or time limit.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/quarter_notch.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/quarter-notch.py

No mathematical defect found. No repair required. The independent
checker is a cross-check. Preliminary trials restricting tests to
reflex vertices alone were inconclusive and are discarded. No
uncertainty remains for the stated pair and minima. This review
makes no priority claim and gives no conclusion for other metrics
or the general two-polygon problem.
